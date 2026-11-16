#!/usr/bin/env python3
"""Add (or refresh) a text-selection comment layer on a locally written HTML page.

Usage:
  inject-comment-layer.py page.html [--round N] [--resolved resolved.json] [--title "..."]

What it does, idempotently:
- Tags block elements in the content root ([data-toc-root], else article.paper,
  article, main, body) with data-block-id and data-section, only where missing.
  Text inside <svg> is never touched.
- Replaces the block between <!-- comment-layer:start --> and <!-- comment-layer:end -->
  (inserted before </body>, or appended when the page has no </body>). The block holds
  the page meta json, one <style> and one <script>.

The layer shows nothing unless the page is opened from disk or from 127.0.0.1/localhost.
Comments are saved by review-comment-file-server.py to
<page-name>.review-comments.round<N>.json beside the page. Standard library only.
"""
import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from urllib.parse import quote
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
SNIPPET = HERE.parent / "assets" / "comment-layer-snippet.html"
BLOCK_RE = re.compile(r"<!-- comment-layer:start -->.*?<!-- comment-layer:end -->\n?", re.S)
META_RE = re.compile(r'<script type="application/json" id="review-meta">(.*?)</script>', re.S)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}
SKIP = {"head", "script", "style", "template", "noscript", "svg"}
BLOCK_TAGS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "figcaption", "th", "td",
              "blockquote", "pre", "dt", "dd"}
SECTION_HEADS = {"h1", "h2", "h3"}


def load_sibling(filename, name):
    """Import a sibling script whose file name has hyphens."""
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


class Tagger(HTMLParser):
    """One pass over the page: finds the content root, then the block elements inside it
    that still need data-block-id / data-section. Positions are offsets into the source."""

    def __init__(self, source, root_offset=None):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.starts = [0]
        for m in re.finditer("\n", source):
            self.starts.append(m.end())
        self.root_offset = root_offset      # None: pass 1 (find candidates)
        self.stack = []                     # [name, rec, in_root_marker]
        self.candidates = {}                # priority -> offset of first match
        self.in_root = False
        self.root_depth = -1
        self.has_body = "<body" in source.lower()
        self.section = [""]                 # current section ref (list so a heading can fill it later)
        self.recs = []                      # block records in document order
        self.heading = None                 # (name, ref, parts) while inside a heading
        self.existing_ids = set()

    # --- helpers
    def abs_pos(self):
        line, col = self.getpos()
        return self.starts[line - 1] + col

    def skipped(self):
        return any(item[0] in SKIP for item in self.stack)

    def inside(self):
        if self.root_offset is not None:
            return self.in_root
        return True

    def under_standard_block(self):
        for name, rec, _ in self.stack:
            if name in BLOCK_TAGS or (rec and rec.get("callout")):
                return True
        return False

    # --- parser callbacks
    def handle_starttag(self, tag, attrs):
        self.start(tag, attrs, self_closing=False)

    def handle_startendtag(self, tag, attrs):
        self.start(tag, attrs, self_closing=True)

    def start(self, tag, attrs, self_closing):
        d = dict(attrs)
        pos = self.abs_pos()
        classes = (d.get("class") or "").split()
        if self.root_offset is None:
            if "data-toc-root" in d:
                self.candidates.setdefault(0, pos)
            elif tag == "article" and "paper" in classes:
                self.candidates.setdefault(1, pos)
            elif tag == "article":
                self.candidates.setdefault(2, pos)
            elif tag == "main":
                self.candidates.setdefault(3, pos)
        pushed = tag not in VOID and not self_closing
        if self.root_offset is not None and not self.in_root and pos == self.root_offset:
            self.in_root = True
            self.root_depth = len(self.stack)
        if self.root_offset is not None and tag == "body" and self.root_offset == -1:
            self.in_root = True
            self.root_depth = len(self.stack)
        rec = None
        if self.root_offset is not None and self.in_root and not self.skipped() and tag != "svg":
            if "data-block-id" in d:
                self.existing_ids.add(d["data-block-id"])
            callout = tag == "div" and "callout" in classes
            is_block = tag in BLOCK_TAGS or callout
            is_generic = tag == "div" and not callout and not self.under_standard_block()
            if is_block or is_generic:
                text = self.get_starttag_text()
                at = pos + len(text) - (2 if text.endswith("/>") else 1)
                rec = {"tag": tag, "at": at, "has_id": "data-block-id" in d,
                       "has_section": "data-section" in d, "generic": is_generic,
                       "has_text": False, "callout": callout, "section": self.section}
                if tag in SECTION_HEADS:
                    ref = [""]
                    rec["section"] = ref
                    self.section = ref
                    self.heading = (tag, ref, [])
                self.recs.append(rec)
        if pushed:
            self.stack.append([tag, rec, self.in_root])

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                break
        else:
            return
        while len(self.stack) > i:
            name, rec, _ = self.stack.pop()
            if self.heading and name == self.heading[0] and rec and rec["section"] is self.heading[1]:
                self.heading[1][0] = squash("".join(self.heading[2]))
                self.heading = None
            if self.in_root and len(self.stack) == self.root_depth and self.root_offset != -1:
                self.in_root = False

    def handle_data(self, data):
        if not data.strip() or self.root_offset is None or not self.in_root:
            return
        if self.skipped():
            return
        if self.heading:
            self.heading[2].append(data)
        # The text belongs to the nearest enclosing tagged element (inline tags in between do not count).
        for item in reversed(self.stack):
            if item[1] is not None:
                item[1]["has_text"] = True
                break


