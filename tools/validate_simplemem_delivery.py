#!/usr/bin/env python3
"""Static delivery checks for the SimpleMem paper archive."""
from __future__ import annotations

import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers/simplemem-2601.02553"
BLOCK_DIR = PAPER / "translation/blocks"
EXPECTED_BLOCKS = 127
EXPECTED_TABLE_ROWS = {
    "table-001": 24, "table-002": 8, "table-003": 32,
    "table-004": 4, "table-005": 4, "table-006": 3, "table-007": 12,
}
EXPECTED_KINDS = {
    "title": 1, "paragraph": 81, "heading": 22, "figure": 3,
    "equation": 6, "table": 7, "subheading": 2, "references": 1, "prompt": 4,
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def git_blob_sha(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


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
    require(metadata["paper_id"] == "simplemem-2601.02553", "paper_id mismatch")
    require(metadata["title"] == "SimpleMem: Efficient Lifelong Memory for LLM Agents", "paper title mismatch")
    require(metadata["source"]["id"] == "2601.02553" and metadata["source"]["version"] == "v3", "source version mismatch")
    require(metadata["source_pdf"]["pages"] == 14, "source PDF page count mismatch")

    archive_pdf = PAPER / "source/original.pdf"
    root_pdf = ROOT / "papers_pdf_original/SimpleMem.pdf"
    require(archive_pdf.is_file() and root_pdf.is_file(), "source PDF is missing")
    require(archive_pdf.read_bytes() == root_pdf.read_bytes(), "archived PDF differs from papers_pdf/SimpleMem.pdf")
    require(git_blob_sha(archive_pdf) == metadata["source_pdf"]["github_blob_sha"], "source PDF Git blob SHA mismatch")
    require(archive_pdf.stat().st_size == metadata["source_pdf"]["size_bytes"], "source PDF byte size mismatch")

    files = sorted(BLOCK_DIR.glob("*.json"))
    require(len(files) == 7, f"expected 7 JSON block files, got {len(files)}")
    blocks: list[dict] = []
    for path in files:
        payload = json.loads(path.read_text(encoding="utf-8"))
        require(isinstance(payload, list), f"{path.name} must contain a JSON array")
        blocks.extend(payload)

    ids = [block.get("id") for block in blocks]
    require(len(blocks) == EXPECTED_BLOCKS, f"expected {EXPECTED_BLOCKS} blocks, got {len(blocks)}")
    require(all(ids) and len(set(ids)) == len(ids), "block IDs must be present and unique")
    for block in blocks:
        require(block.get("review_status") == "cross_checked", f"block not cross_checked: {block.get('id')}")
        require(block.get("source", {}).get("text"), f"missing source text: {block.get('id')}")
        require(block.get("translation", {}).get("text"), f"missing translation text: {block.get('id')}")
        require(1 <= block.get("pdf_page", 0) <= 14, f"invalid PDF page: {block.get('id')}")

    kinds: dict[str, int] = {}
    for block in blocks:
        kinds[block["kind"]] = kinds.get(block["kind"], 0) + 1
    require(kinds == EXPECTED_KINDS, f"block kind counts mismatch: {kinds}")

    tables = {block["id"]: block for block in blocks if block["kind"] == "table"}
    require(set(tables) == set(EXPECTED_TABLE_ROWS), "table IDs do not match Table 1–7")
    for table_id, expected_rows in EXPECTED_TABLE_ROWS.items():
        table = tables[table_id]["table"]
        headers, rows = table["headers_source"], table["rows"]
        require(len(rows) == expected_rows, f"{table_id}: expected {expected_rows} rows, got {len(rows)}")
        require(len(headers) == len(table["headers_translation"]), f"{table_id}: bilingual header count mismatch")
        for index, row in enumerate(rows):
            require(len(row) == len(headers), f"{table_id}: row {index + 1} has {len(row)} cells, expected {len(headers)}")

    figures = [block for block in blocks if block["kind"] == "figure"]
    require(len(figures) == 3, "expected three figures")
    manifest = json.loads((PAPER / "assets/figures/translation-crops.json").read_text(encoding="utf-8"))
    for figure in figures:
        crop = next((item for item in manifest["figures"] if item["id"] == figure["id"]), None)
        require(crop is not None and figure.get("asset_url") == "../assets/figures/" + crop["file"], f"missing recorded PDF crop: {figure['id']}")
        import hashlib
        path = PAPER / "assets/figures" / crop["file"]
        require(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == crop["sha256"], f"figure crop missing or altered: {figure['id']}")

    equations = [block for block in blocks if block["kind"] == "equation"]
    require({block["id"] for block in equations} == {
        "sec21-eq-001", "sec21-eq-002", "sec21-eq-003",
        "sec23-eq-004", "sec23-eq-005", "sec23-eq-006",
    }, "equation IDs do not match equations (1)–(6)")
    for equation in equations:
        require("\\(" in equation["source"]["text"] or "\\[" in equation["source"]["text"], f"source formula missing MathJax delimiters: {equation['id']}")
        require("\\(" in equation["translation"]["text"] or "\\[" in equation["translation"]["text"], f"translated formula missing MathJax delimiters: {equation['id']}")

    references = next(block for block in blocks if block["kind"] == "references")
    reference_entries = references["source"]["text"].split("\n\n")[1:]
    require(len(reference_entries) == 40, f"expected 40 references, got {len(reference_entries)}")

    translation_html = PAPER / "translation/index.html"
    analysis_html = PAPER / "analysis/index.html"
    require(translation_html.is_file() and analysis_html.is_file(), "translation or analysis HTML is missing")
    translation_text = translation_html.read_text(encoding="utf-8")
    for name in [
        "01-frontmatter-introduction.json", "02-architecture.json", "03-experiments-results.json",
        "04-efficiency-ablation-case.json", "05-related-work-references.json",
        "06-appendix-a-prompts.json", "07-appendix-b.json",
    ]:
        require(name in translation_text, f"translation page does not load {name}")
    require("已加载 " in translation_text and "blocks.length" in translation_text, "translation renderer missing block-count feedback")
    require("MathJax" in translation_text and "tex-chtml.js" in translation_text, "MathJax renderer missing")
    require("figure-fallback" in translation_text, "translation figure fallback is missing")
    analysis_text = analysis_html.read_text(encoding="utf-8")
    require("Table 4，PDF p.7" in analysis_text, "Table 4 PDF page reference is incorrect")
    require("Table 5，PDF pp.7–8" in analysis_text, "Table 5 PDF page reference is incorrect")
    require("Figure 3，PDF pp.7–8" in analysis_text, "Figure 3 PDF page reference is incorrect")
    require("figure-fallback" in analysis_text, "analysis figure fallback is missing")

    for html_path in [translation_html, analysis_html, ROOT / "index.html"]:
        check_local_references(html_path)

    require(metadata["status"]["translation"] == "cross_checked", "translation status is stale")
    require(metadata["status"]["analysis"] == "cross_checked", "analysis status is stale")
    require(metadata["status"]["publication"] == "pending_independent_human_review", "human review boundary missing")
    require(not metadata["quality_boundary"]["independent_human_review"], "human review must not be falsely claimed")
    require(metadata["quality_boundary"]["browser_acceptance"] == "passed", "browser acceptance must be recorded as passed")
    require(metadata["quality_boundary"]["browser_acceptance_run_id"] == 41993784099, "browser acceptance run ID mismatch")
    require(not (ROOT / "papers/simplemem-semantic-denoising").exists(), "obsolete paper ID directory still exists")

    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("simplemem-2601.02553/analysis/index.html" in index_text, "paper index missing analysis link")
    require("simplemem-2601.02553/translation/index.html" in index_text, "paper index missing translation link")
    status_text = (ROOT / "PROJECT_STATUS.md").read_text(encoding="utf-8")
    require("simplemem-2601.02553" in status_text and "127/127 内容块原文核验完成（cross_checked）" in status_text, "project status missing SimpleMem entry")

    print(
        "PASS: "
        f"{len(blocks)} bilingual blocks; {len(equations)} equations; "
        f"{len(tables)} tables; {len(reference_entries)} references; "
        f"{len(figures)} original-figure references; source PDF blob and byte identity verified."
    )


if __name__ == "__main__":
    main()
