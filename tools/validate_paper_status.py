"""Validate paper identities, status counts and catalog links without fixing the library size."""
import json
import html
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
KEYS = ("source", "analysis", "translation", "human_review", "browser")
# 总索引只展示三项，具体状态放在 title；完整五项保留在论文页与 README。
CATALOG = (("analysis", "analysis", "深度解读"), ("translation", "translation", "双语翻译"), ("review", "human_review", "审查检验"))
PILLS = {"pill-completed", "pill-in-progress", "pill-not-started"}
DEFAULT_TOPIC = "agent-memory-systems"


def blocks_in(data):
    if isinstance(data, list):
        return data
    return data.get("blocks", []) + [b for s in data.get("sections", []) for b in s.get("blocks", [])]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                url = urlsplit(value)
                if not url.scheme and not url.netloc and url.path and not url.path.startswith("/"):
                    self.paths.append(unquote(url.path))


def main():
    errors = []
    index = (ROOT / "index.html").read_text(encoding="utf-8-sig")
    entries = re.findall(r'<article class="card paper-card" data-paper-id="([^"]+)"([^>]*)>([\s\S]*?)</article>', index)
    cards = {pid: (attrs, body) for pid, attrs, body in entries}
    if len(cards) != len(entries):
        errors.append("duplicate paper_id in catalog")
    if not cards:
        errors.append("catalog has no paper entries")
    topic_filters = set(re.findall(r'data-topic-filter="([^"]+)"', index)) - {"all"}
    metadata_ids = {p.parent.name for p in (ROOT / "papers").glob("*/metadata.json")}
    if set(cards) != metadata_ids:
        errors.append(f"catalog/archive mismatch: missing={sorted(metadata_ids - set(cards))}, extra={sorted(set(cards) - metadata_ids)}")
    for paper_id, (attrs, card) in cards.items():
        folder = ROOT / "papers" / paper_id
        try:
            meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8-sig"))
            if meta.get("paper_id") != paper_id:
                errors.append(f"{paper_id}: metadata paper_id mismatch")
            topic = meta.get("topic_id", DEFAULT_TOPIC)
            card_topic = re.search(r'\bdata-topic="([^"]+)"', attrs)
            if not card_topic or card_topic.group(1) != topic:
                errors.append(f"{paper_id}: catalog topic differs from metadata/default")
            if topic not in topic_filters:
                errors.append(f"{paper_id}: no topic filter for {topic}")
            workflow = meta["workflow_status"]
            if list(workflow["display"]) != list(KEYS):
                errors.append(f"{paper_id}: five display fields missing or out of order")
            for key, display_key, label in CATALOG:
                match = re.search(
                    r'class="([^"]*)"\s+data-status="' + key + r'"\s+title="([^"]*)"', card)
                if not match:
                    errors.append(f"{paper_id}: catalog {key} pill missing")
                    continue
                classes, title = match.group(1).split(), html.unescape(match.group(2))
                if not PILLS & set(classes):
                    errors.append(f"{paper_id}: catalog {key} has no colour class")
                if title != f"{label}：{workflow['display'][display_key]}":
                    errors.append(f"{paper_id}: catalog {key} title differs from metadata")
            for path in ("source/original.pdf", "README.md"):
                if not (folder / path).is_file(): errors.append(f"{paper_id}: missing {path}")
            if workflow["translation"]["completion"] in {"in_progress", "complete"}:
                files = sorted((folder / "translation/blocks").glob("*.json"))
                blocks = [b for f in files for b in blocks_in(json.loads(f.read_text(encoding="utf-8-sig")))]
                ids = [b.get("id") for b in blocks]
                if not ids or len(ids) != len(set(ids)) or None in ids:
                    errors.append(f"{paper_id}: missing or duplicate block IDs")
                if len(blocks) != workflow["translation"]["total_blocks"]:
                    errors.append(f"{paper_id}: actual {len(blocks)} blocks differs from metadata")
                if not (folder / "translation/index.html").is_file(): errors.append(f"{paper_id}: missing translation page")
            if workflow["analysis"]["completion"] in {"in_progress", "complete"} and not (folder / "analysis/index.html").is_file():
                errors.append(f"{paper_id}: missing analysis page")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"{paper_id}: {exc}")
    parser = Links(); parser.feed(index)
    for path in parser.paths:
        if not (ROOT / path).is_file(): errors.append(f"catalog missing file: {path}")
    if errors:
        print("\n".join("FAIL: " + e for e in errors))
        raise SystemExit(1)
    print(f"PASS: {len(cards)} catalog entries, metadata, block counts and catalog file links")

if __name__ == "__main__": main()
