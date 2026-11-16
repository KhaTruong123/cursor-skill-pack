#!/usr/bin/env python3
"""Render a markdown file into a styled, self-contained HTML page (published look).

Usage:
  build-published-review.py <source.md> [--title T] [--out path] [--round N --changes changes.json]

Normally called by build-review-page.py, which also adds the comment layer and the TOC.

Writes <source-basename>.html beside the source (not .review.html), so the comment
file <source-basename>.review-comments.round<N>.json is shared with the plain page.
Block ids and sections come from build-review-html.py (same Renderer), so
read-review-comments.py keeps working.

--changes is a json list of {"item", "before", "after"}. It renders a
"Chỗ đã sửa ở vòng N" table right after the first h1. The table lives only in the
page, never in the source markdown that goes out. Standard library only.
"""
import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "build_review_html", Path(__file__).with_name("build-review-html.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

_base_inline = base.inline


def inline_with_bold_over_code(text, keep_br=False):
    """Like base.inline, but **bold** may contain `code` spans (base would show the stars)."""
    parts = re.split(r"(\*\*[^*]*?`[^`]+`[^*]*?\*\*)", text)
    if len(parts) == 1:
        return _base_inline(text, keep_br)
    return "".join(
        "<strong>%s</strong>" % _base_inline(p[2:-2], keep_br) if i % 2 else _base_inline(p, keep_br)
        for i, p in enumerate(parts))


base.inline = inline_with_bold_over_code

CSS = """
:root { --paper: #f6f7f5; --surface: #ffffff; --ink: #1c2321; --muted: #5a6662; --rule: #d9dfdc;
  --accent: #1f6f5c; --accent-soft: #e2efea;
  --display: "Space Grotesk", "Segoe UI", system-ui, sans-serif;
  --sans: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, SFMono-Regular, Menlo, monospace; --fg: var(--ink); }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { --paper: #121715; --surface: #1a211e; --ink: #e4ebe8; --muted: #9aa8a3;
    --rule: #2e3833; --accent: #6cc4aa; --accent-soft: #1f3a31; color-scheme: dark; } }
:root[data-theme="dark"] { --paper: #121715; --surface: #1a211e; --ink: #e4ebe8; --muted: #9aa8a3;
  --rule: #2e3833; --accent: #6cc4aa; --accent-soft: #1f3a31; color-scheme: dark; }
* { box-sizing: border-box; }
html { background: var(--paper); color: var(--ink); -webkit-text-size-adjust: 100%; }
body { margin: 0; font: 16px/1.6 var(--sans); overflow-wrap: anywhere; }
article.paper { max-width: 760px; margin: 0 auto; padding: 40px 16px 96px; }
h1 { font: 600 clamp(28px, 5vw, 38px)/1.15 var(--display); margin: 0 0 14px; text-wrap: balance; }
h2 { font: 600 21px/1.3 var(--display); margin: 40px 0 12px; text-wrap: balance; }
h3 { font: 600 17px/1.35 var(--display); margin: 28px 0 8px; }
h1, h2, h3 { overflow-wrap: break-word; }
p, ul, ol { max-width: 65ch; }
p { margin: 0 0 12px; }
p.meta { font-size: 14px; color: var(--muted); margin-bottom: 8px; }
a { color: var(--accent); text-underline-offset: 2px; overflow-wrap: anywhere; word-break: break-word; }
strong { font-weight: 600; }
ul, ol { margin: 0 0 16px; padding-left: 22px; }
li { margin-bottom: 8px; padding-left: 2px; }
li.lvl1 { margin-left: 20px; } li.lvl2 { margin-left: 40px; }
li::marker { color: var(--accent); }
hr { border: 0; border-top: 1px solid var(--rule); margin: 36px 0; }
code { font: 0.88em var(--mono); background: var(--accent-soft); padding: 1px 5px; border-radius: 4px; overflow-wrap: anywhere; }
pre { background: var(--surface); border: 1px solid var(--rule); border-radius: 10px; padding: 14px 16px;
  overflow-x: auto; margin: 0 0 16px; font-size: 13px; line-height: 1.55; }
pre code { background: none; padding: 0; border-radius: 0; font-size: inherit; overflow-wrap: normal; }
blockquote { margin: 0 0 16px; padding: 14px 18px; background: var(--surface); border: 1px solid var(--rule);
  border-left: 3px solid var(--accent); border-radius: 10px; }
p.note { font-size: 14px; color: var(--muted); }
.table-wrap { overflow-x: auto; margin: 8px 0 20px; background: var(--surface); border: 1px solid var(--rule);
  border-radius: 10px; -webkit-overflow-scrolling: touch; }
table { border-collapse: collapse; width: 100%; min-width: 720px; font-size: 14px; line-height: 1.5; }
th, td { padding: 12px 14px; text-align: left; vertical-align: top; border-bottom: 1px solid var(--rule); }
th { font: 500 12px/1.4 var(--mono); letter-spacing: .05em; text-transform: uppercase; color: var(--muted); }
td { overflow-wrap: normal; word-break: normal; }
td:first-child { font-weight: 600; min-width: 150px; max-width: 220px; }
td .sub { display: block; font-weight: 400; font-size: 13px; color: var(--muted); margin-top: 2px; }
tbody tr:last-child td { border-bottom: 0; }
"""

FONTS = ""

META_RE = re.compile(r'(<h1\b[^>]*>.*?</h1>\n?)<p (?=[^>]*>\s*[A-Z][\w ]{0,20}: )', re.S)


def mark_meta(doc_html):
    """A 'Key: value. Key: value.' line right under the first h1 becomes a quiet meta line."""
    return META_RE.sub(r'\1<p class="meta" ', doc_html, count=1)


ROW_LABEL_RE = re.compile(r'(<tr>\s*<td\b[^>]*>)([^<]+?) \(([^()<]+)\)</td>')


def split_row_labels(doc_html):
    """'Debug logs (container and app logs)' in a row's first cell: the bracket part goes on a grey line."""
    return ROW_LABEL_RE.sub(r'\1\2<span class="sub">\3</span></td>', doc_html)


NOTE_RE = re.compile(r'<p (data-block-id="[^"]*" data-section="[^"]*")>(\*\(Form hỏi:.*?\)\*)')


def mark_notes(doc_html):
    """Italic helper lines that start with *(Form hỏi: become a muted boxed note."""
    def fix(m):
        inner = m.group(2)[1:-1]  # drop the outer asterisks
        return '<p class="note" %s><em>%s</em>' % (m.group(1), inner)
    return NOTE_RE.sub(fix, doc_html)


class ChangesRenderer(base.Renderer):
    """Block ids c1, c2, ... so the changes table never collides with the document's b1, b2, ..."""

    def attrs(self):
        self.count += 1
        return 'data-block-id="c%d" data-section="%s"' % (self.count, base.esc(self.section))


def cell(text):
    return " ".join(str(text or "").split()).replace("|", "\\|") or "-"


def changes_html(path, round_no):
    items = json.loads(Path(path).expanduser().read_text(encoding="utf-8"))
    if not isinstance(items, list):
        sys.exit("changes file must be a json list of {item, before, after}")
    lines = ["## Chỗ đã sửa ở vòng %d" % round_no, ""]
    if items:
        lines += ["| Chỗ | Trước (vòng %d) | Sau (vòng %d) |" % (round_no - 1, round_no), "|---|---|---|"]
        lines += ["| %s | %s | %s |" % (cell(it.get("item")), cell(it.get("before")), cell(it.get("after")))
                  for it in items]
    else:
        lines.append("Vòng này không sửa chữ nào trong tài liệu.")
    return ChangesRenderer().render("\n".join(lines)), len(items)


FIRST_H1_RE = re.compile(r"<h1\b[^>]*>.*?</h1>\n?", re.S)


def insert_after_first_h1(doc_html, block):
    m = FIRST_H1_RE.search(doc_html)
    at = m.end() if m else 0
    return doc_html[:at] + block + "\n" + doc_html[at:]


def main():
    ap = argparse.ArgumentParser(description="Render markdown into a published-style html page.")
    ap.add_argument("source")
    ap.add_argument("--title")
    ap.add_argument("--out", help="default: <source-basename>.html beside the source")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--changes", help="json list of {item, before, after}: what changed since last round")
    args = ap.parse_args()

    src = Path(args.source).expanduser().resolve()
    if not src.is_file():
        sys.exit("Source not found: %s" % src)
    renderer = base.Renderer()
    doc_html = split_row_labels(mark_meta(mark_notes(renderer.render(src.read_text(encoding="utf-8")))))
    changed = None
    if args.changes:
        block, changed = changes_html(args.changes, args.round)
        doc_html = insert_after_first_h1(doc_html, block)
    stem = src.name[:-3] if src.name.lower().endswith(".md") else src.name
    out = Path(args.out).expanduser().resolve() if args.out else src.with_name(stem + ".html")
    title = args.title or renderer.first_h1 or stem

    page = (
        '<!DOCTYPE html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>%s</title>\n%s<style>%s</style>\n</head>\n<body>\n"
        '<article class="paper" data-toc-root>\n%s\n</article>\n</body>\n</html>\n'
        % (html.escape(title), FONTS, CSS, doc_html))
    out.write_text(page, encoding="utf-8")
    print("Built: %s" % out)
    print("Blocks: %d | title: %s" % (renderer.count, title))
    if changed is not None:
        print("Changes table: round %d, %d rows" % (args.round, changed))


if __name__ == "__main__":
    main()