def find_root(source):
    pass1 = Tagger(source)
    pass1.feed(source)
    pass1.close()
    for priority in sorted(pass1.candidates):
        return pass1.candidates[priority]
    return -1  # body, or the whole page when there is no <body>


def tag_blocks(source):
    """Return the page with data-block-id / data-section added where missing, and the count of tags added."""
    root = find_root(source)
    t = Tagger(source, root_offset=root)
    if root == -1 and not t.has_body:
        t.in_root = True
        t.root_depth = 0
    t.feed(source)
    t.close()
    used = set(t.existing_ids)
    inserts = []
    for n, rec in enumerate(r for r in t.recs if not (r["generic"] and not r["has_text"])):
        if rec["has_id"] and rec["has_section"]:
            continue
        add = ""
        if not rec["has_id"]:
            salt = 0
            while True:
                digest = hashlib.sha1(("%s|%d|%d" % (rec["section"][0], n, salt)).encode("utf-8")).hexdigest()[:8]
                bid = "b" + digest
                if bid not in used:
                    break
                salt += 1
            used.add(bid)
            add += ' data-block-id="%s"' % bid
        if not rec["has_section"]:
            add += ' data-section="%s"' % html_attr(rec["section"][0])
        inserts.append((rec["at"], add))
    for at, add in sorted(inserts, reverse=True):
        source = source[:at] + add + source[at:]
    return source, len(inserts)


def html_attr(text):
    return text.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def page_title(source, fallback):
    m = TITLE_RE.search(source)
    if m:
        text = squash(re.sub(r"<[^>]+>", "", m.group(1)))
        if text:
            return text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return fallback


def existing_meta(source):
    block = BLOCK_RE.search(source)
    if not block:
        return {}
    m = META_RE.search(block.group(0))
    try:
        return json.loads(m.group(1)) if m else {}
    except ValueError:
        return {}


def main():
    ap = argparse.ArgumentParser(description="Add the comment layer to a local HTML page.")
    ap.add_argument("page")
    ap.add_argument("--round", type=int, help="default: round already in the page, else 1")
    ap.add_argument("--resolved", help="json list of {quote, comment, action, status} from last round")
    ap.add_argument("--title", help="default: the page <title>")
    args = ap.parse_args()

    page = Path(args.page).expanduser().resolve()
    if not page.is_file() or page.suffix.lower() != ".html":
        sys.exit("Not an .html file: %s" % page)
    source = page.read_text(encoding="utf-8")
    old = existing_meta(source)
    outside = BLOCK_RE.sub("", source)
    if 'id="review-meta"' in outside:
        sys.exit("This is a page built by build-review-html.py; it already has its own comment layer.")

    round_no = args.round or old.get("round") or 1
    if args.resolved:
        items = json.loads(Path(args.resolved).read_text(encoding="utf-8"))
        if not isinstance(items, list):
            sys.exit("resolved file must be a json list of {quote, comment, action, status}")
        resolved = [{k: str(it.get(k, "")) for k in ("quote", "comment", "action", "status")} for it in items]
    else:
        resolved = old.get("resolved", []) if old.get("round") == round_no else []

    build = load_sibling("build-review-html.py", "build_review_html")
    server = load_sibling("review-comment-file-server.py", "review_comment_file_server")
    source_path, repo_root_name = build.portable_source_path(page)
    title = args.title or page_title(source, page.stem)
    meta = {
        "kind": "html",
        "title": title,
        "slug": build.slugify(page.stem),
        "page_path": str(page),
        "source_path": source_path,
        "repo_root_name": repo_root_name,
        "round": round_no,
        "built_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "comments_file": server.comments_file(page, round_no).name,
        "server_port": server.PORT,
        "resolved": resolved,
    }
    # "<" is escaped so the json can never close its own script tag or open a comment.
    meta_json = json.dumps(meta, ensure_ascii=False).replace("<", "\\u003c")
    layer = ("<!-- comment-layer:start -->\n"
             '<script type="application/json" id="review-meta">%s</script>\n%s'
             "<!-- comment-layer:end -->\n") % (meta_json, SNIPPET.read_text(encoding="utf-8"))
    if not layer.rstrip().endswith("<!-- comment-layer:end -->"):
        sys.exit("Snippet file is damaged: %s" % SNIPPET)

    tagged, added = tag_blocks(BLOCK_RE.sub("", source))
    idx = tagged.lower().rfind("</body>")
    if idx == -1:
        action, out = "appended", tagged.rstrip("\n") + "\n" + layer
    else:
        action, out = "inserted", tagged[:idx] + layer + tagged[idx:]
    if old:
        action = "refreshed"
    page.write_text(out, encoding="utf-8")
    print("%s comment layer: %s" % (action, page))
    print("Round: %d | block attributes added: %d | comments file: %s"
          % (round_no, added, page.with_name(meta["comments_file"])))
    print("Open: http://127.0.0.1:%d/review?path=%s (needs the review server: review-comment-file-server.py --ensure)"
          % (server.PORT, quote(str(page), safe="/")))


if __name__ == "__main__":
    main()
