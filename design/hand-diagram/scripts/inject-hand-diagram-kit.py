#!/usr/bin/env python3
"""Insert (or refresh) the hand-diagram kit in an HTML file, once per page.

The kit goes right after the page's first </style>, or at the very top when the
page has no <style>. Running it again replaces the block between
<!-- hand-diagram-kit:start --> and <!-- hand-diagram-kit:end -->, so it never
adds a second copy.

Standard library only, no network. Python 3.8 or newer. Run with -I:
  python3 -I inject-hand-diagram-kit.py page.html [more.html ...]
"""
import re
import sys
from pathlib import Path

KIT = (Path(__file__).resolve().parent.parent / "assets" / "hand-diagram-kit.html").read_text(encoding="utf-8")
BLOCK = re.compile(r"<!-- hand-diagram-kit:start -->.*?<!-- hand-diagram-kit:end -->\n?", re.S)


def inject(path):
    html = path.read_text(encoding="utf-8")
    if BLOCK.search(html):
        path.write_text(BLOCK.sub(lambda _: KIT, html, count=1), encoding="utf-8")
        return "refreshed"
    m = re.search(r"</style>\n?", html)
    pos = m.end() if m else 0
    path.write_text(html[:pos] + KIT + html[pos:], encoding="utf-8")
    return "inserted"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    for arg in sys.argv[1:]:
        try:
            print("{}: {}".format(inject(Path(arg)), arg))
        except OSError as e:
            print("error: {}: {}".format(arg, e), file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
