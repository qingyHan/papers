"""Run paper reader smoke checks on the memory complementarity archives."""
import functools
import http.server
import json
import os
from pathlib import Path
import threading

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAPERS = {
    "value-of-memory-2610.31303": {"pages": 35, "figures": 4, "tables": 16, "references": 35, "tag_count": 14},
    "retrieval-as-traversal-2610.40545": {"pages": 7, "figures": 0, "tables": 1, "references": 12, "tag_count": 16},
    "xmemory-2602.02007": {"pages": 26, "figures": 7, "tables": 10, "references": 26, "tag_count": 9},
    "forget-to-improve-2606.25115": {"pages": 11, "figures": 9, "tables": 8, "references": 67, "tag_count": 8},
    "zero-mem-2607.29377": {"pages": 9, "figures": 4, "tables": 3, "references": 30, "tag_count": 16},
    "memcon-2607.13591": {"pages": 32, "figures": 7, "tables": 25, "references": 39, "tag_count": 11},
}
LOCAL_MATH = {
    "xmemory-2602.02007", "forget-to-improve-2606.25115",
    "zero-mem-2607.29377", "memcon-2607.13591",
}

MATH_BOUNDS = """() => Array.from(document.querySelectorAll('main mjx-container')).flatMap(math => {
    const bounds = math.getBoundingClientRect();
    const button = math.closest('.formula-copy-host')?.querySelector('.formula-copy');
    const copy = button?.getBoundingClientRect();
    const glyphs = Array.from(math.querySelectorAll('mjx-c, mjx-utext'), glyph => glyph.getBoundingClientRect());
    const overflow = glyphs.some(glyph => glyph.left < bounds.left - 3 || glyph.right > bounds.right + 3);
    const excerpts = glyphs.filter(glyph => glyph.width && glyph.height);
    const overlaps = copy && excerpts.some(glyph =>
        glyph.left < copy.right && glyph.right > copy.left && glyph.top < copy.bottom && glyph.bottom > copy.top);
    const scrolls = getComputedStyle(math).overflowX === 'auto' && math.scrollWidth > math.clientWidth;
    const reachable = excerpts.every(glyph => glyph.left >= bounds.left - 3 && glyph.right <= bounds.left + math.scrollWidth + 3);
    const host = math.closest('.math-display, .formula, .cell')?.getBoundingClientRect();
    if (overlaps || (host && bounds.right > host.right + 3) || (overflow && !(scrolls && reachable))) {
        return [[math.closest('[data-block-id], section[id]')?.id, Math.round(bounds.width), math.scrollWidth, overlaps, overflow, reachable]];
    }
    return [];
})"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def translation_blocks(archive):
    return [
        block
        for file in sorted((archive / "translation/blocks").glob("*.json"))
        for section in json.loads(file.read_text(encoding="utf-8"))["sections"]
        for block in section["blocks"]
    ]


def check_paper(browser, base, slug, evidence):
    archive = ROOT / "papers" / slug
    meta = json.loads((archive / "metadata.json").read_text(encoding="utf-8"))
    workflow = meta["workflow_status"]
    blocks = translation_blocks(archive)
    context = browser.new_context(viewport={"width": 1440, "height": 1000})
    context.grant_permissions(["clipboard-read", "clipboard-write"], origin=base)
    if slug in LOCAL_MATH:
        context.route("https://**/*", lambda route: route.abort())
    try:
        for mode in ("translation", "analysis"):
            page = context.new_page()
            failures = []
            page.on("pageerror", lambda error: failures.append(str(error)))
            url = f"{base}/papers/{slug}/{mode}/"
            response = page.goto(url, wait_until="domcontentloaded")
            assert response and response.ok, url
            if slug in LOCAL_MATH:
                expect(page.locator("html")).to_have_attribute("data-math-state", "ready", timeout=25000)
                expect(page.locator("main .reader-math-unavailable")).to_have_count(0)
            state_panel = page.locator(".paper-delivery-status")
            assert state_panel.get_attribute("data-block-count") == str(len(blocks))
            for value in workflow["display"].values():
                assert value in state_panel.text_content(), (slug, mode, value)
            expect(page.locator("#toc a").first).to_be_visible()
            hrefs = page.locator("#toc a").evaluate_all("items => items.map(a => a.hash)")
            assert hrefs and page.evaluate(
                "ids => ids.every(id => document.getElementById(decodeURIComponent(id.slice(1))))", hrefs
            )

            if mode == "translation":
                expect(page.locator("#content [data-block-id]")).to_have_count(len(blocks))
                actual_ids = page.locator("#content [data-block-id]").evaluate_all(
                    "nodes => nodes.map(node => node.dataset.blockId)"
                )
                assert actual_ids == [block["id"] for block in blocks]
                formula_count = sum(block["kind"] == "equation" for block in blocks)
                expect(page.locator(".equation-block mjx-container")).to_have_count(formula_count, timeout=25000)
                expect(page.locator(".equation-block .formula-copy")).to_have_count(formula_count)
                expect(page.locator(".table-block")).to_have_count(evidence["tables"])
                expect(page.locator(".reference")).to_have_count(evidence["references"])
                citation = page.locator(".citation a").first
                expect(citation).to_be_attached()
                reference = citation.get_attribute("href")
                expect(page.locator(reference)).to_have_class("pair reference")
                citation.click()
                assert page.evaluate("location.hash") == reference
                expect(page.locator("main figure img")).to_have_count(evidence["figures"])
                assert meta["source_pdf"]["pages"] == evidence["pages"]
                assert page.locator(".equation-block .math-display").evaluate_all(
                    r"items => items.filter(x => /\\tag\{\d+\}/.test(x.dataset.latex)).length"
                ) == evidence["tag_count"]
                math = page.locator(".equation-block .math-display").first
                math.locator("button.formula-copy").click()
                assert page.evaluate("navigator.clipboard.readText()") == math.get_attribute("data-latex")
                if slug == "value-of-memory-2610.31303":
                    expect(page.locator("#table-11 table")).to_have_count(2)
                    expect(page.locator("#table-12 tbody")).to_have_count(2)
                elif slug == "retrieval-as-traversal-2610.40545":
                    expect(page.locator('#toc a[href="#sec-experiment"]')).to_have_text(
                        "3 一项高度简化的固定 Φ 原理验证"
                    )
                    expect(page.locator("#table-1 tbody tr")).to_have_count(5)
                    expect(page.locator("#appendix-a")).to_contain_text("Retrieval-as-Traversal-008D")
                    expect(page.locator("#appendix-b")).to_contain_text("Claude")
                elif slug == "xmemory-2602.02007":
                    expect(page.locator("#toc").get_by_role("link", name="C.2.3 费诺型下界与层次结构中的最优组大小")).to_have_count(1)
            else:
                expect(page.locator("main section > h2")).to_have_count(14)
                expect(page.locator("main .formula mjx-container").first).to_be_attached(timeout=25000)
                copy_button = page.locator("main .formula-copy").first
                expect(copy_button).to_be_visible()
                if slug in LOCAL_MATH:
                    tex = copy_button.evaluate(r"""button => {
                        const block = button.closest('.formula-copy-host');
                        return MathJax.startup.document.getMathItemsWithin(block)
                            .filter(item => item.display && item.math).map(item => item.math).join('\n\n');
                    }""")
                    assert tex.strip()
                    copy_button.click()
                    expect(copy_button).to_have_text("已复制")
                    assert page.evaluate("navigator.clipboard.readText()").replace("\r\n", "\n") == tex
            expect(page.locator("mjx-merror")).to_have_count(0)
            figures = page.locator("main figure img")
            figures.evaluate_all("images => images.forEach(image => { image.loading = 'eager'; })")
            for figure in figures.all():
                source = figure.get_attribute("src")
                expect(figure, f"Image failed to finish loading: {url} {source}").to_have_js_property("complete", True)
                assert figure.evaluate("image => image.naturalWidth > 0"), (url, source)
                figure.evaluate("image => image.decode()")

            if mode == "translation":
                expect(page.locator(".pair").first).to_be_visible()
                first_pair = page.locator(".pair").first
                assert first_pair.evaluate("node => node.children[0].offsetTop === node.children[1].offsetTop")
            expect(page.locator("#toc-fab")).to_be_hidden()
            page.locator(".sidebar-toggle").click()
            assert page.locator("#reader-layout").evaluate("el => el.classList.contains('toc-collapsed')")
            page.locator(".sidebar-toggle").click()
            for width in (1440, 900, 375, 320):
                page.set_viewport_size({"width": width, "height": 812})
                if slug in LOCAL_MATH:
                    page.evaluate("""async () => {
                        await document.fonts.ready;
                        await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
                        document.querySelectorAll('main mjx-container').forEach(math => { math.scrollLeft = 0; });
                    }""")
                    violations = page.evaluate(MATH_BOUNDS)
                    assert not violations, (url, width, violations)
                if width == 1440:
                    continue
                expect(page.locator(".sidebar")).to_be_hidden()
                expect(page.locator("#toc-fab")).to_be_visible()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (url, width)
                if mode == "translation":
                    assert first_pair.evaluate("node => node.children[0].offsetTop < node.children[1].offsetTop")
            page.locator("#toc-fab").click()
            expect(page.locator("#floating-toc-panel")).to_be_visible()
            page.keyboard.press("Escape")
            expect(page.locator("#floating-toc-panel")).to_be_hidden()
            assert not failures, (url, failures)
            page.close()
            print(f"PASS: {slug} {mode}, 1440/900/375/320px", flush=True)
    finally:
        context.close()


def check_math_unavailable(browser, base):
    context = browser.new_context()
    context.route("**/vendor/mathjax-3.2.2/tex-mml-chtml.js", lambda route: route.abort())
    try:
        for mode in ("translation", "analysis"):
            page = context.new_page()
            page.goto(f"{base}/papers/xmemory-2602.02007/{mode}/", wait_until="domcontentloaded")
            expect(page.locator("html")).to_have_attribute("data-math-state", "unavailable")
            expect(page.get_by_role("status").get_by_text("公式排版未完成", exact=False)).to_be_visible()
            expect(page.locator("main .reader-math-unavailable").nth(1)).to_be_visible()
            assert page.locator("main").evaluate(r"""main => {
                const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                while (walker.nextNode()) {
                    const node = walker.currentNode;
                    if (!node.parentElement.closest('pre, code') && /\\\(|\\\[/.test(node.data)) return false;
                }
                return true;
            }""")
            if mode == "translation":
                expect(page.locator("main .citation a").first).to_be_attached()
            page.close()
        print("PASS: local MathJax failure shows a notice and keeps the reader usable", flush=True)
    finally:
        context.close()


def main():
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT))
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as playwright:
            executable = os.environ.get("PAPER_CHROMIUM_PATH")
            browser = playwright.chromium.launch(**({"executable_path": executable} if executable else {}))
            try:
                for slug, evidence in PAPERS.items():
                    check_paper(browser, f"http://127.0.0.1:{server.server_port}", slug, evidence)
                check_math_unavailable(browser, f"http://127.0.0.1:{server.server_port}")
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    main()
