#!/usr/bin/env python3
"""Local helper for review pages: serves a review page and keeps its comments
in a json file beside it, so comments survive a browser change.

A review page is an .html file inside the home directory that either ends with
.review.html (built from markdown by build-review-html.py) or carries the marker
<!-- comment-layer:start --> (any HTML page given the layer by inject-comment-layer.py).

Usage:
  review-comment-file-server.py                 run in the foreground
  review-comment-file-server.py --ensure        start in the background unless already running
  review-comment-file-server.py --install-launch-agent     start at every login (macOS)
  review-comment-file-server.py --uninstall-launch-agent

Routes (127.0.0.1 only):
  GET /ping.js                         lets a page opened from disk detect the server
  GET /review?path=<abs page.html>     the page itself
  GET /view?path=<abs page.html>       any .html under a plans/ or docs/ folder, read-only
  GET /comments?path=..&round=N        the comment file, or null when there is none yet
  PUT /comments?path=..&round=N        write the comment file

The only file this server ever writes is
<name>.review-comments.round<N>.json beside an existing review page inside the
home directory, where <name> is the page file name without .review.html (old
pages) or without .html (pages with the comment layer). Standard library only.
"""
import json
import os
import plistlib
import subprocess
import sys
import tempfile
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

HOST = "127.0.0.1"
PORT = int(os.environ.get("DOC_REVIEW_PORT", "47615"))
PAGE_SUFFIX = ".review.html"
HTML_SUFFIX = ".html"
LAYER_MARKER = "<!-- comment-layer:start -->"
MAX_BODY = 5 * 1024 * 1024
MAX_PAGE = 32 * 1024 * 1024
ORIGINS = {"http://127.0.0.1:%d" % PORT, "http://localhost:%d" % PORT}
HOSTS = {o.split("//", 1)[1] for o in ORIGINS}
AGENT_LABEL = "local.doc-review-html.comment-file-server"
AGENT_PLIST = Path.home() / "Library" / "LaunchAgents" / (AGENT_LABEL + ".plist")
LOG_FILE = Path.home() / "Library" / "Logs" / "doc-review-html-server.log"


