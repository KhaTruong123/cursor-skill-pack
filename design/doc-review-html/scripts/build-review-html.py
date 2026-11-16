#!/usr/bin/env python3
"""Old plain review page builder. NOT the default: use build-review-page.py by default.

Kept because build-published-review.py, inject-comment-layer.py and
read-review-comments.py import its Renderer and path helpers.

Build a self-contained plain review page (html) from a markdown file.

Usage:
  build-review-html.py <source.md> [--out path] [--round N]
                       [--resolved resolved.json] [--title "..."]

The page lets a reader select text and attach comments. Comments are written to
<source-basename>.review-comments.round<N>.json beside the page, through the
local helper review-comment-file-server.py, which this script starts when needed.
Standard library only. The page shell (CSS + JS) lives in
review-page-template.html next to this script.
"""
import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

TEMPLATE = Path(__file__).with_name("review-page-template.html")
SERVER_SCRIPT = Path(__file__).with_name("review-comment-file-server.py")
SERVER_PORT = int(os.environ.get("DOC_REVIEW_PORT", "47615"))
PAGE_SUFFIX = ".review.html"
RESOLVED_PANEL_RE = re.compile(r'<details class="rv-resolved">.*?</details>', re.S)
ROUND_IN_PAGE_RE = re.compile(r'<script type="application/json" id="review-meta">.*?"round": (\d+)', re.S)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)(\d+)[.)]\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
HR_RE = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
STATUS_LABELS = {
    "done": "Đã sửa",
    "answered": "Đã trả lời",
    "needs-decision": "Chờ bạn quyết",
    "declined": "Giữ nguyên",
}


def esc(text):
    return html.escape(text, quote=True)


def inline(text, keep_br=False):
    """Inline markdown to html: `code`, **bold**, [text](url). All else escaped."""
    out = []
    for part in re.split(r"(`[^`]+`)", text):
        if len(part) > 2 and part.startswith("`") and part.endswith("`"):
            out.append("<code>" + esc(part[1:-1]) + "</code>")
            continue
        s = esc(part)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
                   r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
        if keep_br:
            s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s)
        out.append(s)
    return "".join(out)


def plain(text):
    """Heading text without markdown markers, used as the section name."""
    return re.sub(r"[`*]", "", text).strip()


