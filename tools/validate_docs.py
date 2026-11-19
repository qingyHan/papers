"""Validate the documentation system: root whitelist, doc map coverage and local links."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ROOT_ALLOWED = {"README.md", "AGENTS.md", "PROJECT_STATUS.md"}
LEGACY = (
    "WORKFLOW_OVERVIEW.md", "TRANSLATION_GUIDE.md", "ANALYSIS_GUIDE.md",
    "TRANSLATION_HTML_SPEC.md", "ANALYSIS_REPORT_SPEC.md", "DELIVERABLE_SPEC.md",
    "STATUS_SCHEMA.md", "GIT_CONVENTION.md", "PAPER_INTAKE_TEMPLATE.md",
    "PAPER_WORKFLOW.md", "PROJECT_GOVERNANCE.md", "TRANSLATION_HTML_DESIGN.md",
    "ANALYSIS_TEMPLATE.md", "TRANSLATION_TEMPLATE.md",
)
REQUIRED_DIRS = ("papers", "_shared", "templates", "docs", "tools", "tests")
SKIP_DIRS = {".git", ".workbuddy", "papers_pdf_original", "__pycache__", "node_modules"}


def markdown_files():
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        yield path


def local_links(text):
    for match in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        target = match.group(1)
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
            continue
        yield unquote(url.path)


def main():
    errors = []

    present = {p.name for p in ROOT.glob("*.md")}
    for name in sorted(present - ROOT_ALLOWED):
        errors.append(f"root markdown not allowed: {name}")
    for name in sorted(ROOT_ALLOWED - present):
        errors.append(f"root markdown missing: {name}")

    for name in REQUIRED_DIRS:
        if not (ROOT / name).is_dir():
            errors.append(f"required directory missing: {name}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8-sig")
    for folder in ("docs", "templates"):
        for path in sorted((ROOT / folder).glob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            if rel not in readme:
                errors.append(f"{rel} is not listed in README doc map")
    tools_readme = ROOT / "tools/README.md"
    if not tools_readme.is_file():
        errors.append("tools/README.md is missing")
    elif "tools/README.md" not in readme:
        errors.append("tools/README.md is not listed in README doc map")

    for path in markdown_files():
        text = path.read_text(encoding="utf-8-sig")
        for link in local_links(text):
            if link.endswith("/") or link in ("", "."):
                continue
            if not (path.parent / link).resolve().exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link -> {link}")
        for legacy in LEGACY:
            if legacy in text:
                errors.append(f"{path.relative_to(ROOT)}: references removed document {legacy}")

    for path in ROOT.rglob("*.html"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8-sig", errors="ignore")
        for legacy in LEGACY:
            if legacy in text:
                errors.append(f"{path.relative_to(ROOT)}: references removed document {legacy}")

    for blocks in (ROOT / "papers").glob("*/translation/blocks"):
        for stray in blocks.glob("*.md"):
            errors.append(f"{stray.relative_to(ROOT)}: markdown is not allowed inside translation/blocks")

    for paper in sorted(p for p in (ROOT / "papers").iterdir() if p.is_dir()):
        for rel in ("README.md", "translation/README.md", "translation/QA_REPORT.md"):
            if not (paper / rel).is_file():
                errors.append(f"{paper.name}: missing {rel}")

    if errors:
        print("\n".join("FAIL: " + error for error in errors))
        raise SystemExit(1)
    print("PASS: root whitelist, doc map, directory layout and local links")


if __name__ == "__main__":
    main()
