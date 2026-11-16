#!/usr/bin/env python3
"""Print the comments of a review page as a compact numbered list.

Usage:
  read-review-comments.py <source.md | page.html | page.review.html | slug | comments.json>

- A path to an existing .json file is read directly.
- A source .md, a .review.html page or any .html page with the comment layer:
  the comment file beside it is used, <basename>.review-comments.round<N>.json
  (basename = file name without .md, .review.html or .html), highest round first.
- For pages with the comment layer (kind: html) the page itself is the source.
- A bare slug: the same file is searched for under the current git repo.
- ~/Downloads is checked last, for files exported by hand from the page.
Exit code 1 with a clear message when nothing is found.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

DOWNLOADS = Path.home() / "Downloads"


SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
ROUND_RE = re.compile(r"\.round(\d+)\.json$")


def git_root():
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True).stdout.strip()
        return Path(top)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def beside_source(p, base):
    """Comment files written beside the page: next to the given path, or, for a
    bare slug, anywhere under the current git repo."""
    if p.parent != Path(".") or p.exists():
        return list(p.resolve().parent.glob(base + ".review-comments.round*.json"))
    found = []
    for folder, dirs, files in os.walk(git_root() or Path.cwd()):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        found += [Path(folder) / f for f in files
                  if f.lower().startswith(base.lower() + ".review-comments.round") and f.endswith(".json")]
    return found


def newest_round_first(files):
    def key(f):
        m = ROUND_RE.search(f.name)
        return (int(m.group(1)) if m else 0, f.stat().st_mtime)
    return sorted(files, key=key, reverse=True)


def find_file(arg):
    p = Path(arg).expanduser()
    if p.is_file() and p.suffix.lower() == ".json":
        return p, []
    base = p.name
    for suffix in (".review.html", ".html", ".md"):
        if base.lower().endswith(suffix):
            base = base[: -len(suffix)]
    matches = newest_round_first(beside_source(p, base))
    if not matches:
        matches = newest_round_first(DOWNLOADS.glob(base.lower() + ".review-comments*.json"))
    if not matches:
        sys.stderr.write(
            "No comment file found: %s.review-comments.round<N>.json beside the source, "
            "nor in %s.\nThe page writes that file on the first saved comment, when it is "
            "open through the review server. Ask the user whether they commented yet, "
            "or to paste the comments into chat. Do not guess comments.\n" % (base, DOWNLOADS))
        sys.exit(1)
    return matches[0], matches[1:]


def resolve_source(source_path, repo_root_name, page_path=""):
    """Best effort: turn the stored portable path back into a real file.
    A page with the comment layer stores its own absolute path too, which wins."""
    if page_path and Path(page_path).expanduser().is_file():
        return Path(page_path).expanduser()
    if not source_path:
        return None
    p = Path(source_path).expanduser()
    if p.is_absolute():
        return p if p.is_file() else None
    roots = [r for r in (git_root(), Path.cwd()) if r]
    for root in roots:
        # Prefer the repo the page was built from; accept any root that has the file.
        if (root / p).is_file():
            if repo_root_name and root.name != repo_root_name:
                print("Note: resolved inside '%s', page was built in '%s'" % (root.name, repo_root_name))
            return root / p
    return None


def main():
    if len(sys.argv) != 2:
        sys.stderr.write(__doc__)
        sys.exit(1)
    path, older = find_file(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        comments = data["comments"]
    except (ValueError, KeyError, TypeError) as err:
        sys.stderr.write("Not a review comment file (%s): %s\n" % (err, path))
        sys.exit(1)

    repo = data.get("repo_root_name") or ""
    print("File: %s (modified %s)" % (
        path, datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")))
    if older:
        print("Older files ignored: %s" % ", ".join(f.name for f in older))
    print("Doc: %s" % data.get("doc_title", ""))
    print("source_path: %s%s" % (data.get("source_path", ""), " (repo: %s)" % repo if repo else ""))
    print("round: %s | page built: %s | saved: %s" % (
        data.get("round", "?"), data.get("built_at", "?"),
        data.get("saved_at") or data.get("exported_at", "?")))

    src = resolve_source(data.get("source_path", ""), repo, data.get("page_path", ""))
    markdown = src.with_suffix(".md") if src and src.suffix.lower() == ".html" else None
    if data.get("kind") == "html" and markdown and markdown.is_file():
        # A page built by build-review-page.py: the markdown beside it is the source.
        print("kind: published page built from markdown (edit the .md, then re-run "
              "build-review-page.py --round <N+1> --resolved ... --changes ...)")
        print("Source file: %s" % markdown)
        print("Page: %s" % src)
    elif data.get("kind") == "html":
        # The page is its own source: Claude edits the html, then re-runs inject-comment-layer.py.
        print("kind: html (the page itself is the source of truth; edit it, then re-run "
              "inject-comment-layer.py --round <N+1> --resolved ...)")
        print("Source file: %s" % (src if src else "not resolved from this directory (run from inside the repo)"))
    elif src is None:
        print("Source file: not resolved from this directory (run from inside the repo)")
    else:
        same = hashlib.sha256(src.read_bytes()).hexdigest() == data.get("source_sha256")
        print("Source file: %s" % src)
        print("Source changed since the page was built: %s" % (
            "no" if same else "YES, quotes may no longer match exactly"))

    print("\n%d comment(s)\n" % len(comments))
    for n, c in enumerate(comments, 1):
        print("%d. [%s] (%s)" % (n, c.get("section") or "-", c.get("block_id") or "whole document"))
        if c.get("quote"):
            print('   Quote: "%s"' % c["quote"])
        print("   Comment: %s" % str(c.get("comment", "")).replace("\n", "\n            "))
        print()


if __name__ == "__main__":
    main()
