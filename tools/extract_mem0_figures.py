#!/usr/bin/env python3
"""Extract original Mem0 figures from the pinned arXiv v1 PDF."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers" / "mem0-2504.19413"
PDF_PATH = PAPER / "source" / "original.pdf"
OUT_DIR = PAPER / "assets" / "figures"
RENDER_SCALE = 2.5

# PDF page numbers are 1-based. The rectangles isolate the original artwork;
# captions are transcribed alongside the image in the bilingual reader.
FIGURES = [
    {"number": 1, "pdf_page": 2, "file": "figure-01.png", "clip": [0.075, 0.105, 0.625, 0.315]},
    {"number": 2, "pdf_page": 4, "file": "figure-02.png", "clip": [0.075, 0.095, 0.930, 0.365]},
    {"number": 3, "pdf_page": 5, "file": "figure-03.png", "clip": [0.075, 0.090, 0.930, 0.310]},
    {"number": 4, "pdf_page": 12, "file": "figure-04.png", "clip": [0.020, 0.090, 0.980, 0.810]},
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    if not PDF_PATH.is_file():
        raise SystemExit(f"Source PDF not found: {PDF_PATH}")

    metadata = json.loads((PAPER / "metadata.json").read_text(encoding="utf-8"))
    source_bytes = PDF_PATH.read_bytes()
    pdf_bytes = len(source_bytes)
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    git_blob_header = b"blob " + str(pdf_bytes).encode("ascii") + bytes([0])
    source_git_blob_sha = hashlib.sha1(git_blob_header + source_bytes).hexdigest()
    if source_hash != metadata.get("source_pdf_sha256"):
        raise SystemExit("Source PDF SHA-256 differs from the pinned metadata")
    if source_git_blob_sha != metadata.get("source_pdf_git_blob_sha"):
        raise SystemExit("Source PDF Git blob SHA differs from the pinned metadata")

    root_pdf = ROOT / "papers_pdf_original" / "Mem0.pdf"
    if root_pdf.is_file() and root_pdf.read_bytes() != source_bytes:
        raise SystemExit("papers_pdf_original/Mem0.pdf differs from the archived source PDF")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    document = fitz.open(stream=source_bytes, filetype="pdf")
    if document.page_count != 23:
        raise SystemExit(f"Expected 23 source pages, found {document.page_count}")

    manifest_figures = []
    for spec in FIGURES:
        page_index = spec["pdf_page"] - 1
        page = document[page_index]
        page_rect = page.rect
        x0, y0, x1, y1 = spec["clip"]
        clip = fitz.Rect(
            page_rect.x0 + x0 * page_rect.width,
            page_rect.y0 + y0 * page_rect.height,
            page_rect.x0 + x1 * page_rect.width,
            page_rect.y0 + y1 * page_rect.height,
        )
        if not page_rect.contains(clip) or clip.is_empty:
            raise SystemExit(f"Invalid crop rectangle for Figure {spec['number']}: {clip}")

        pixmap = page.get_pixmap(
            matrix=fitz.Matrix(RENDER_SCALE, RENDER_SCALE),
            clip=clip,
            alpha=False,
            annots=True,
        )
        if pixmap.width < 500 or pixmap.height < 160:
            raise SystemExit(
                f"Unexpectedly small crop for Figure {spec['number']}: "
                f"{pixmap.width}x{pixmap.height}"
            )

        output = OUT_DIR / spec["file"]
        pixmap.save(output)
        manifest_figures.append(
            {
                "number": spec["number"],
                "pdf_page": spec["pdf_page"],
                "page_index_zero_based": page_index,
                "file": spec["file"],
                "clip_normalized": spec["clip"],
                "clip_points": [round(v, 2) for v in clip],
                "width_px": pixmap.width,
                "height_px": pixmap.height,
                "sha256": sha256(output),
                "bytes": output.stat().st_size,
            }
        )

    document.close()
    manifest = {
        "paper_id": "mem0-2504.19413",
        "source_version": "arXiv:2504.19413v1",
        "source_pdf": "source/original.pdf",
        "source_pdf_sha256": source_hash,
        "source_pdf_bytes": pdf_bytes,
        "source_pdf_pages": 23,
        "render_scale": RENDER_SCALE,
        "pymupdf_version": fitz.VersionBind,
        "figures": manifest_figures,
    }
    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    rows = [
        "# Mem0 Figure 来源与裁剪清单",
        "",
        "所有图片均直接从锁定的 arXiv:2504.19413v1 原始 PDF 渲染裁剪；没有重绘、生成或替换原图。",
        "",
        f"- 源文件：../../source/original.pdf",
        f"- PDF SHA-256：{source_hash}",
        f"- PDF 大小：{pdf_bytes:,} bytes；页数：23",
        f"- PyMuPDF：{fitz.VersionBind}；渲染倍率：{RENDER_SCALE}×",
        "",
        "| Figure | PDF 页码 | 文件 | 像素尺寸 | 归一化裁剪框 [x0,y0,x1,y1] | SHA-256 |",
        "|---:|---:|---|---:|---|---|",
    ]
    for item in manifest_figures:
        rows.append(
            f"| {item['number']} | {item['pdf_page']} | "
            f"{item['file']} | {item['width_px']}×{item['height_px']} | "
            f"{json.dumps(item['clip_normalized'])} | "
            f"{item['sha256']} |"
        )
    rows += [
        "",
        "裁剪框使用相对于 PDF 页面宽高的比例，定义见 tools/extract_mem0_figures.py。"
        "图注在双语翻译页中独立呈现，图片只保留原始图形区域。",
        "原文页码链接仍保留在翻译页的每个 Figure 下方，便于回到完整 PDF 核对。",
        "",
    ]
    (OUT_DIR / "README.md").write_text("\n".join(rows), encoding="utf-8")


if __name__ == "__main__":
    main()
