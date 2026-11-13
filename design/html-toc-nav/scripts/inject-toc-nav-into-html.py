#!/usr/bin/env python3
"""Insert (or refresh) the TOC nav snippet in one or more HTML files.

Idempotent: a block between <!-- toc-nav:start --> and <!-- toc-nav:end -->
is replaced; otherwise the snippet goes right before </body>, or at the end
of the file when there is no </body> (artifact source files often have none).

Usage: inject-toc-nav-into-html.py page.html [more.html ...]
"""
import re
import sys
from pathlib import Path

SNIPPET = (Path(__file__).resolve().parent.parent / "assets" / "toc-nav-snippet.html").read_text()
BLOCK = re.compile(r"<!-- toc-nav:start -->.*?<!-- toc-nav:end -->\n?", re.S)


def inject(path: Path) -> str:
    html = path.read_text()
    if BLOCK.search(html):
        html, action = BLOCK.sub(lambda _: SNIPPET, html, count=1), "refreshed"
    else:
        idx = html.lower().rfind("</body>")
        if idx == -1:
            html, action = html.rstrip("\n") + "\n" + SNIPPET, "appended"
        else:
            html, action = html[:idx] + SNIPPET + html[idx:], "inserted"
    path.write_text(html)
    return action


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    for arg in sys.argv[1:]:
        p = Path(arg)
        try:
            print(f"{inject(p)}: {p}")
        except OSError as e:
            print(f"error: {p}: {e}", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
