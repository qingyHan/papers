#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, re, struct
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import fitz

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers/mem0-2504.19413"
BLOCK_DIR = PAPER / "translation/blocks"
TRANSLATION = PAPER / "translation/index.html"
ANALYSIS = PAPER / "analysis/index.html"
INDEX = ROOT / "index.html"
STATUS = ROOT / "PROJECT_STATUS.md"
EXPECTED_COUNTS = {"heading": 20, "paragraph": 63, "list": 1, "figure": 4, "table": 2, "reference": 30, "code": 5}
EXPECTED_PAPERS = ["a-mem-2502.12110", "lightmem-2510.18866", "mem0-2504.19413", "memgpt-2310.08560", "memoryos-2506.06326", "simplemem-2601.02553"]

def require(ok, message):
    if not ok:
        raise SystemExit("FAIL: " + message)

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit("FAIL: invalid JSON " + str(path) + ": " + str(exc))

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def blob_sha(data):
    return hashlib.sha1(("blob " + str(len(data)) + "\0").encode("ascii") + data).hexdigest()

class RefParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.refs.append(value)

def check_html(path):
    source = path.read_text(encoding="utf-8")
    require(len(re.findall(r"<!doctype\s+html", source, re.I)) == 1, "doctype count: " + str(path))
    require(len(re.findall(r"<html\b", source, re.I)) == 1, "html element count: " + str(path))
    require(len(re.findall(r"<body\b", source, re.I)) == 1, "body start count: " + str(path))
    require(len(re.findall(r"</body\s*>", source, re.I)) == 1, "body end count: " + str(path))
    parser = RefParser()
    parser.feed(source)
    checked = 0
    for ref in parser.refs:
        parsed = urlsplit(ref)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        rel = unquote(parsed.path)
        target = (ROOT / rel.lstrip("/")) if rel.startswith("/") else (path.parent / rel)
        target = target.resolve()
        require(target.is_relative_to(ROOT.resolve()), "reference escapes repo: " + ref)
        require(target.is_file(), "broken local reference: " + ref + " in " + str(path))
        checked += 1
    return checked

