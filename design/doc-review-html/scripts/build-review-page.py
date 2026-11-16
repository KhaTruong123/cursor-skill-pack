#!/usr/bin/env python3
"""Build the review page the user reads: published look + comment layer + TOC nav, in one command.

Usage:
  build-review-page.py <source.md> [--round N] [--title T] [--out page.html]
                       [--resolved resolved.json] [--changes changes.json]

Steps, in order:
  1. build-published-review.py   markdown to styled <source-basename>.html
  2. inject-comment-layer.py     comment drawer, round N, "Vòng trước" panel from --resolved
  3. inject-toc-nav-into-html.py TOC nav (artifact-toc-nav skill)
  4. review-comment-file-server.py --ensure, so comments reach the json file

From round 2 on, --changes is required: a json list of {"item", "before", "after"}
that becomes the "Chỗ đã sửa ở vòng N" table at the top of the page. Pass an empty
list [] when nothing in the text changed. Standard library only.
"""
import argparse
import importlib.util
import json
import subprocess
import tempfile
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PY = sys.executable
TOC_INJECTOR = HERE.parents[1] / "html-toc-nav/scripts/inject-toc-nav-into-html.py"


def run(cmd):
    result = subprocess.run([PY, "-I"] + [str(c) for c in cmd], capture_output=True, text=True)
    out = (result.stdout + result.stderr).strip()
    if result.returncode != 0:
        sys.exit("Failed: %s\n%s" % (Path(cmd[0]).name, out))
    return out


def keep_resolved_of_same_round(page, round_no):
    """Step 1 rewrites the page, so save the old "Vòng trước" list before it is lost."""
    if not page.exists():
        return None
    spec = importlib.util.spec_from_file_location("inject_comment_layer", HERE / "inject-comment-layer.py")
    layer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(layer)
    meta = layer.existing_meta(page.read_text(encoding="utf-8"))
    if meta.get("round") != round_no or not meta.get("resolved"):
        return None
    tmp = tempfile.NamedTemporaryFile("w", suffix=".resolved.json", delete=False, encoding="utf-8")
    json.dump(meta["resolved"], tmp, ensure_ascii=False)
    tmp.close()
    return tmp.name


def main():
    ap = argparse.ArgumentParser(description="Build a published-style review page with comments and TOC.")
    ap.add_argument("source")
    ap.add_argument("--round", type=int, default=1)
    ap.add_argument("--title")
    ap.add_argument("--out", help="default: <source-basename>.html beside the source")
    ap.add_argument("--resolved", help="json list of {quote, comment, action, status} from last round")
    ap.add_argument("--changes", help="json list of {item, before, after}; required from round 2")
    args = ap.parse_args()

    if args.round >= 2 and not args.changes:
        sys.exit("Round %d needs --changes changes.json (the before/after table). "
                 "Use a file with [] if no text changed." % args.round)
    src = Path(args.source).expanduser().resolve()
    stem = src.name[:-3] if src.name.lower().endswith(".md") else src.name
    page = Path(args.out).expanduser().resolve() if args.out else src.with_name(stem + ".html")

    build = [HERE / "build-published-review.py", src, "--out", page, "--round", args.round]
    layer = [HERE / "inject-comment-layer.py", page, "--round", args.round]
    if args.title:
        build += ["--title", args.title]
        layer += ["--title", args.title]
    if args.changes:
        build += ["--changes", args.changes]
    resolved = args.resolved or keep_resolved_of_same_round(page, args.round)
    if resolved:
        layer += ["--resolved", resolved]

    print(run(build))
    layer_out = run(layer)
    print(run([TOC_INJECTOR, page]) if TOC_INJECTOR.exists() else "WARNING: TOC injector not found")
    server = run([HERE / "review-comment-file-server.py", "--ensure"])
    if server:
        print(server)
    print(layer_out)
    old = src.with_name(stem + ".review.html")
    if old.exists():
        print("Note: an old plain page %s is beside it; give the user only the Open link above." % old.name)


if __name__ == "__main__":
    main()
