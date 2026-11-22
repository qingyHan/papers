#!/usr/bin/env python3
"""Static delivery checks for the Storage-to-Experience survey archive."""
from __future__ import annotations

import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers/storage-to-experience-acl.2069"
PDF_SHA = "2f4c0b4f7acc5a06a7bf54c051139596251bea6484b7986653590995ea1d2a1e"
EXPECTED_BLOCKS = 381
EXPECTED_KINDS = {
    "title": 1, "paragraph": 89, "heading": 30, "figure": 4,
    "equation": 6, "table": 3, "reference": 248,
}
EXPECTED_TABLE_ROWS = {"table-001": 4, "table-002": 14, "table-003": 19}
FIGURES = {
    "c0016": "figure-01-p2.png",
    "c0040": "figure-02-p4.png",
    "c0058": "figure-03-p7.png",
    "c0093": "figure-04-p22.png",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


class ReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.references.append(value)


def check_local_references(html_path: Path) -> None:
    parser = ReferenceParser()
    parser.feed(html_path.read_text(encoding="utf-8"))
    for value in parser.references:
        parsed = urlsplit(value)
        if parsed.scheme or parsed.netloc or value.startswith("#") or value.startswith("data:") or not parsed.path:
            continue
        target = (html_path.parent / unquote(parsed.path)).resolve()
        require(target.is_file(), f"broken local reference in {html_path.relative_to(ROOT)}: {value}")


def main() -> None:
    metadata = json.loads((PAPER / "metadata.json").read_text(encoding="utf-8"))
    require(metadata["paper_id"] == "storage-to-experience-acl.2069", "paper_id mismatch")
    require(metadata["source"]["id"] == "2026.findings-acl.2069", "anthology id mismatch")
    require(metadata["source_pdf"]["pages"] == 31, "page count mismatch")
    require(metadata["workflow_status"]["translation"]["total_blocks"] == EXPECTED_BLOCKS, "metadata block count mismatch")
    require(metadata["related_preprint"]["policy"].startswith("Earlier preprint"), "preprint boundary missing")

    archive_pdf = PAPER / "source/original.pdf"
    root_pdf = ROOT / "papers_pdf_original/From Storage to Experience-acl.2069.pdf"
    require(archive_pdf.is_file() and root_pdf.is_file(), "source PDF is missing")
    require(archive_pdf.read_bytes() == root_pdf.read_bytes(), "archived PDF differs from the user original")
    require(hashlib.sha256(archive_pdf.read_bytes()).hexdigest() == PDF_SHA, "source PDF SHA-256 mismatch")

    blocks: list[dict] = []
    for path in sorted((PAPER / "translation/blocks").glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        require(isinstance(payload, list), f"{path.name} must contain a JSON array")
        blocks.extend(payload)
    ids = [block.get("id") for block in blocks]
    require(len(blocks) == EXPECTED_BLOCKS, f"expected {EXPECTED_BLOCKS} blocks, got {len(blocks)}")
    require(all(ids) and len(set(ids)) == len(ids), "block IDs must be present and unique")
    kinds: dict[str, int] = {}
    pages: set[int] = set()
    for block in blocks:
        require(block.get("source", {}).get("text"), f"missing source: {block.get('id')}")
        require(block.get("translation", {}).get("text"), f"missing translation: {block.get('id')}")
        require(block.get("review_status") == "cross_checked", f"block not cross_checked: {block.get('id')}")
        kinds[block["kind"]] = kinds.get(block["kind"], 0) + 1
        raw = str(block["pdf_page"]).replace("–", "-")
        if "-" in raw:
            start, end = raw.split("-", 1)
            pages.update(range(int(start), int(end) + 1))
        else:
            pages.add(int(raw))
    require(kinds == EXPECTED_KINDS, f"kind counts mismatch: {kinds}")
    require(pages == set(range(1, 32)), f"PDF page coverage is {sorted(pages)}")

    equations = [block for block in blocks if block["kind"] == "equation"]
    require(len(equations) == 6, "expected equations (1)–(6)")
    for equation in equations:
        require("\\" in equation["math_latex"], f"equation missing LaTeX: {equation['id']}")
        require(equation["translation"]["text"] == equation["math_latex"], f"equation translation altered: {equation['id']}")

    figures = {block["id"]: block for block in blocks if block["kind"] == "figure"}
    require(set(figures) == set(FIGURES), "figure IDs do not match Figure 1–4")
    manifest = json.loads((PAPER / "assets/figures/manifest.json").read_text(encoding="utf-8"))
    by_file = {item["file"]: item for item in manifest["figures"]}
    for block_id, filename in FIGURES.items():
        require(figures[block_id].get("asset_url") == "../assets/figures/" + filename, f"figure path mismatch: {block_id}")
        path = PAPER / "assets/figures" / filename
        require(path.is_file(), f"missing figure file: {filename}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == by_file[filename]["sha256"], f"figure hash mismatch: {filename}")
        require("Figure" not in path.read_bytes()[:16].decode("latin1", errors="ignore"), "figure files are binary crops")

    tables = {block["id"]: block for block in blocks if block["kind"] == "table"}
    for table_id, expected in EXPECTED_TABLE_ROWS.items():
        table = tables[table_id]["table"]
        require(len(table["rows"]) == expected, f"{table_id}: expected {expected} rows")
        require(len(table["headers_source"]) == len(table["headers_translation"]), f"{table_id}: header languages differ")
        for index, row in enumerate(table["rows"]):
            require(len(row) == len(table["headers_source"]), f"{table_id}: row {index + 1} width mismatch")

    references = [block for block in blocks if block["kind"] == "reference"]
    require(len(references) == 248, "expected 248 references")
    require(all("（" in block["translation"]["text"] for block in references), "a reference is missing its Chinese title")

    display = "381/381 内容块原文核验完成（cross_checked）"
    for path in (
        ROOT / "index.html",
        ROOT / "PROJECT_STATUS.md",
        PAPER / "README.md",
        PAPER / "translation/index.html",
        PAPER / "analysis/index.html",
        PAPER / "qa.html",
    ):
        require(display in path.read_text(encoding="utf-8"), f"{path.relative_to(ROOT)} missing translation status")

    for html_path in (PAPER / "translation/index.html", PAPER / "analysis/index.html", PAPER / "qa.html", ROOT / "index.html"):
        check_local_references(html_path)

    print(f"PASS: {len(blocks)} blocks, 6 equations, 4 figures, 3 tables, 248 references, PDF identity")


if __name__ == "__main__":
    main()
