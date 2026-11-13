#!/usr/bin/env python3
"""Put the diagram kit into an HTML page and copy each .excalidraw file into the page.

For every <script type="application/json" class="xd-scene" data-src="name.excalidraw">
in the page, the JSON inside is replaced with the current content of that file
(path relative to the page). The kit block between <!-- xd-kit:start --> and
<!-- xd-kit:end --> is added before </body>, or refreshed. Safe to run again.

It also checks each scene with excalidraw-tool.py check (same folder).

Usage: python3 sync-excalidraw-into-html.py page.html [more.html ...]
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

SNIPPET = (Path(__file__).resolve().parent.parent / "assets" / "excalidraw-embed-snippet.html").read_text()
KIT_BLOCK = re.compile(r"<!-- xd-kit:start -->.*?<!-- xd-kit:end -->\n?", re.S)
SCENE = re.compile(r'(<script[^>]*class="xd-scene"[^>]*data-src="([^"]+)"[^>]*>)(.*?)(</script>)', re.S)


def _load_tool():
    spec = importlib.util.spec_from_file_location("excalidraw_tool", Path(__file__).resolve().parent / "excalidraw-tool.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_scene = _load_tool().check


def sync(page: Path):
    html = page.read_text()
    problems = []

    def replace(m):
        src = page.parent / m.group(2)
        try:
            scene = json.loads(src.read_text())
        except (OSError, json.JSONDecodeError) as err:
            problems.append(f"{src.name}: {err}")
            return m.group(0)
        problems.extend(check_scene(scene, src.name))
        body = json.dumps(scene, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        return m.group(1) + body + m.group(4)

    html, count = SCENE.subn(replace, html)
    if KIT_BLOCK.search(html):
        html = KIT_BLOCK.sub(lambda _: SNIPPET, html, count=1)
    else:
        idx = html.lower().rfind("</body>")
        html = html + SNIPPET if idx == -1 else html[:idx] + SNIPPET + html[idx:]
    page.write_text(html)
    return count, problems


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    status = 0
    for arg in sys.argv[1:]:
        count, problems = sync(Path(arg))
        print(f"{arg}: {count} diagram da dong bo")
        for p in problems:
            print("  loi:", p)
            status = 2
    return status


if __name__ == "__main__":
    sys.exit(main())