def split_row(line):
    """Split a pipe-table row into cells. Pipes inside `code` or written as \\| stay."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, buf, in_code, i = [], [], False, 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


class Renderer:
    """Line-based markdown renderer. Every block gets data-block-id + data-section."""

    def __init__(self):
        self.out = []
        self.count = 0
        self.section = ""
        self.first_h1 = None

    def attrs(self):
        self.count += 1
        return 'data-block-id="b%d" data-section="%s"' % (self.count, esc(self.section))

    def is_block_start(self, lines, i):
        line = lines[i]
        return bool(
            not line.strip() or HEADING_RE.match(line) or FENCE_RE.match(line)
            or UL_RE.match(line) or OL_RE.match(line) or line.lstrip().startswith(">")
            or HR_RE.match(line) or self.is_table_start(lines, i)
        )

    @staticmethod
    def is_table_start(lines, i):
        return ("|" in lines[i] and i + 1 < len(lines)
                and "|" in lines[i + 1] and TABLE_SEP_RE.match(lines[i + 1]) is not None)

    def render(self, text):
        lines = text.replace("\r\n", "\n").split("\n")
        i = 0
        # YAML front matter is shown as-is in a code block.
        if lines and lines[0].strip() == "---":
            end = next((k for k in range(1, len(lines)) if lines[k].strip() == "---"), None)
            if end:
                self.code_block(lines[1:end])
                i = end + 1
        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
            elif FENCE_RE.match(line):
                i = self.fenced(lines, i)
            elif HEADING_RE.match(line):
                self.heading(HEADING_RE.match(line))
                i += 1
            elif self.is_table_start(lines, i):
                i = self.table(lines, i)
            elif HR_RE.match(line):
                self.out.append("<hr>")
                i += 1
            elif UL_RE.match(line) or OL_RE.match(line):
                i = self.list_block(lines, i)
            elif line.lstrip().startswith(">"):
                i = self.blockquote(lines, i)
            else:
                i = self.paragraph(lines, i)
        return "\n".join(self.out)

    def heading(self, m):
        level, text = len(m.group(1)), m.group(2)
        self.section = plain(text)
        if level == 1 and self.first_h1 is None:
            self.first_h1 = self.section
        self.out.append("<h%d %s>%s</h%d>" % (level, self.attrs(), inline(text), level))

    def code_block(self, code_lines):
        self.out.append("<pre %s><code>%s</code></pre>" % (self.attrs(), esc("\n".join(code_lines))))

    def fenced(self, lines, i):
        fence = FENCE_RE.match(lines[i]).group(1)
        j, code = i + 1, []
        while j < len(lines) and not lines[j].strip().startswith(fence):
            code.append(lines[j])
            j += 1
        self.code_block(code)
        return j + 1

    def paragraph(self, lines, i):
        buf = [lines[i].strip()]
        i += 1
        while i < len(lines) and not self.is_block_start(lines, i):
            buf.append(lines[i].strip())
            i += 1
        self.out.append("<p %s>%s</p>" % (self.attrs(), inline(" ".join(buf))))
        return i

    def blockquote(self, lines, i):
        buf = []
        while i < len(lines) and lines[i].lstrip().startswith(">"):
            buf.append(inline(re.sub(r"^\s*>\s?", "", lines[i])))
            i += 1
        self.out.append("<blockquote %s>%s</blockquote>" % (self.attrs(), "<br>".join(buf)))
        return i

    def list_block(self, lines, i):
        """Consecutive items of one kind. Nesting is shown as indent, not a nested list."""
        ordered = OL_RE.match(lines[i]) is not None
        item_re = OL_RE if ordered else UL_RE
        items = []  # [indent_level, text]
        start = int(OL_RE.match(lines[i]).group(2)) if ordered else 1
        while i < len(lines):
            m = item_re.match(lines[i])
            if m:
                items.append([min(len(m.group(1)) // 2, 2), m.group(3) if ordered else m.group(2)])
            elif lines[i].strip() and lines[i].startswith(" ") and not self.is_block_start(lines, i):
                items[-1][1] += " " + lines[i].strip()  # wrapped continuation line
            else:
                break
            i += 1
        tag = "ol" if ordered else "ul"
        self.out.append("<%s%s>" % (tag, ' start="%d"' % start if ordered and start != 1 else ""))
        for level, text in items:
            cls = ' class="lvl%d"' % level if level else ""
            self.out.append("<li%s %s>%s</li>" % (cls, self.attrs(), inline(text)))
        self.out.append("</%s>" % tag)
        return i

    def table(self, lines, i):
        header = split_row(lines[i])
        i += 2  # header row + separator row
        rows = []
        while i < len(lines) and "|" in lines[i] and lines[i].strip():
            rows.append(split_row(lines[i]))
            i += 1
        self.out.append('<div class="table-wrap"><table>')
        self.out.append("<thead><tr>")
        for cell in header:
            self.out.append("<th %s>%s</th>" % (self.attrs(), inline(cell, keep_br=True)))
        self.out.append("</tr></thead><tbody>")
        for row in rows:
            row = (row + [""] * len(header))[:max(len(header), len(row))]
            self.out.append("<tr>")
            for cell in row:
                self.out.append("<td %s>%s</td>" % (self.attrs(), inline(cell, keep_br=True)))
            self.out.append("</tr>")
        self.out.append("</tbody></table></div>")
        return i


def resolved_panel(path):
    """Collapsible panel listing last round's comments and what was done about each."""
    items = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(items, list):
        raise ValueError("resolved file must be a json list of {quote, comment, action, status}")
    rows = []
    for it in items:
        status = str(it.get("status", "")).strip()
        label = STATUS_LABELS.get(status, status)
        cls = status if status in STATUS_LABELS else ""
        quote = str(it.get("quote", "")).strip()
        rows.append(
            "<li>%s<div><span class=\"lbl\">Bạn comment:</span> %s</div>"
            "<div><span class=\"lbl\">trợ lý AI đã làm:</span> %s%s</div></li>" % (
                '<div class="q">"%s"</div>' % esc(quote) if quote else "",
                esc(str(it.get("comment", ""))),
                esc(str(it.get("action", ""))),
                ' <span class="rv-status %s">%s</span>' % (cls, esc(label)) if label else "",
            ))
    return ('<details class="rv-resolved"><summary>Vòng trước: trợ lý AI đã xử lý (%d comment)</summary>'
            "<ol>%s</ol></details>" % (len(rows), "".join(rows)))


