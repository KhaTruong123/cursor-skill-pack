#!/usr/bin/env python3
"""Small work ledger for Cursor: one markdown file per open item.

Commands:
  init                 create the ledger folders and priorities file
  today [--limit N]    the items to look at today, most urgent first
  list [--all]         every open item (with --all also done and dropped)
  find WORD...         items whose file contains all the words
  new SLUG TITLE       create an item from the template
"""
import argparse
import datetime as dt
import os
import re
import sys
from pathlib import Path

HOME = Path(os.environ.get("KEODRIVE_MINI_HOME", Path.home() / "keodrive-mini"))
LEDGER = HOME / "ledger"
PRIORITIES = HOME / "priorities.md"
TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "item-template.md"
OPEN = ("doing", "waiting", "todo")
CLOSED = ("done", "dropped")
SLEEP_AFTER_DAYS = 14


def today():
    return dt.date.today()


def parse_date(text):
    try:
        return dt.date.fromisoformat((text or "").strip()[:10])
    except ValueError:
        return None


def read_item(path):
    text = path.read_text(encoding="utf-8")
    meta = {"slug": path.stem, "path": path, "text": text}
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if match:
        for line in match.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep and not line.startswith((" ", "-")):
                meta[key.strip()] = value.strip()
    meta["status"] = meta.get("status", "todo").lower()
    meta["due_date"] = parse_date(meta.get("due"))
    meta["touched"] = parse_date(meta.get("last_touched"))
    return meta


def load_items():
    if not LEDGER.is_dir():
        sys.exit(f"No ledger at {LEDGER}. Run: keodrive-mini.py init")
    return [read_item(p) for p in sorted(LEDGER.glob("*.md"))]


def focus_slugs():
    if not PRIORITIES.exists():
        return set()
    text = PRIORITIES.read_text(encoding="utf-8")
    week = re.search(r"## Tuần này\n(.*?)(\n## |\Z)", text, re.S)
    return set(re.findall(r"`([a-z0-9-]+)`", week.group(1))) if week else set()


def score(item, focus, now):
    """Higher means look at it sooner; returns (score, reason)."""
    if item["status"] not in OPEN:
        return None
    due, touched = item["due_date"], item["touched"]
    if due and due < now:
        return 100, f"quá hạn {due.strftime('%d/%m')}"
    if due and (due - now).days <= 3:
        return 90, f"hạn {due.strftime('%d/%m')}"
    if item["slug"] in focus:
        return 80, "trọng tâm tuần này"
    age = (now - touched).days if touched else 999
    if age >= SLEEP_AFTER_DAYS:
        return 40, f"{age} ngày chưa đụng, giữ hay bỏ?"
    if item["status"] == "doing":
        return 70 - age, "đang làm"
    if item["status"] == "waiting":
        return 60 - age, f"đợi {item.get('waiting_on') or '?'}"
    return 50 - age, "chưa bắt đầu"


def print_item(n, item, reason=None):
    head = f"{n}. {item.get('title', item['slug'])} [{item['status']}]"
    if reason:
        head += f" ({reason})"
    print(head)
    print(f"   next: {item.get('next') or '-'}")
    print(f"   file: {item['path']}")


def cmd_init(_):
    LEDGER.mkdir(parents=True, exist_ok=True)
    if not PRIORITIES.exists():
        PRIORITIES.write_text(
            "---\nupdated: \n---\n\n## Tuần này\n\n## Luật đã nói\n", encoding="utf-8"
        )
    print(f"Ledger ready: {LEDGER}")


def cmd_today(args):
    now, focus = today(), focus_slugs()
    ranked = []
    for item in load_items():
        result = score(item, focus, now)
        if result:
            ranked.append((result[0], result[1], item))
    ranked.sort(key=lambda r: -r[0])
    for n, (_, reason, item) in enumerate(ranked[: args.limit], 1):
        print_item(n, item, reason)
    rest = len(ranked) - min(len(ranked), args.limit)
    sleeping = sum(1 for i in load_items() if i["status"] == "sleeping")
    print(f"\nCòn {rest} việc mở khác, {sleeping} việc đang ngủ.")


def cmd_list(args):
    items = [i for i in load_items() if args.all or i["status"] not in CLOSED]
    for n, item in enumerate(items, 1):
        print_item(n, item)
    if not items:
        print("Ledger trống.")


def cmd_find(args):
    words = [w.lower() for w in args.words]
    hits = [i for i in load_items() if all(w in i["text"].lower() for w in words)]
    hits.sort(key=lambda i: i["touched"] or dt.date.min, reverse=True)
    for n, item in enumerate(hits, 1):
        print_item(n, item, f"đụng lần cuối {item.get('last_touched') or '?'}")
    if not hits:
        print("Không thấy việc nào khớp.")
        sys.exit(1)


def cmd_new(args):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", args.slug):
        sys.exit("Slug must be kebab-case, for example refund-approval-flow")
    LEDGER.mkdir(parents=True, exist_ok=True)
    path = LEDGER / f"{args.slug}.md"
    if path.exists():
        sys.exit(f"Already exists: {path}")
    stamp = today().isoformat()
    body = TEMPLATE.read_text(encoding="utf-8")
    body = body.replace("{{title}}", " ".join(args.title)).replace("{{today}}", stamp)
    path.write_text(body, encoding="utf-8")
    print(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(func=cmd_init)
    p = sub.add_parser("today")
    p.add_argument("--limit", type=int, default=5)
    p.set_defaults(func=cmd_today)
    p = sub.add_parser("list")
    p.add_argument("--all", action="store_true")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("find")
    p.add_argument("words", nargs="+")
    p.set_defaults(func=cmd_find)
    p = sub.add_parser("new")
    p.add_argument("slug")
    p.add_argument("title", nargs="+")
    p.set_defaults(func=cmd_new)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
