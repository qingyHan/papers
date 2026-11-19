#!/usr/bin/env python3
"""Static acceptance checks for the A-Mem paper delivery."""
from __future__ import annotations

import hashlib
import json
import re
import struct
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers/a-mem-2502.12110"
BLOCK_DIR = PAPER / "translation/blocks"
EXPECTED_FILES = 10
EXPECTED_BLOCKS = 227
EXPECTED_TABLE_ROWS = {
    "sec-4-table-001": 30,
    "sec-4-table-002": 3,
    "sec-4-table-003": 3,
    "sec-4-table-004": 12,
    "app-a-table-005": 30,
    "app-a-table-006": 30,
    "app-a-table-007": 9,
    "app-a-table-008": 6,
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.references.append(value)


def check_html_references(html_path: Path) -> int:
    parser = ReferenceParser()
    parser.feed(html_path.read_text(encoding="utf-8"))
    checked = 0
    for value in parser.references:
        parsed = urlsplit(value)
        if parsed.scheme or parsed.netloc or value.startswith("#") or value.startswith("data:"):
            continue
        if not parsed.path:
            continue
        target = (html_path.parent / unquote(parsed.path)).resolve()
        require(target.is_file(), f"broken local reference in {html_path.relative_to(ROOT)}: {value}")
        checked += 1
    return checked


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as stream:
        header = stream.read(24)
    require(header[:8] == b"\x89PNG\r\n\x1a\n", f"invalid PNG signature: {path}")
    return struct.unpack(">II", header[16:24])


def main() -> None:
    files = sorted(BLOCK_DIR.glob("*.json"))
    require(len(files) == EXPECTED_FILES, f"expected {EXPECTED_FILES} block files, got {len(files)}")

    blocks: list[dict] = []
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        require(isinstance(payload.get("blocks"), list), f"missing blocks array: {path.name}")
        blocks.extend(payload["blocks"])

    ids = [block.get("id") for block in blocks]
    require(len(blocks) == EXPECTED_BLOCKS, f"expected {EXPECTED_BLOCKS} blocks, got {len(blocks)}")
    require(len(set(ids)) == len(ids) and all(ids), "block IDs must be present and unique")
    for block in blocks:
        require(block.get("review_status") == "cross_checked", f"block not cross_checked: {block.get('id')}")
        require(block.get("source", {}).get("text"), f"missing source text: {block.get('id')}")
        require(block.get("translation", {}).get("text"), f"missing translation text: {block.get('id')}")
        require(block.get("pdf_page") is not None, f"missing PDF page: {block.get('id')}")
        require(not block.get("image_url"), f"remote image URL remains: {block.get('id')}")

    kinds: dict[str, int] = {}
    for block in blocks:
        kinds[block["kind"]] = kinds.get(block["kind"], 0) + 1
    require(kinds.get("eq") == 25, f"expected 25 equations, got {kinds.get('eq')}")
    require(kinds.get("table") == 8, f"expected 8 tables, got {kinds.get('table')}")
    require(kinds.get("ref") == 39, f"expected 39 references, got {kinds.get('ref')}")
    require(kinds.get("checklist") == 17, f"expected 17 checklist blocks, got {kinds.get('checklist')}")
    require(sum(block["id"].startswith("checklist-q") for block in blocks) == 16, "expected 16 checklist questions")

    figures = [b for b in blocks if b["kind"] == "fig"]
    require(len(figures) == 5 and all(not b["id"].endswith("-labels") for b in figures), "expected five figures without extra label blocks")
    first_figure = next(b for b in figures if b["id"] == "sec-1-fig-001")
    require(first_figure["source"]["text"].startswith("Figure 1:") and first_figure["translation"]["text"].startswith("图 1："), "Figure 1 caption must exclude subfigure labels")
    require(first_figure["asset_refs"] == ["assets/figures/figure-01-complete-p2.png"], "Figure 1 must use the complete PDF crop")

    equations = sorted((b for b in blocks if b["kind"] == "eq"), key=lambda b: int(re.search(r"(\d+)$", b["id"]).group(1)))
    for number, block in enumerate(equations, start=1):
        latex = block.get("math_latex", "")
        require(re.search(rf"\\tag\{{{number}\}}$", latex) is not None, f"incorrect MathJax tag for equation {number}")
        require(re.search(r"\\tag\(\d+\)", latex) is None, f"legacy tag syntax in {block['id']}")

    tables = {block["id"]: block["table"] for block in blocks if block["kind"] == "table"}
    require(set(tables) == set(EXPECTED_TABLE_ROWS), "table IDs do not match Table 1–8")
    for table_id, expected_rows in EXPECTED_TABLE_ROWS.items():
        table = tables[table_id]
        columns, rows = table["columns"], table["rows"]
        require(len(rows) == expected_rows, f"{table_id}: expected {expected_rows} rows, got {len(rows)}")
        for row in rows:
            if "values" not in row:
                continue
            prefix = 2 if "model_family" in row else 1 if ("model" in row or "method" in row) else 0
            require(prefix + len(row["values"]) == len(columns), f"{table_id}: row width mismatch")
        groups = table.get("column_groups", [])
        if groups:
            leaf_count = sum(
                max(1, len(subgroup.get("subcols", [])))
                for group in groups
                for subgroup in group.get("subgroups", [])
            )
            require(leaf_count > 0, f"{table_id}: empty hierarchical column groups")
            require(len(columns) - leaf_count in {1, 2}, f"{table_id}: incorrect fixed-column count")
    require(tables["sec-4-table-001"].get("group_model_variants") is True, "Table 1 model groups missing")
    require(tables["app-a-table-005"].get("group_model_variants") is True, "Table 5 model groups missing")
    require(tables["app-a-table-006"].get("group_model_variants") is True, "Table 6 model groups missing")
    require(tables["app-a-table-007"].get("group_rows_by_model") is True, "Table 7 model groups missing")
    require(tables["sec-4-table-004"].get("group_rows_by_memory_size") is True, "Table 4 memory-size groups missing")

    pdf = PAPER / "source/original.pdf"
    manifest_path = PAPER / "assets/figures/extraction-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(sha256(pdf) == manifest["source_pdf_sha256"], "source PDF SHA-256 does not match extraction manifest")
    require(len(manifest["figures"]) == 4, "expected Figure 1 and 3–5 manifest entries")
    for figure in manifest["figures"]:
        path = PAPER / "assets/figures" / figure["file"]
        require(path.is_file(), f"missing figure asset: {path}")
        require(sha256(path) == figure["sha256"], f"figure SHA-256 mismatch: {path.name}")
        width, height = png_size(path)
        require([width, height] == figure["pixel_size"], f"figure dimensions mismatch: {path.name}")

    for block in blocks:
        if block["kind"] == "fig":
            for asset in block.get("asset_refs", []):
                require((PAPER / asset).is_file(), f"missing referenced figure asset: {asset}")

    metadata = json.loads((PAPER / "metadata.json").read_text(encoding="utf-8"))
    require(metadata["status"]["translation"] == "cross_checked", "metadata translation status is stale")
    require(metadata["analysis_progress"]["status"] == "cross_checked", "metadata analysis status is stale")
    require(metadata["quality_review"]["status"] == "cross_checked", "metadata quality status is stale")
    require(metadata["status"]["human_review"] == "independent_human_signoff_pending", "human signoff boundary is missing")

    translation_html = PAPER / "translation/index.html"
    analysis_html = PAPER / "analysis/index.html"
    require("tags:'ams'" in translation_html.read_text(encoding="utf-8"), "MathJax AMS tag support missing")
    require("tex-mml-chtml.js" in analysis_html.read_text(encoding="utf-8"), "MathJax missing from analysis page")
    checked_refs = sum(check_html_references(path) for path in [translation_html, analysis_html, ROOT / "index.html"])

    print(
        "PASS: "
        f"{len(blocks)} blocks; {len(equations)} equations; {len(tables)} tables; "
        f"{kinds['ref']} references; 16 checklist questions; "
        f"{len(manifest['figures'])} PDF-extracted figures; {checked_refs} local HTML references."
    )


if __name__ == "__main__":
    main()
