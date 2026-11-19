#!/usr/bin/env python3
"""Extract exact A-Mem figure regions from the locked arXiv v11 PDF.

The output is a lossless PNG rasterization of the original PDF figure region
(artwork only; captions are rendered separately in the bilingual HTML), not a redraw or reconstructed chart.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import fitz  # PyMuPDF


FIGURES = [
    {
        "number": 1, "pdf_page_index": 1, "printed_page": 2,
        "caption": "Figure 1:", "filename": "figure-01-complete-p2.png",
        "description": "Traditional and agentic memory systems with subfigure labels",
    },
    {
        "number": 3,
        "pdf_page_index": 7,
        "printed_page": 8,
        "caption": "Figure 3:",
        "filename": "figure-03-retrieval-k-sweep-p8.png",
        "description": "Retrieval parameter k across five task categories",
    },
    {
        "number": 4,
        "pdf_page_index": 8,
        "printed_page": 9,
        "caption": "Figure 4:",
        "filename": "figure-04-tsne-dialogues-1-2-p9.png",
        "description": "t-SNE memory embeddings for Dialogues 1 and 2",
    },
    {
        "number": 5,
        "pdf_page_index": 17,
        "printed_page": 18,
        "caption": "Figure 5:",
        "filename": "figure-05-tsne-dialogues-3-10-p18.png",
        "description": "t-SNE memory embeddings for Dialogues 3 through 10",
    },
]


def caption_rect(page: fitz.Page, label: str) -> fitz.Rect:
    matches = page.search_for(label)
    if matches:
        rect = matches[0]
        # Use the label's own line: the surrounding PDF text block may also
        # contain the final subfigure label immediately above the caption.
        return rect

    words = page.get_text("words")
    for i, word in enumerate(words):
        if word[4] == "Figure" and i + 1 < len(words):
            if words[i + 1][4].startswith(label.split()[-1]):
                return fitz.Rect(
                    min(word[0], words[i + 1][0]),
                    min(word[1], words[i + 1][1]),
                    max(word[2], words[i + 1][2]),
                    max(word[3], words[i + 1][3]),
                )
    raise RuntimeError(f"Could not locate caption {label!r}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--dpi", default=300, type=int)
    args = parser.parse_args()

    if not args.pdf.is_file():
        raise FileNotFoundError(args.pdf)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    pdf_bytes = args.pdf.read_bytes()
    pdf_sha256 = hashlib.sha256(pdf_bytes).hexdigest()
    document = fitz.open(stream=pdf_bytes, filetype="pdf")
    if len(document) != 28:
        raise RuntimeError(f"Expected locked 28-page PDF, found {len(document)} pages")

    manifest = {
        "source": "arXiv:2502.12110v11",
        "source_date": "2025-10-08",
        "source_pdf": str(args.pdf),
        "source_pdf_sha256": pdf_sha256,
        "extraction": "PyMuPDF page-region rasterization at the requested DPI; figure artwork is taken directly from the locked PDF without redraw; captions are rendered separately as bilingual text",
        "includes_original_caption": False,
        "figures": [],
    }

    scale = args.dpi / 72.0
    for spec in FIGURES:
        page = document[spec["pdf_page_index"]]
        caption = caption_rect(page, spec["caption"])

        # Crop the figure artwork only. The caption is preserved as text in
        # the bilingual translation page, so it must not be duplicated in PNG.
        clip = (fitz.Rect(95, 42, 515, caption.y0 - 0.2) if spec["number"] == 1 else
                fitz.Rect(page.rect.x0 + 42, page.rect.y0 + 32,
                          page.rect.x1 - 42, caption.y0 - 0.2))
        pixmap = page.get_pixmap(
            matrix=fitz.Matrix(scale, scale),
            clip=clip,
            colorspace=fitz.csRGB,
            alpha=False,
            annots=False,
        )
        output_path = args.output_dir / spec["filename"]
        pixmap.save(output_path)
        image_bytes = output_path.read_bytes()

        manifest["figures"].append(
            {
                **spec,
                "file": output_path.name,
                "page_rect_points": [page.rect.x0, page.rect.y0, page.rect.x1, page.rect.y1],
                "caption_rect_points": list(caption),
                "clip_rect_points": list(clip),
                "dpi": args.dpi,
                "pixel_size": [pixmap.width, pixmap.height],
                "format": "PNG",
                "sha256": hashlib.sha256(image_bytes).hexdigest(),
                "provenance": "Direct crop/rasterization from the locked source PDF; figure artwork only, with original caption retained separately in bilingual HTML.",
            }
        )

    (args.output_dir / "extraction-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