def previous_panel(out, round_no):
    """Resolved panel of the page being replaced, when it is the same round. Lets a
    rebuild inside one round keep the panel without the resolved json at hand."""
    if not out.is_file():
        return ""
    old = out.read_text(encoding="utf-8")
    found = ROUND_IN_PAGE_RE.search(old)
    panel = RESOLVED_PANEL_RE.search(old)
    return panel.group(0) if panel and found and int(found.group(1)) == round_no else ""


def comments_file_name(out, round_no):
    """Must match comments_file() in review-comment-file-server.py."""
    stem = out.name[: -len(PAGE_SUFFIX)] if out.name.endswith(PAGE_SUFFIX) else out.stem
    return "%s.review-comments.round%d.json" % (stem, round_no)


def portable_source_path(src):
    """Return (source_path, repo_root_name). Relative to the git root when there is
    one, so the page does not carry the machine's user name. Otherwise ~-relative
    or absolute."""
    try:
        root = subprocess.run(
            ["git", "-C", str(src.parent), "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, check=True).stdout.strip()
        root = Path(root).resolve()
        return str(src.relative_to(root)), root.name
    except (subprocess.CalledProcessError, FileNotFoundError, ValueError):
        pass
    try:
        return "~/" + str(src.relative_to(Path.home())), ""
    except ValueError:
        return str(src), ""


def slugify(name):
    return re.sub(r"[^a-z0-9._-]+", "-", name.lower()).strip("-") or "document"


def main():
    ap = argparse.ArgumentParser(description="Build a commentable review page from markdown.")
    ap.add_argument("source")
    ap.add_argument("--out", help="default: <source-basename>.review.html beside the source; "
                                  "keep the .review.html ending or comments cannot be saved to a file")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--resolved", help="json list of {quote, comment, action, status} from last round")
    ap.add_argument("--title")
    args = ap.parse_args()

    src = Path(args.source).expanduser().resolve()
    if not src.is_file():
        sys.exit("Source not found: %s" % src)
    raw = src.read_bytes()
    renderer = Renderer()
    doc_html = renderer.render(raw.decode("utf-8"))

    base = src.name[:-3] if src.name.lower().endswith(".md") else src.name
    out = Path(args.out).expanduser().resolve() if args.out else src.with_name(base + ".review.html")
    title = args.title or renderer.first_h1 or base
    now = datetime.now().astimezone()
    source_path, repo_root_name = portable_source_path(src)

    meta = {
        "doc_title": title,
        "slug": slugify(base),
        "source_path": source_path,
        "repo_root_name": "",  # left empty on purpose: the page must not carry the repo folder name
        "round": args.round,
        "built_at": now.isoformat(timespec="seconds"),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "comments_file": comments_file_name(out, args.round),
        "server_port": SERVER_PORT,
    }
    panel = resolved_panel(args.resolved) if args.resolved else previous_panel(out, args.round)

    page = TEMPLATE.read_text(encoding="utf-8")
    replacements = [
        ("{{TITLE}}", esc(title)),
        ("{{SOURCE_NAME}}", esc(src.name)),
        ("{{ROUND}}", str(args.round)),
        ("{{BUILT_AT}}", now.strftime("%Y-%m-%d %H:%M (UTC%z)")),
        ("{{COMMENTS_FILE}}", esc(meta["comments_file"])),
        # "</" is escaped so the json can never close its own script tag.
        ("{{META_JSON}}", json.dumps(meta, ensure_ascii=False).replace("</", "<\\/")),
        ("{{RESOLVED_PANEL}}", panel),
        ("{{DOC_HTML}}", doc_html),  # last, so document text is never re-substituted
    ]
    for key, value in replacements:
        page = page.replace(key, value)
    out.write_text(page, encoding="utf-8")

    print("Built: %s" % out)
    print("Blocks: %d | round: %d | size: %.1f KB | slug: %s"
          % (renderer.count, args.round, out.stat().st_size / 1024, meta["slug"]))
    print("Comments file: %s" % out.with_name(meta["comments_file"]))
    up = subprocess.run([sys.executable, str(SERVER_SCRIPT), "--ensure"],
                        capture_output=True, text=True).returncode == 0
    if up and out.name.endswith(PAGE_SUFFIX):
        print("Open: http://127.0.0.1:%d/review?path=%s" % (SERVER_PORT, quote(str(out), safe="/")))
    else:
        print("WARNING: comments will NOT be saved to the file (%s). The page keeps them in the browser only."
              % ("review server did not start" if not up else "page name does not end with " + PAGE_SUFFIX))


if __name__ == "__main__":
    main()
