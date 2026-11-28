#!/usr/bin/env python3
"""Unified, metadata-driven delivery validator for Agent Memory Paper Lab.

Validates one, several, or all paper archives under ``papers/`` using only the
Python standard library. Designed to complement ``tools/validate_docs.py`` and
``tools/validate_paper_status.py`` without requiring per-paper copy-pasted
validation scripts.

Usage (from repository root):
    python tools/validate_delivery.py --all
    python tools/validate_delivery.py --paper jitmem-2609.27334
    python tools/validate_delivery.py --paper a-mem-2502.12110 --paper mem0-2504.19413
    python tools/validate_delivery.py --all --json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent.parent
PAPERS_DIR = ROOT / "papers"
EXPECTED_DISPLAY_KEYS = ("source", "analysis", "translation", "human_review", "browser")
LEGACY_TAG_RE = re.compile(r"\\tag\(\d+\)")
CONTENT_KEYS = (
    "source",
    "translation",
    "en",
    "zh",
    "text",
    "content",
    "caption_en",
    "caption_zh",
    "headers_en",
    "headers_zh",
    "rows",
    "table",
    "items",
    "entries",
    "lines",
    "cells",
    "math_latex",
    "latex",
    "formula",
    "title_en",
    "title_zh",
    "html",
    "markdown",
)
PAGE_KEYS = ("pdf_page", "page", "pages", "source_page", "pdf_pages")
MANIFEST_CANDIDATES = (
    "manifest.json",
    "extraction-manifest.json",
    "translation-crops.json",
)


class LocalLinkParser(HTMLParser):
    """Collect relative href/src attributes from an HTML file."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for attr, value in attrs:
            if attr in ("href", "src") and value:
                self.links.append((attr, value.strip()))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("utf-8")
    return hashlib.sha1(header + data).hexdigest()


