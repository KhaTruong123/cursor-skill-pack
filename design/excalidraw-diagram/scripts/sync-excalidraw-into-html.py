#!/usr/bin/env python3
"""Put the diagram kit into an HTML page and copy each .excalidraw file into the page.

For every <script type="application/json" class="xd-scene" data-src="name.excalidraw">
in the page, the JSON inside is replaced with the current content of that file
(path relative to the page). The kit block between <!-- xd-kit:start --> and
<!-- xd-kit:end --> is added before </body>, or refreshed. Safe to run again.

It also checks each scene: valid JSON, unique ids, text containers that exist.

Usage: python3 sync-excalidraw-into-html.py page.html [more.html ...]
"""
import json
import re
import sys
from pathlib import Path

SNIPPET = (Path(__file__).resolve().parent.parent / "assets" / "excalidraw-embed-snippet.html").read_text()
KIT_BLOCK = re.compile(r"<!-- xd-kit:start -->.*?<!-- xd-kit:end -->\n?", re.S)
SCENE = re.compile(r'(<script[^>]*class="xd-scene"[^>]*data-src="([^"]+)"[^>]*>)(.*?)(</script>)', re.S)


def check_scene(scene, name):
    problems = []
    elements = [e for e in scene.get("elements", []) if not e.get("isDeleted")]
    seen = set()
    for e in elements:
        if e.get("id") in seen:
            problems.append(f"{name}: id bi lap lai '{e.get('id')}'")
        seen.add(e.get("id"))
        for key in ("x", "y"):
            if not isinstance(e.get(key), (int, float)):
                problems.append(f"{name}: phan tu '{e.get('id')}' thieu {key}")
    for e in elements:
        cid = e.get("containerId")
        if e.get("type") == "text" and cid and cid not in seen:
            problems.append(f"{name}: text '{e.get('id')}' tro toi containerId '{cid}' khong co")
    return problems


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