class Refuse(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def comments_file(page, round_no):
    """Comment file beside a review page. Must match comments_file_name() in build-review-html.py
    for .review.html pages and inject-comment-layer.py for pages with the layer."""
    suffix = PAGE_SUFFIX if page.name.lower().endswith(PAGE_SUFFIX) else HTML_SUFFIX
    return page.with_name(page.name[: -len(suffix)] + ".review-comments.round%d.json" % round_no)


def is_review_page(page):
    """An .html file that is either a built .review.html page or carries the comment-layer marker."""
    name = page.name.lower()
    if not name.endswith(HTML_SUFFIX) or not page.is_file():
        return False
    if name.endswith(PAGE_SUFFIX):
        return True
    try:
        if page.stat().st_size > MAX_PAGE:
            return False
        return LAYER_MARKER in page.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return False


def page_from_query(query):
    """The review page a request points at. Symlinks are resolved before the checks."""
    raw = query.get("path", [""])[0]
    if not raw or not os.path.isabs(raw):
        raise Refuse(400, "path must be an absolute path to a review page (.html)")
    page = Path(raw).resolve()
    # Home directory first, so a path outside it never gets its contents read.
    try:
        page.relative_to(Path.home().resolve())
    except ValueError:
        raise Refuse(403, "review page is outside the home directory")
    if not is_review_page(page):
        raise Refuse(404, "no such review page")
    return page


def viewable_from_query(query):
    """Any .html page under a plans/ or docs/ folder in the home directory, read-only.
    Lets an index page link to older pages that have no comment layer."""
    raw = query.get("path", [""])[0]
    if not raw or not os.path.isabs(raw):
        raise Refuse(400, "path must be an absolute path to an .html page")
    page = Path(raw).resolve()
    try:
        page.relative_to(Path.home().resolve())
    except ValueError:
        raise Refuse(403, "page is outside the home directory")
    if (page.suffix.lower() != HTML_SUFFIX or not page.is_file()
            or not {"plans", "docs"} & set(page.parts[:-1])):
        raise Refuse(404, "no such page under plans/ or docs/")
    if page.stat().st_size > MAX_PAGE:
        raise Refuse(413, "page too large")
    return page


def round_from_query(query):
    raw = query.get("round", [""])[0]
    if not raw.isdigit() or not 0 < int(raw) < 1000:
        raise Refuse(400, "round must be a number")
    return int(raw)


class Handler(BaseHTTPRequestHandler):
    server_version = "doc-review"

    def log_message(self, fmt, *args):
        pass

    def reply(self, status, body, content_type="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def guard(self, write, page=False):
        """Only this server's own pages may talk to it. Other websites open in the
        same browser must not be able to read or write review files."""
        site = self.headers.get("Sec-Fetch-Site", "same-origin")
        # Opening the page itself as a full tab is fine from anywhere (a link, or the
        # copy opened from disk handing over): the site that linked cannot read it.
        full_tab = (page and self.headers.get("Sec-Fetch-Mode") == "navigate"
                    and self.headers.get("Sec-Fetch-Dest") == "document")
        if site not in ("same-origin", "none") and not full_tab:
            raise Refuse(403, "cross-site request")
        if write and self.headers.get("Origin", "") not in ORIGINS:
            raise Refuse(403, "bad origin")

    def state_js(self, query):
        """For the page opened from disk, which can load a script from here but cannot
        read json: which comment ids the file holds, and which were deleted."""
        try:
            target = comments_file(page_from_query(query), round_from_query(query))
            data = json.loads(target.read_text(encoding="utf-8")) if target.is_file() else {}
            state = {"ids": [c.get("id") for c in data.get("comments", []) if isinstance(c, dict)],
                     "deleted_ids": data.get("deleted_ids", [])}
        except (Refuse, ValueError, OSError, AttributeError):
            state = None
        self.reply(200, "window.__docReviewState = %s;\n" % json.dumps(state),
                   "application/javascript; charset=utf-8")

    def route(self, method):
        url = urlsplit(self.path)
        query = parse_qs(url.query)
        try:
            # The Host check stops other sites that point a domain name at 127.0.0.1.
            if self.headers.get("Host", "") not in HOSTS:
                raise Refuse(403, "bad host")
            if method == "GET" and url.path == "/ping.js":
                return self.reply(200, "window.__docReviewServer = true;\n",
                                  "application/javascript; charset=utf-8")
            if method == "GET" and url.path == "/state.js":
                return self.state_js(query)
            if method == "GET" and url.path == "/favicon.ico":
                return self.reply(204, b"", "image/x-icon")
            self.guard(write=method == "PUT", page=url.path in ("/review", "/view"))
            if method == "GET" and url.path == "/review":
                return self.reply(200, page_from_query(query).read_bytes(), "text/html; charset=utf-8")
            if method == "GET" and url.path == "/view":
                return self.reply(200, viewable_from_query(query).read_bytes(), "text/html; charset=utf-8")
            if url.path == "/comments":
                target = comments_file(page_from_query(query), round_from_query(query))
                if method == "GET":
                    # No file yet is a normal state for a fresh page, so not an error.
                    return self.reply(200, target.read_bytes() if target.is_file() else "null")
                return self.write_comments(target)
            raise Refuse(404, "not found")
        except Refuse as err:
            self.reply(err.status, {"ok": False, "error": str(err)})
        except OSError as err:
            self.reply(500, {"ok": False, "error": str(err)})

    def write_comments(self, target):
        if not self.headers.get("Content-Type", "").startswith("application/json"):
            raise Refuse(415, "content type must be application/json")
        length = int(self.headers.get("Content-Length") or 0)
        if not 0 < length <= MAX_BODY:
            raise Refuse(413, "body missing or too large")
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except ValueError:
            raise Refuse(400, "body is not json")
        if not isinstance(data, dict) or not isinstance(data.get("comments"), list):
            raise Refuse(400, "body must be an object with a comments list")
        # Write to a temp file first so a crash never leaves a half-written comment file.
        fd, tmp = tempfile.mkstemp(dir=str(target.parent), prefix=".review-comments-", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump(data, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            os.replace(tmp, target)
        except OSError:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise
        self.reply(200, {"ok": True, "file": target.name, "count": len(data["comments"])})

    def do_GET(self):
        self.route("GET")

    def do_PUT(self):
        self.route("PUT")


def is_running():
    try:
        with urllib.request.urlopen("http://%s:%d/ping.js" % (HOST, PORT), timeout=1) as res:
            return b"__docReviewServer" in res.read()
    except OSError:
        return False


def ensure_running():
    """Start a detached copy unless one already answers. Returns True when it is up."""
    if is_running():
        return True
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "ab") as log:
        subprocess.Popen([sys.executable, str(Path(__file__).resolve())], stdin=subprocess.DEVNULL,
                         stdout=log, stderr=log, start_new_session=True)
    for _ in range(30):
        time.sleep(0.1)
        if is_running():
            return True
    return False


def launchctl(*args):
    return subprocess.run(["launchctl"] + list(args), capture_output=True, text=True)


def install_launch_agent():
    AGENT_PLIST.parent.mkdir(parents=True, exist_ok=True)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(AGENT_PLIST, "wb") as handle:
        plistlib.dump({
            "Label": AGENT_LABEL,
            "ProgramArguments": [sys.executable, str(Path(__file__).resolve())],
            "RunAtLoad": True,
            "KeepAlive": True,
            "StandardOutPath": str(LOG_FILE),
            "StandardErrorPath": str(LOG_FILE),
        }, handle)
    domain = "gui/%d" % os.getuid()
    launchctl("bootout", domain, str(AGENT_PLIST))
    res = launchctl("bootstrap", domain, str(AGENT_PLIST))
    if res.returncode != 0:
        sys.exit("launchctl bootstrap failed: %s" % (res.stderr.strip() or res.stdout.strip()))
    print("Installed: %s (starts at every login, log: %s)" % (AGENT_PLIST, LOG_FILE))


def uninstall_launch_agent():
    launchctl("bootout", "gui/%d" % os.getuid(), str(AGENT_PLIST))
    if AGENT_PLIST.exists():
        AGENT_PLIST.unlink()
    print("Removed: %s" % AGENT_PLIST)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--ensure":
        up = ensure_running()
        print("Review server: %s at http://%s:%d" % ("running" if up else "NOT running", HOST, PORT))
        sys.exit(0 if up else 1)
    if arg == "--install-launch-agent":
        return install_launch_agent()
    if arg == "--uninstall-launch-agent":
        return uninstall_launch_agent()
    if arg:
        sys.exit(__doc__)
    try:
        server = ThreadingHTTPServer((HOST, PORT), Handler)
    except OSError as err:
        sys.exit("Cannot listen on %s:%d (%s). Is the server already running?" % (HOST, PORT, err))
    print("Review server on http://%s:%d" % (HOST, PORT), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
