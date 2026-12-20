"""Check actual non-whitespace text rectangles against each bilingual column."""
import functools
import http.server
import os
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ("a-mem-2502.12110", "lightmem-2510.18866", "mem0-2504.19413", "memgpt-2310.08560", "memoryos-2506.06326", "simplemem-2601.02553", "storage-to-experience-acl.2069", "jitmem-2609.27334", "xmemory-2602.02007", "forget-to-improve-2606.25115", "zero-mem-2607.29377", "memcon-2607.13591")
CASES = ((1440, 1), (1200, 1.25), (1100, 1.5), (900, 2), (375, 1))

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

CHECK = r"""() => {
  const problems = [], range = document.createRange();
  for (const cell of document.querySelectorAll('.pair > .cell')) {
    const bounds = cell.getBoundingClientRect();
    if (!bounds.width || !bounds.height) continue;
    for (const math of cell.querySelectorAll('mjx-container:not([display="true"])')) {
      const rect = math.getBoundingClientRect();
      if (rect.width && (rect.right > bounds.right + 1 || rect.left < bounds.left - 1)) {
        problems.push({ id: cell.parentElement.id, word: '[inline math]', left: rect.left - bounds.left, right: rect.right - bounds.right });
        if (problems.length >= 5) return problems;
      }
    }
    const walker = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (node.parentElement.closest('mjx-container, mjx-assistive-mml, [hidden], script, style')) continue;
      const words = /\S+/g;
      let word;
      while ((word = words.exec(node.data))) {
        range.setStart(node, word.index);
        range.setEnd(node, word.index + word[0].length);
        for (const rect of range.getClientRects()) {
          if (rect.width && (rect.right > bounds.right + 1 || rect.left < bounds.left - 1)) {
            problems.push({ id: cell.parentElement.id, word: word[0].slice(0, 60), left: rect.left - bounds.left, right: rect.right - bounds.right });
            if (problems.length >= 5) return problems;
          }
        }
      }
    }
  }
  return problems;
}"""

server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as playwright:
        executable = os.environ.get("PAPER_CHROMIUM_PATH")
        browser = playwright.chromium.launch(headless=True, **({"executable_path": executable} if executable else {}))
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        for paper in PAPERS:
            page.goto(f"http://127.0.0.1:{server.server_port}/papers/{paper}/translation/", wait_until="domcontentloaded")
            page.wait_for_selector(".pair .cell")
            inline_examples = {
                "a-mem-2502.12110": "#sec-3-1-p-001 mjx-container",
                "lightmem-2510.18866": "#sec2-1-p1 mjx-container",
                "mem0-2504.19413": "#mem0-002 mjx-container",
                "memoryos-2506.06326": "#method-011 mjx-container",
                "simplemem-2601.02553": "#sec21-p-005 mjx-container",
            }
            if paper in inline_examples:
                page.wait_for_selector(inline_examples[paper], timeout=20000)
            if paper == "a-mem-2502.12110":
                for block_id in ("front-code-001", "app-b-prompt-003", "app-b-example-001"):
                    assert page.locator("#" + block_id + " pre").count() == 2
            for width, zoom in CASES:
                page.set_viewport_size({"width": width, "height": 900})
                page.evaluate("z => document.documentElement.style.zoom = z", zoom)
                problems = page.evaluate(CHECK)
                if problems:
                    raise AssertionError(f"{paper}, viewport={width}, CSS zoom={zoom}: {problems}")
            print(f"PASS: {paper}: {len(CASES)} viewport and CSS zoom combinations", flush=True)
        browser.close()
finally:
    server.shutdown()