def read_png_dimensions(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def is_external_or_virtual_link(raw: str) -> bool:
    if not raw or raw.startswith("#"):
        return True
    if "{{" in raw or "${" in raw:
        return True
    lower = raw.lower()
    if lower.startswith(("http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:")):
        return True
    return False


def check_html_links(html_path: Path, repo_root: Path, errors: list[str]) -> int:
    parser = LocalLinkParser()
    try:
        parser.feed(html_path.read_text(encoding="utf-8-sig"))
    except Exception as exc:
        errors.append(f"{html_path.relative_to(repo_root)}: failed to parse HTML ({exc})")
        return 0

    checked = 0
    for attr, raw in parser.links:
        if is_external_or_virtual_link(raw):
            continue
        parsed = urlsplit(raw)
        rel = unquote(parsed.path)
        if not rel:
            continue
        target = (repo_root / rel.lstrip("/")) if rel.startswith("/") else (html_path.parent / rel)
        checked += 1
        if not target.exists():
            errors.append(
                f"{html_path.relative_to(repo_root)}: broken local {attr}='{raw}'"
            )
    return checked


def extract_blocks_list(payload: Any) -> list[dict[str, Any]] | None:
    """Extract block dicts across both flat ('blocks') and sectioned ('sections[].blocks') schemas."""
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        collected: list[dict[str, Any]] = []
        matched_schema = False

        top_blocks = payload.get("blocks")
        if isinstance(top_blocks, list):
            matched_schema = True
            collected.extend(item for item in top_blocks if isinstance(item, dict))

        sections = payload.get("sections")
        if isinstance(sections, list):
            matched_schema = True
            for sec in sections:
                if isinstance(sec, dict) and isinstance(sec.get("blocks"), list):
                    collected.extend(item for item in sec["blocks"] if isinstance(item, dict))

        if matched_schema:
            return collected

        for key in ("items", "entries"):
            val = payload.get(key)
            if isinstance(val, list):
                return [item for item in val if isinstance(item, dict)]
    return None


def iter_strings(obj: Any):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from iter_strings(v)
    elif isinstance(obj, list):
        for item in obj:
            yield from iter_strings(item)


def validate_pdf_integrity(
    paper_dir: Path,
    metadata: dict[str, Any],
    repo_root: Path,
    errors: list[str],
    warnings: list[str],
) -> None:
    source_pdf_field = metadata.get("source_pdf")
    rel_pdf = "source/original.pdf"
    if isinstance(source_pdf_field, str) and source_pdf_field.strip():
        rel_pdf = source_pdf_field.strip()
    elif isinstance(source_pdf_field, dict) and source_pdf_field.get("path"):
        rel_pdf = str(source_pdf_field["path"]).strip()

    pdf_path = paper_dir / rel_pdf
    if not pdf_path.is_file():
        errors.append(f"missing locked PDF: {rel_pdf}")
        return

    header = pdf_path.read_bytes()[:5]
    if header != b"%PDF-":
        errors.append(f"{rel_pdf} does not start with a valid %PDF- header")
        return

    actual_size = pdf_path.stat().st_size
    actual_sha256: str | None = None

    def get_sha256() -> str:
        nonlocal actual_sha256
        if actual_sha256 is None:
            actual_sha256 = sha256_file(pdf_path)
        return actual_sha256

    if isinstance(source_pdf_field, dict):
        expected_size = source_pdf_field.get("size_bytes")
        if isinstance(expected_size, int) and actual_size != expected_size:
            errors.append(
                f"{rel_pdf} size mismatch: expected {expected_size}, got {actual_size}"
            )
        expected_sha = source_pdf_field.get("sha256")
        if isinstance(expected_sha, str) and expected_sha.strip():
            got = get_sha256()
            if got.lower() != expected_sha.strip().lower():
                errors.append(
                    f"{rel_pdf} sha256 mismatch: expected {expected_sha}, got {got}"
                )
        orig_path_str = source_pdf_field.get("original_path")
        if isinstance(orig_path_str, str) and orig_path_str.strip():
            orig_path = repo_root / orig_path_str.strip()
            if orig_path.is_file():
                if orig_path.stat().st_size != actual_size or sha256_file(orig_path) != get_sha256():
                    errors.append(
                        f"{rel_pdf} differs byte-for-byte from {orig_path_str}"
                    )
            else:
                warnings.append(
                    f"source_pdf.original_path not found on disk: {orig_path_str}"
                )

    integrity = metadata.get("source_pdf_integrity")
    if isinstance(integrity, dict):
        expected_size = integrity.get("size_bytes")
        if isinstance(expected_size, int) and actual_size != expected_size:
            errors.append(
                f"{rel_pdf} size mismatch (source_pdf_integrity): expected {expected_size}, got {actual_size}"
            )
        expected_sha256 = integrity.get("sha256")
        if isinstance(expected_sha256, str) and expected_sha256.strip():
            got = get_sha256()
            if got.lower() != expected_sha256.strip().lower():
                errors.append(
                    f"{rel_pdf} sha256 mismatch (source_pdf_integrity): expected {expected_sha256}, got {got}"
                )
        expected_git_sha = integrity.get("git_blob_sha")
        if isinstance(expected_git_sha, str) and expected_git_sha.strip():
            got_git = git_blob_sha1(pdf_path)
            if got_git.lower() != expected_git_sha.strip().lower():
                errors.append(
                    f"{rel_pdf} git blob sha1 mismatch: expected {expected_git_sha}, got {got_git}"
                )

    ext_sha = (
        metadata.get("extraction_progress", {})
        .get("figures", {})
        .get("source_pdf_sha256")
        if isinstance(metadata.get("extraction_progress"), dict)
        and isinstance(metadata.get("extraction_progress", {}).get("figures"), dict)
        else None
    )
    if isinstance(ext_sha, str) and ext_sha.strip():
        got = get_sha256()
        if got.lower() != ext_sha.strip().lower():
            errors.append(
                f"{rel_pdf} sha256 mismatch (extraction_progress.figures): expected {ext_sha}, got {got}"
            )


def resolve_manifest_asset(
    paper_dir: Path, manifest_dir: Path, raw_path: str
) -> Path:
    candidate = manifest_dir / raw_path
    if candidate.exists():
        return candidate
    alt = paper_dir / raw_path
    if alt.exists():
        return alt
    return candidate


def validate_figure_manifests(
    paper_dir: Path,
    repo_root: Path,
    errors: list[str],
    warnings: list[str],
) -> int:
    figures_dir = paper_dir / "assets" / "figures"
    if not figures_dir.is_dir():
        return 0

    validated_assets = 0
    for name in MANIFEST_CANDIDATES:
        manifest_path = figures_dir / name
        if not manifest_path.is_file():
            continue
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            errors.append(
                f"{manifest_path.relative_to(repo_root)}: invalid JSON ({exc})"
            )
            continue

        remote_only = (
            isinstance(data, dict)
            and data.get("extraction_status") == "remote_official_source_references_only"
        )

        entries: list[dict[str, Any]] = []
        if isinstance(data, list):
            entries = [e for e in data if isinstance(e, dict)]
        elif isinstance(data, dict):
            for key in ("figures", "assets", "crops", "items", "images", "files"):
                val = data.get(key)
                if isinstance(val, list):
                    entries.extend(e for e in val if isinstance(e, dict))
                elif isinstance(val, dict):
                    entries.extend(v for v in val.values() if isinstance(v, dict))

        for idx, entry in enumerate(entries):
            if remote_only:
                url = entry.get("url")
                if not isinstance(url, str) or not url.startswith(("http://", "https://")):
                    errors.append(
                        f"{manifest_path.relative_to(repo_root)}[{idx}]: remote-only manifest entry missing valid url"
                    )
                else:
                    validated_assets += 1
                continue

            raw_path = None
            for pkey in ("local_path", "output", "output_path", "file", "filename", "path", "src"):
                val = entry.get(pkey)
                if isinstance(val, str) and val.strip():
                    raw_path = val.strip()
                    break
            if not raw_path or is_external_or_virtual_link(raw_path):
                continue

            asset_path = resolve_manifest_asset(paper_dir, manifest_path.parent, raw_path)
            if not asset_path.is_file():
                errors.append(
                    f"{manifest_path.relative_to(repo_root)}[{idx}]: missing local asset '{raw_path}'"
                )
                continue

            validated_assets += 1
            expected_sha = entry.get("sha256")
            if isinstance(expected_sha, str) and expected_sha.strip():
                got_sha = sha256_file(asset_path)
                if got_sha.lower() != expected_sha.strip().lower():
                    errors.append(
                        f"{manifest_path.relative_to(repo_root)}[{idx}]: sha256 mismatch for '{raw_path}'"
                    )

            exp_w = entry.get("width") or entry.get("width_px")
            exp_h = entry.get("height") or entry.get("height_px")
            if asset_path.suffix.lower() == ".png" and isinstance(exp_w, int) and isinstance(exp_h, int):
                dims = read_png_dimensions(asset_path)
                if dims is None:
                    errors.append(
                        f"{manifest_path.relative_to(repo_root)}[{idx}]: invalid PNG header for '{raw_path}'"
                    )
                elif dims != (exp_w, exp_h):
                    errors.append(
                        f"{manifest_path.relative_to(repo_root)}[{idx}]: PNG size mismatch for '{raw_path}': "
                        f"expected {exp_w}x{exp_h}, got {dims[0]}x{dims[1]}"
                    )

    return validated_assets


def validate_blocks(
    paper_dir: Path,
    workflow: dict[str, Any],
    repo_root: Path,
    errors: list[str],
    warnings: list[str],
) -> dict[str, int]:
    stats = {"block_files": 0, "blocks": 0, "legacy_tags": 0}
    blocks_dir = paper_dir / "translation" / "blocks"
    translation_meta = workflow.get("translation", {})
    is_complete = translation_meta.get("completion") == "complete"

    if not blocks_dir.is_dir():
        if is_complete:
            errors.append("translation.completion is 'complete' but translation/blocks/ is missing")
        return stats

    md_files = sorted(blocks_dir.glob("*.md"))
    if md_files:
        errors.append(
            f"translation/blocks/ must not contain Markdown files: {[p.name for p in md_files]}"
        )

    json_files = sorted(blocks_dir.glob("*.json"))
    stats["block_files"] = len(json_files)
    if is_complete and not json_files:
        errors.append("translation/blocks/ contains no .json files")
        return stats

    seen_ids: dict[str, str] = {}
    total_blocks = 0

    for jf in json_files:
        try:
            payload = json.loads(jf.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            errors.append(f"{jf.relative_to(repo_root)}: invalid JSON ({exc})")
            continue

        blocks = extract_blocks_list(payload)
        if blocks is None:
            errors.append(
                f"{jf.relative_to(repo_root)}: expected list or dict containing 'blocks' or 'sections'"
            )
            continue

        for idx, block in enumerate(blocks):
            total_blocks += 1
            block_id = block.get("id")
            if not isinstance(block_id, str) or not block_id.strip():
                errors.append(f"{jf.name}[{idx}]: missing or empty block 'id'")
            elif block_id in seen_ids:
                errors.append(
                    f"{jf.name}[{idx}]: duplicate block id '{block_id}' (first seen in {seen_ids[block_id]})"
                )
            else:
                seen_ids[block_id] = jf.name

            has_page = any(
                block.get(k) not in (None, "", [])
                for k in PAGE_KEYS
            )
            if not has_page:
                warnings.append(f"{jf.name}[{idx}] ({block_id}): missing pdf_page reference")

            has_content = any(
                block.get(k) not in (None, "", [], {})
                for k in CONTENT_KEYS
            )
            if not has_content:
                errors.append(f"{jf.name}[{idx}] ({block_id}): block has no recognizable content payload")

            for text_val in iter_strings(block):
                if LEGACY_TAG_RE.search(text_val):
                    stats["legacy_tags"] += 1
                    errors.append(
                        f"{jf.name}[{idx}] ({block_id}): legacy broken '\\tag(...)' syntax found; use '\\tag{{...}}'"
                    )
                    break

    stats["blocks"] = total_blocks
    expected_total = translation_meta.get("total_blocks")
    if is_complete and isinstance(expected_total, int) and total_blocks != expected_total:
        errors.append(
            f"block count mismatch: metadata workflow_status.translation.total_blocks={expected_total}, "
            f"actual={total_blocks}"
        )

    return stats


def validate_paper(
    paper_dir: Path,
    repo_root: Path,
    index_html_text: str,
    project_status_text: str,
) -> dict[str, Any]:
    paper_id = paper_dir.name
    errors: list[str] = []
    warnings: list[str] = []

    for rel in ("metadata.json", "README.md", "translation/README.md", "translation/QA_REPORT.md"):
        p = paper_dir / rel
        if not p.is_file():
            errors.append(f"missing required file: {rel}")
        elif p.stat().st_size == 0:
            errors.append(f"required file is empty: {rel}")

    meta_path = paper_dir / "metadata.json"
    metadata: dict[str, Any] = {}
    if meta_path.is_file():
        try:
            metadata = json.loads(meta_path.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            errors.append(f"metadata.json: invalid JSON ({exc})")

    if metadata:
        if metadata.get("paper_id") != paper_id:
            errors.append(
                f"metadata.json paper_id mismatch: expected '{paper_id}', got '{metadata.get('paper_id')}'"
            )

        workflow = metadata.get("workflow_status")
        if not isinstance(workflow, dict):
            errors.append("metadata.json missing 'workflow_status' object")
            workflow = {}
        else:
            display = workflow.get("display")
            if not isinstance(display, dict):
                errors.append("workflow_status missing 'display' object")
            elif tuple(display.keys()) != EXPECTED_DISPLAY_KEYS:
                errors.append(
                    f"workflow_status.display key order mismatch: expected {EXPECTED_DISPLAY_KEYS}, "
                    f"got {tuple(display.keys())}"
                )
    else:
        workflow = {}

    validate_pdf_integrity(paper_dir, metadata, repo_root, errors, warnings)
    block_stats = validate_blocks(paper_dir, workflow, repo_root, errors, warnings)

    html_links_checked = 0
    analysis_complete = workflow.get("analysis", {}).get("completion") == "complete"
    translation_complete = workflow.get("translation", {}).get("completion") == "complete"

    analysis_html = paper_dir / "analysis" / "index.html"
    if analysis_complete and not analysis_html.is_file():
        errors.append("analysis.completion is 'complete' but analysis/index.html is missing")
    elif analysis_html.is_file():
        html_links_checked += check_html_links(analysis_html, repo_root, errors)

    translation_html = paper_dir / "translation" / "index.html"
    if translation_complete and not translation_html.is_file():
        errors.append("translation.completion is 'complete' but translation/index.html is missing")
    elif translation_html.is_file():
        html_links_checked += check_html_links(translation_html, repo_root, errors)

    qa_html = paper_dir / "qa.html"
    if qa_html.is_file():
        html_links_checked += check_html_links(qa_html, repo_root, errors)

    assets_checked = validate_figure_manifests(paper_dir, repo_root, errors, warnings)

    if index_html_text and f'data-paper-id="{paper_id}"' not in index_html_text:
        errors.append(f"paper '{paper_id}' is not registered in root index.html")
    if project_status_text and paper_id not in project_status_text:
        errors.append(f"paper '{paper_id}' is not listed in PROJECT_STATUS.md")

    return {
        "paper_id": paper_id,
        "status": "PASS" if not errors else "FAIL",
        "block_files": block_stats["block_files"],
        "blocks": block_stats["blocks"],
        "html_links_checked": html_links_checked,
        "assets_checked": assets_checked,
        "errors": errors,
        "warnings": warnings,
    }


def discover_papers(papers_dir: Path) -> list[Path]:
    if not papers_dir.is_dir():
        return []
    return sorted(
        p for p in papers_dir.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Unified metadata-driven delivery validator for Agent Memory Paper Lab."
    )
    parser.add_argument(
        "--paper",
        action="append",
        dest="papers",
        help="Validate specific paper_id under papers/ (can be repeated). Defaults to --all.",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Validate all paper archives under papers/.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="Repository root directory (default: auto-detected).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output machine-readable JSON summary.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    repo_root = args.root.resolve()
    papers_dir = repo_root / "papers"

    if args.papers:
        targets = [papers_dir / pid for pid in args.papers]
    else:
        targets = discover_papers(papers_dir)

    if not targets:
        print("ERROR: no paper archives found to validate.", file=sys.stderr)
        return 1

    index_html_path = repo_root / "index.html"
    project_status_path = repo_root / "PROJECT_STATUS.md"
    index_html_text = index_html_path.read_text(encoding="utf-8-sig") if index_html_path.is_file() else ""
    project_status_text = project_status_path.read_text(encoding="utf-8-sig") if project_status_path.is_file() else ""

    results: list[dict[str, Any]] = []
    any_failure = False

    for target in targets:
        if not target.is_dir():
            res = {
                "paper_id": target.name,
                "status": "FAIL",
                "block_files": 0,
                "blocks": 0,
                "html_links_checked": 0,
                "assets_checked": 0,
                "errors": [f"paper directory does not exist: papers/{target.name}"],
                "warnings": [],
            }
        else:
            res = validate_paper(target, repo_root, index_html_text, project_status_text)

        if args.strict and res["warnings"]:
            res["errors"].extend(f"[strict] {w}" for w in res["warnings"])
            res["status"] = "FAIL"

        if res["status"] != "PASS":
            any_failure = True
        results.append(res)

    if args.as_json:
        print(json.dumps({"results": results, "passed": not any_failure}, ensure_ascii=False, indent=2))
    else:
        for res in results:
            summary = (
                f"[{res['status']}] {res['paper_id']} "
                f"(files={res['block_files']}, blocks={res['blocks']}, "
                f"links={res['html_links_checked']}, assets={res['assets_checked']})"
            )
            print(summary)
            for w in res["warnings"]:
                print(f"  WARN: {w}")
            for err in res["errors"]:
                print(f"  ERROR: {err}")

        passed_count = sum(1 for r in results if r["status"] == "PASS")
        print(f"\nDelivery validation summary: {passed_count}/{len(results)} passed.")

    return 1 if any_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
