"""Catalog topics: scope, search, real deliverables, deep links and narrow layout."""
import functools
import http.server
import json
import os
from pathlib import Path
import threading

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
NEW_TOPIC = "memory-complementarity-cost"
archives = {
    path.parent.name: json.loads(path.read_text(encoding="utf-8-sig"))
    for path in (ROOT / "papers").glob("*/metadata.json")
}
new_papers = {slug for slug, meta in archives.items() if meta.get("topic_id") == NEW_TOPIC}
existing_papers = {
    slug for slug, meta in archives.items()
    if meta.get("topic_id", "agent-memory-systems") == "agent-memory-systems"
}
assert {
    "value-of-memory-2610.31303",
    "retrieval-as-traversal-2610.40545",
    "xmemory-2602.02007",
    "forget-to-improve-2606.25115",
    "zero-mem-2607.29377",
    "memcon-2607.13591",
} <= new_papers


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(
    ("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT))
)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as playwright:
        executable = os.environ.get("PAPER_CHROMIUM_PATH")
        browser = playwright.chromium.launch(
            headless=True, **({"executable_path": executable} if executable else {})
        )
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(base, wait_until="networkidle")

        def visible_ids():
            return set(page.locator(".paper-card:visible").evaluate_all(
                "cards => cards.map(card => card.dataset.paperId)"
            ))

        assert visible_ids() == new_papers
        assert page.locator('[data-count="papers"]').inner_text() == f"{len(new_papers)} 篇论文档案"
        states = {slug: archives[slug]["workflow_status"] for slug in new_papers}
        for key, label in [("translation", "双语翻译"), ("analysis", "深度解读报告")]:
            completed = sum(state[key]["completion"] == "complete" for state in states.values())
            in_progress = sum(state[key]["completion"] == "in_progress" for state in states.values())
            caption = f"{completed} 份{label}" + (f" · {in_progress} 份进行中" if in_progress else "")
            assert page.locator(f'[data-count="{key}"]').inner_text() == caption
        for card in page.locator(".paper-card:visible").all():
            slug = card.get_attribute("data-paper-id")
            expected_venues = {
                "retrieval-as-traversal-2610.40545": "NeurIPS 2026 Workshop",
                "xmemory-2602.02007": "NeurIPS 2026",
            }
            assert card.locator(".venue-tag").inner_text() == expected_venues.get(slug, "arXiv 2026")
            for key, label in [("translation", "双语翻译"), ("analysis", "深度解读")]:
                status = states[slug][key]["completion"]
                link = card.locator(f'a[href="papers/{slug}/{key}/index.html"]')
                assert link.count() == int(status in {"in_progress", "complete"})
                if link.count():
                    assert (link.get_attribute("data-draft") is not None) == (status == "in_progress")
                pill = card.locator(f'[data-status="{key}"]')
                assert pill.get_attribute("title") == f"{label}：{states[slug]['display'][key]}"
            for link in card.locator("a").all():
                assert page.request.get(base + "/" + link.get_attribute("href")).ok

        search = page.get_by_role("searchbox", name="搜索论文")
        search.fill("Zettelkasten")
        assert not visible_ids(), "search leaked an existing paper into the new topic"
        assert page.locator("#empty-state").is_visible()
        page.locator('[data-topic-filter="agent-memory-systems"]').click()
        assert visible_ids() == {"a-mem-2502.12110"}, "topic switch discarded the query"
        search.fill("")
        assert visible_ids() == existing_papers
        assert page.locator('[data-count="translation"]').inner_text() == "9 份双语翻译"

        page.locator('[data-topic-filter="all"]').click()
        assert visible_ids() == archives.keys()
        page.go_back()
        assert visible_ids() == existing_papers, "browser back did not restore the topic"
        page.goto(base + "/?topic=all", wait_until="networkidle")
        assert visible_ids() == archives.keys()
        search.fill("Retrieval as Traversal")
        assert visible_ids() == {"retrieval-as-traversal-2610.40545"}
        page.locator("#btn-list").click()
        assert page.locator("#paper-grid").evaluate("e => e.classList.contains('list-view')")
        page.reload(wait_until="networkidle")
        assert page.locator("#paper-grid").evaluate("e => e.classList.contains('list-view')")
        page.goto(base + "/?topic=unknown", wait_until="networkidle")
        assert visible_ids() == new_papers
        page.locator("#btn-grid").click()

        output = ROOT / ".tmp/catalog-topics"
        output.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(output / "desktop.png"), full_page=True)
        for width in (900, 375, 320):
            page.set_viewport_size({"width": width, "height": 812})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
            assert visible_ids() == new_papers
            page.locator('[data-topic-filter="agent-memory-systems"]').click()
            assert visible_ids() == existing_papers
            page.locator(f'[data-topic-filter="{NEW_TOPIC}"]').click()
        page.set_viewport_size({"width": 375, "height": 812})
        page.screenshot(path=str(output / "mobile.png"), full_page=True)
        assert not errors, errors
        browser.close()
    print(
        f"PASS: {len(new_papers)} new / {len(existing_papers)} existing / {len(archives)} total; "
        "topic-scoped search and counts, delivery links, history, view persistence, 1440/900/375/320px"
    )
finally:
    server.shutdown()
