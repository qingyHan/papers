"""Analysis pages: desktop-to-narrow navigation, reading width, figures and cover."""
import functools
import http.server
import os
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ("a-mem-2502.12110", "lightmem-2510.18866", "mem0-2504.19413", "memgpt-2310.08560", "memoryos-2506.06326", "simplemem-2601.02553", "storage-to-experience-acl.2069", "jitmem-2609.27334", "xmemory-2602.02007", "forget-to-improve-2606.25115", "zero-mem-2607.29377", "memcon-2607.13591")

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as playwright:
        executable = os.environ.get("PAPER_CHROMIUM_PATH")
        browser = playwright.chromium.launch(headless=True, **({"executable_path": executable} if executable else {}))
        for slug in PAPERS:
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(f"http://127.0.0.1:{server.server_port}/papers/{slug}/analysis/", wait_until="domcontentloaded")
            page.locator(".sidebar-toggle").click()
            assert page.locator(".wrap").evaluate("e => e.classList.contains('toc-collapsed')")
            assert page.locator("#toc-fab").is_hidden()
            cover = page.locator(".cover")
            assert cover.evaluate("e => getComputedStyle(e).backgroundImage") == "none", slug
            assert cover.evaluate("e => getComputedStyle(e).backgroundColor") == "rgb(248, 250, 252)", slug
            page.set_viewport_size({"width": 1200, "height": 900})
            for zoom in (1.25, 1.5, 2):
                page.evaluate("z => document.documentElement.style.zoom = z", zoom)
                rect = page.locator("main").evaluate("e => e.getBoundingClientRect().toJSON()")
                assert rect["width"] > 600 and rect["right"] <= 1201, (slug, zoom, rect)
            page.evaluate("document.documentElement.style.zoom = 1")
            for width in (900, 650, 375, 320):
                page.set_viewport_size({"width": width, "height": 900})
                assert page.locator(".sidebar").is_hidden() and page.locator("#toc-fab").is_visible(), (slug, width)
                assert page.locator("main").evaluate("e => e.getBoundingClientRect().width") >= width - 40, (slug, width)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (slug, width)
            if slug == "a-mem-2502.12110":
                page.wait_for_selector(".formula .formula-copy", timeout=20000)
                assert page.locator(".formula.formula-copy-host").evaluate_all("""boxes => boxes.every(box => {
                    const a = box.querySelector('.formula-copy')?.getBoundingClientRect();
                    const b = box.querySelector('mjx-container[display=true]')?.getBoundingClientRect();
                    return !a || !b || a.bottom <= b.top || a.left >= b.right;
                })""")
            page.locator("#toc-fab").click()
            page.keyboard.press("Escape")
            assert page.locator("#floating-toc-panel").is_hidden()
            assert page.evaluate("document.activeElement.id") == "toc-fab"
            assert page.locator(".formula, .mathbox, .math").evaluate_all(r"""blocks => blocks.every(block => {
                const clone = block.cloneNode(true);
                clone.querySelectorAll('.formula-copy').forEach(el => el.remove());
                return !/[\u4e00-\u9fff]/.test(clone.innerText);
            })"""), f"{slug}: Chinese text inside formula block"
            for image in page.locator("main figure img").all():
                image.scroll_into_view_if_needed()
                page.wait_for_function("img => img.complete", arg=image.element_handle(), timeout=15000)
                assert image.evaluate("img => img.naturalWidth > 0"), (slug, image.get_attribute("src"))
                assert image.evaluate("""img => {
                    const image = img.getBoundingClientRect(), figure = img.closest('figure').getBoundingClientRect();
                    return Math.abs((image.left + image.right - figure.left - figure.right) / 2) <= 2;
                }"""), (slug, image.get_attribute("src"))
            assert not errors, (slug, errors)
            page.close()
            print(f"PASS: {slug}: desktop collapse, four narrow widths, CSS zoom, cover, images and keyboard", flush=True)
        browser.close()
finally:
    server.shutdown()