def main():
    meta = load(PAPER / "metadata.json")
    require(meta["paper_id"] == "mem0-2504.19413", "paper id")
    require(meta["arxiv"]["id"] == "2504.19413" and meta["arxiv"]["version"] == "v1", "source version")
    require(meta["status"] == {"analysis": "cross_checked", "translation": "cross_checked"}, "review status")

    source = (PAPER / "source/original.pdf").read_bytes()
    root_source = (ROOT / "papers_pdf_original/Mem0.pdf").read_bytes()
    require(source == root_source, "root and archived PDF differ")
    require(sha256(source) == meta["source_pdf_sha256"], "PDF SHA-256 mismatch")
    require(blob_sha(source) == meta["source_pdf_git_blob_sha"], "PDF Git blob SHA mismatch")
    pdf = fitz.open(stream=source, filetype="pdf")
    page_count = pdf.page_count
    pdf.close()
    require(page_count == 23 and page_count == meta["source_pdf_pages"], "source PDF page count")

    manifest = load(PAPER / "assets/figures/manifest.json")
    require(manifest["source_pdf_sha256"] == sha256(source), "figure manifest source hash")
    require(manifest["source_pdf_bytes"] == len(source) and manifest["source_pdf_pages"] == 23, "figure manifest source metadata")
    figures = manifest["figures"]
    require(len(figures) == 4, "four figure crops required")
    expected_pages = [2, 4, 5, 12]
    figure_files = set()
    for number, (item, expected_page) in enumerate(zip(figures, expected_pages), 1):
        require(item["number"] == number and item["pdf_page"] == expected_page, "figure order/page mismatch")
        require(item["page_index_zero_based"] == expected_page - 1, "figure page index mismatch")
        image = PAPER / "assets/figures" / item["file"]
        data = image.read_bytes()
        require(sha256(data) == item["sha256"] and len(data) == item["bytes"], "figure hash/size mismatch")
        require(data[:8] == b"\x89PNG\r\n\x1a\n", "figure is not PNG")
        width, height = struct.unpack(">II", data[16:24])
        require((width, height) == (item["width_px"], item["height_px"]), "figure dimensions mismatch")
        figure_files.add(item["file"])

    block_files = sorted(BLOCK_DIR.glob("*.json"))
    require(len(block_files) == 3, "three block JSON files required")
    blocks = []
    for path in block_files:
        payload = load(path)
        require(payload["paper_id"] == meta["paper_id"], "block file paper id")
        for section in payload["sections"]:
            blocks.extend(section["blocks"])
    require(len(blocks) == 125, "125 bilingual blocks required")
    ids = [block["id"] for block in blocks]
    require(len(set(ids)) == len(ids), "duplicate block IDs")
    counts = Counter(block["kind"] for block in blocks)
    require(dict(counts) == EXPECTED_COUNTS, "block kind counts: " + str(dict(counts)))
    require(meta["content"]["translation"]["block_counts"] == EXPECTED_COUNTS, "metadata block counts")
    pages = set()
    table_rows = []
    figure_numbers = []
    for block in blocks:
        nums = [int(value) for value in re.findall(r"\d+", str(block["pdf_page"]))]
        require(nums and 1 <= nums[0] <= nums[-1] <= page_count, "invalid PDF page: " + block["id"])
        pages.update(range(nums[0], nums[-1] + 1))
        kind = block["kind"]
        if kind in {"heading", "paragraph", "reference", "code"}:
            require(block.get("en") and block.get("zh"), "missing bilingual text: " + block["id"])
        elif kind == "list":
            require(block["items"] and all(x.get("en") and x.get("zh") for x in block["items"]), "list translation: " + block["id"])
        elif kind == "figure":
            require(block.get("caption_en") and block.get("caption_zh"), "figure caption: " + block["id"])
            require((TRANSLATION.parent / block["image"]).is_file(), "figure image path: " + block["id"])
            figure_numbers.append(block["number"])
        elif kind == "table":
            he, hz, rows = block["headers_en"], block["headers_zh"], block["rows"]
            require(len(he) == len(hz) and all(len(row) == len(he) for row in rows), "table columns: " + block["id"])
            require(sum(x["colspan"] for x in block["group_headers"]) == len(he), "table group headers: " + block["id"])
            table_rows.append(len(rows))
    require(pages == set(range(1, 24)), "translation does not cover PDF pages 1–23")
    require(sorted(figure_numbers) == [1, 2, 3, 4], "figure blocks mismatch")
    require(table_rows == [11, 21], "table row counts mismatch: " + str(table_rows))
    require(figure_files == {x["file"] for x in figures}, "figure files mismatch")

    for path in [INDEX, TRANSLATION, ANALYSIS]:
        require(check_html(path) > 0, "no local HTML links: " + str(path))

    index = INDEX.read_text(encoding="utf-8")
    cards = re.findall(r'<article class="card paper-card" data-paper-id="[^"]+">([\s\S]*?)</article>', index)
    titles = [re.search(r"<h3>(.*?)</h3>", card).group(1) for card in cards]
    require(len(titles) == len(set(titles)) and titles.count("Mem0") == 1, "duplicate index cards or missing Mem0")
    mem0 = next(card for card in cards if "<h3>Mem0</h3>" in card)
    for href in ["papers/mem0-2504.19413/analysis/index.html", "papers/mem0-2504.19413/translation/index.html", "papers/mem0-2504.19413/translation/QA_REPORT.md", "papers/mem0-2504.19413/source/original.pdf"]:
        require(href in mem0, "Mem0 card missing link: " + href)

    status = STATUS.read_text(encoding="utf-8")
    rows = re.findall(r"^\| \x60([^\x60]+)\x60 \|", status, re.M)
    require(len(rows) == len(set(rows)) and "mem0-2504.19413" in rows, "PROJECT_STATUS rows duplicate or missing Mem0: " + str(rows))
    mem0_prefix = "| " + chr(96) + "mem0-2504.19413" + chr(96)
    mem0_row = next(line for line in status.splitlines() if line.startswith(mem0_prefix))
    require("cross_checked" in mem0_row and "待开始" not in mem0_row, "Mem0 status row stale")

    print("PASS: source PDF identity; 4 figure hashes; 125 bilingual blocks; 23/23 pages; 2 tables; local links; catalog/status integrity.")

if __name__ == "__main__":
    main()
