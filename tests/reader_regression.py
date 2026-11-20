"""Reader regression: run with Playwright and Chromium, from any working directory."""
import functools
import json
import shutil
import tempfile
import http.server
import os
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as playwright:
        executable = os.environ.get("PAPER_CHROMIUM_PATH")
        browser = playwright.chromium.launch(headless=True, **({"executable_path": executable} if executable else {}))
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(base + "/")
        assert page.locator(".paper-card").count() > 0
        for card in page.locator(".paper-card").all():
            assert card.locator("[data-status]").count() == 3
            assert card.locator("[data-status]").evaluate_all("""items => items.every(pill => {
                const levels = ["pill-completed", "pill-in-progress", "pill-not-started"];
                return levels.filter(name => pill.classList.contains(name)).length === 1;
            })"""), "status pill is missing its colour level"
        page.goto(base + "/papers/a-mem-2502.12110/translation/")
        page.wait_for_selector("#sec-3-eq-001 .formula-copy")
        assert page.locator("#toc ul.toc-sub").count() > 0, "translation TOC is not nested"
        assert page.locator("#toc a").evaluate_all("items => items.every(a => !a.textContent.includes(' / '))"), "translation TOC still shows bilingual labels"
        assert page.locator("#toc a").evaluate_all("items => items.every(a => !/[A-Za-z]{4,}/.test(a.textContent) || /[\\u4e00-\\u9fff]/.test(a.textContent))"), "translation TOC has English-only entries"
        assert page.locator(".sidebar").is_visible() and page.locator("#toc-fab").is_hidden()
        page.locator("#sidebar-toggle").click()
        assert page.locator("#toc-fab").is_hidden()
        for width in (900, 375):
            page.set_viewport_size({"width": width, "height": 900})
            assert page.locator(".sidebar").is_hidden() and page.locator("#toc-fab").is_visible()
            assert page.locator(".code-pair").first.evaluate("e => getComputedStyle(e).gridTemplateColumns.split(' ').length === 1")
            assert page.locator(".code-pair pre").first.evaluate("e => getComputedStyle(e).whiteSpace === 'break-spaces'")
            assert page.locator("#sec-3-eq-001 .formula-copy").evaluate("""e => {
                const button = e.getBoundingClientRect(), box = e.parentElement.getBoundingClientRect();
                return e.parentElement.classList.contains('math-display')
                    && getComputedStyle(e).position === 'absolute'
                    && button.top >= box.top && button.left >= box.left
                    && button.right <= box.right && button.bottom <= box.bottom;
            }""")
        page.locator("#toc-fab").click()
        page.keyboard.press("Escape")
        assert page.locator("#floating-toc-panel").is_hidden()
        assert page.evaluate("document.activeElement.id") == "toc-fab"
        page.evaluate("Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async s=>window.copied=s}})")
        expected = page.locator("#sec-3-eq-001 .math-display").get_attribute("data-latex")
        page.locator("#sec-3-eq-001 .formula-copy").click()
        assert page.evaluate("window.copied") == expected
        page.set_viewport_size({"width": 1440, "height": 900})
        assert page.locator("#toc-fab").is_hidden() and page.locator("#floating-toc-panel").is_hidden()
        page.goto(base + "/papers/a-mem-2502.12110/analysis/", wait_until="domcontentloaded")
        page.locator(".sidebar-toggle").click()
        assert page.locator(".wrap").evaluate("e => e.classList.contains('toc-collapsed')")
        assert page.locator("#toc-fab").is_hidden()
        assert page.locator(".sidebar p.small").count() == 0, "analysis sidebar still shows the auto-build note"
        assert page.locator("#toc ul.toc-sub").count() > 0, "analysis TOC is not nested"
        for slug in ("a-mem-2502.12110", "lightmem-2510.18866", "mem0-2504.19413", "memgpt-2310.08560", "memoryos-2506.06326", "simplemem-2601.02553", "storage-to-experience-acl.2069"):
            page.set_viewport_size({"width": 1200, "height": 900})
            errors = []
            handler = lambda error: errors.append(str(error))
            page.on("pageerror", handler)
            page.goto(base + "/papers/" + slug + "/translation/", wait_until="domcontentloaded")
            page.wait_for_selector(".citation a", timeout=15000)
            paragraph = page.locator(".pair:not(.reference):not(.code-pair) .cell p").first
            assert paragraph.evaluate("e => getComputedStyle(e).fontSize") == "14px", slug + ": inconsistent body font size"
            assert paragraph.evaluate("e => getComputedStyle(e).lineHeight") == "23.8px", slug + ": inconsistent body line height"
            assert page.locator("header .notice").count() == 0
            assert page.locator(".citation a").evaluate_all("items => items.every(a => document.getElementById(a.hash.slice(1)))")
            assert page.locator(".pair .cell pre").evaluate_all("items => items.every(e => e.scrollWidth <= e.clientWidth + 1)")
            assert page.locator(".formula-copy").evaluate_all("items => items.every(e => e.textContent === '复制')")
            if slug == "lightmem-2510.18866":
                page.wait_for_selector("#sec2-1-p1 mjx-container", timeout=15000)
            if slug == "mem0-2504.19413":
                assert page.locator(".citation a").evaluate_all("items => items.every(a => !(a.textContent.includes('Yu et al.') && a.textContent.includes('Zhang et al.')))")
            assert not errors, errors
            page.remove_listener("pageerror", handler)
        with tempfile.TemporaryDirectory() as temporary:
            template_root = Path(temporary)
            shutil.copytree(ROOT / "_shared", template_root / "_shared")
            target = template_root / "papers/example/translation"
            (target / "blocks").mkdir(parents=True)
            shutil.copy(ROOT / "templates/translation-template.html", target / "index.html")
            fixture = {"sections": [{"id": "section-one", "title_en": "Section", "blocks": [{"id": "eq1", "kind": "equation", "latex": "x_1=1"}]}]}
            (target / "blocks/01-frontmatter.json").write_text(json.dumps(fixture), encoding="utf-8")
            template_server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(template_root)))
            threading.Thread(target=template_server.serve_forever, daemon=True).start()
            try:
                page.goto(f"http://127.0.0.1:{template_server.server_port}/papers/example/translation/")
                page.wait_for_selector("#eq1 .formula-copy")
                assert page.locator(".sidebar-toggle").count() == 1
                page.locator(".sidebar-toggle").click()
                assert page.locator("#reader-layout").evaluate("e => e.classList.contains('toc-collapsed')")
                assert page.locator("#toc-fab").is_hidden()
                page.set_viewport_size({"width": 900, "height": 900})
                assert page.locator(".sidebar").is_hidden() and page.locator("#toc-fab").is_visible()
            finally:
                template_server.shutdown()
        browser.close()
    print("PASS: catalog statuses, navigation, responsive code, formula copy and new-paper template")
finally:
    server.shutdown()
