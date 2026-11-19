#!/usr/bin/env python3
"""Static acceptance checks for the MemoryOS paper archive."""
from __future__ import annotations

import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers/memoryos-2506.06326"
BLOCK_DIR = PAPER / "translation/blocks"
EXPECTED_BLOCKS = 122
EXPECTED = {"heading": 28, "paragraph": 61, "equation": 5, "figure": 4, "table": 3, "reference": 21}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


class RefParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.refs.append(value)


def check_local_refs(path: Path) -> int:
    parser = RefParser()
    parser.feed(path.read_text(encoding="utf-8"))
    checked = 0
    for ref in parser.refs:
        parsed = urlsplit(ref)
        if parsed.scheme or parsed.netloc or ref.startswith("#") or ref.startswith("data:"):
            continue
        if not parsed.path:
            continue
        target = (path.parent / unquote(parsed.path)).resolve()
        require(target.is_file(), f"broken local reference in {path.relative_to(ROOT)}: {ref}")
        checked += 1
    return checked


def main() -> None:
    names = [
        "01-frontmatter.json",
        "02-method.json",
        "03-experiments.json",
        "04-conclusion-references.json",
    ]
    docs = [json.loads((BLOCK_DIR / name).read_text(encoding="utf-8")) for name in names]
    blocks = [block for doc in docs for section in doc["sections"] for block in section["blocks"]]
    ids = [block.get("id") for block in blocks]
    require(len(blocks) == EXPECTED_BLOCKS, f"expected {EXPECTED_BLOCKS} blocks, found {len(blocks)}")
    require(len(set(ids)) == len(ids) and all(ids), "block IDs must be present and unique")

    counts: dict[str, int] = {}
    pages: set[int] = set()
    for block in blocks:
        kind = block.get("kind")
        counts[kind] = counts.get(kind, 0) + 1
        require(block.get("en"), f"missing English source: {block.get('id')}")
        require(block.get("zh"), f"missing Chinese translation: {block.get('id')}")
        require(block.get("pdf_page"), f"missing PDF page: {block.get('id')}")
        require(block.get("review_status") == "cross_checked", f"not cross_checked: {block.get('id')}")
        for page in re.split(r"[–-]", str(block["pdf_page"])):
            if page.strip().isdigit():
                pages.add(int(page.strip()))
        if kind == "equation":
            require(block.get("latex"), f"missing LaTeX: {block.get('id')}")
        if kind == "figure":
            manifest = json.loads((PAPER / "assets/figures/translation-crops.json").read_text(encoding="utf-8"))
            crop = next((item for item in manifest["figures"] if item["id"] == block["id"]), None)
            require(crop is not None and block.get("src") == "../assets/figures/" + crop["file"],
                    f"figure is not a recorded PDF crop: {block.get('id')}")
            import hashlib
            path = PAPER / "assets/figures" / crop["file"]
            require(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == crop["sha256"],
                    f"figure crop missing or altered: {block.get('id')}")
            require(block.get("caption_en") and block.get("caption_zh"), f"missing bilingual figure caption: {block.get('id')}")
        if kind == "table":
            require(len(block["rows_en"]) == len(block["rows_zh"]), f"bilingual row count mismatch: {block.get('id')}")
            require(all(len(row) == len(block["headers_en"]) for row in block["rows_en"]),
                    f"English table row width mismatch: {block.get('id')}")
            require(all(len(row) == len(block["headers_zh"]) for row in block["rows_zh"]),
                    f"Chinese table row width mismatch: {block.get('id')}")

    require(counts == EXPECTED, f"unexpected block-kind counts: {counts}")
    require(pages == set(range(1, 10)), f"PDF page coverage mismatch: {sorted(pages)}")
    require(len([b for b in blocks if b["id"].startswith("abs-")]) == 1,
            "the single-paragraph abstract must remain one block")

    table2 = next(b for b in blocks if b.get("id") == "exp-026")
    for rows, label in ((table2["rows_en"], "Improvement (%)"), (table2["rows_zh"], "提升幅度")):
        improvements = [row for row in rows if row[1] == label]
        require(len(improvements) == 2, f"Table 2 {label} rows missing")
        require(all("↑" in value for row in improvements for value in row[2:10]),
                f"Table 2 {label} arrows missing")

    metadata = json.loads((PAPER / "metadata.json").read_text(encoding="utf-8"))
    require(metadata["content"]["translation"]["block_count"] == EXPECTED_BLOCKS,
            "metadata translation block_count is stale")
    require(metadata["source_pdf_pages"] == 9, "metadata PDF page count mismatch")
    source_pdf = PAPER / "source/original.pdf"
    require(source_pdf.is_file(), "locked source PDF is missing")
    pdf_bytes = source_pdf.read_bytes()
    actual_blob_sha = hashlib.sha1(b"blob " + str(len(pdf_bytes)).encode("ascii") + b"\0" + pdf_bytes).hexdigest()
    require(len(pdf_bytes) == metadata["source_pdf_bytes"], "source PDF byte size mismatch")
    require(actual_blob_sha == metadata["source_pdf_blob_sha"], "source PDF Git blob SHA does not match the archived bytes")
    require(metadata["source_pdf_blob_sha"] == json.loads(
        (PAPER / "assets/figures/manifest.json").read_text(encoding="utf-8")
    )["source_pdf_blob_sha"], "PDF blob identity differs between metadata and figure manifest")

    manifest = json.loads((PAPER / "assets/figures/manifest.json").read_text(encoding="utf-8"))
    require(manifest["extraction_status"] == "remote_official_source_references_only",
            "figure extraction status must not imply local PNG extraction")
    require(len(manifest["figures"]) == 4, "expected four figure manifest entries")
    for figure in manifest["figures"]:
        require(figure["url"].startswith("https://arxiv.org/html/2506.06326v1/"),
                f"figure URL not pinned to arXiv v1: {figure['number']}")

    translation = PAPER / "translation/index.html"
    analysis = PAPER / "analysis/index.html"
    translation_html = translation.read_text(encoding="utf-8")
    require(all(f"blocks/{name}" in translation_html for name in names),
            "translation reader does not load all four JSON files")
    require("tex-mml-chtml.js" in translation_html and "tex-mml-chtml.js" in analysis.read_text(encoding="utf-8"),
            "MathJax is missing from one of the pages")
    require("@media" in translation_html and "@media" in analysis.read_text(encoding="utf-8"),
            "responsive layout rules are missing")
    require(check_local_refs(translation) >= 4, "too few local translation references checked")
    require(check_local_refs(analysis) >= 4, "too few local analysis references checked")
    require(check_local_refs(ROOT / "index.html") >= 2, "catalog links were not checked")

    readme = (PAPER / "README.md").read_text(encoding="utf-8")
    qa = (PAPER / "translation/QA_REPORT.md").read_text(encoding="utf-8")
    catalog = (ROOT / "index.html").read_text(encoding="utf-8")
    status = (ROOT / "PROJECT_STATUS.md").read_text(encoding="utf-8")
    require("122/122 内容块原文核验完成" in readme and "122 个结构化内容块" in (PAPER / "translation/README.md").read_text(encoding="utf-8"),
            "README block counts are stale")
    require("| 双语结构化内容块 | 122 个 |" in qa and "122 个内容块完成" in qa,
            "QA report block counts are stale")
    require("122/122 内容块原文核验完成" in catalog, "catalog block count is stale")
    require("122/122 内容块原文核验完成" in status, "project status block count is stale")

    print("PASS: 122 unique bilingual blocks; 9/9 pages; 5 equations; 3 tables; 4 figures; 21 references; local links and metadata consistent.")


if __name__ == "__main__":
    main()
