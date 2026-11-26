#!/usr/bin/env python3
"""Check the hand-drawn diagrams (<figure class="hd">) in HTML pages, with no browser.

Reports, per figure:
  - text that spills out of the box it sits in, overlaps other text, or runs past the viewBox
  - <script>, <style> or <foreignObject> inside the SVG, and hard-coded hex colors
  - a missing role="img", aria-label or <figcaption>
  - em-dash or en-dash in a label
and, per page, a missing or doubled kit block.

Text width comes from the real advance widths of the embedded Patrick Hand font
(measured once, stored below), so the result matches the browser within a pixel or two.
Prints "clean" when nothing is wrong. Exit code 1 when something is.

Standard library only, no network. Python 3.8 or newer. Run with -I:
  python3 -I check-hand-diagram.py page.html [more.html ...]
"""
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

# Patrick Hand advance widths in em, measured in a browser from the embedded font.
# Accented letters (Vietnamese included) have the width of their base letter.
_W = {
    " ": .23, "!": .247, '"': .303, "#": .457, "$": .507, "%": .643, "&": .53, "'": .164, "(": .334, ")": .364,
    "*": .404, "+": .48, ",": .202, "-": .404, ".": .214, "/": .423, "0": .448, "1": .363, "2": .468, "3": .448,
    "4": .375, "5": .423, "6": .399, "7": .495, "8": .433, "9": .367, ":": .232, ";": .232, "<": .396, "=": .572,
    ">": .4, "?": .368, "@": .55, "A": .488, "B": .507, "C": .548, "D": .475, "E": .442, "F": .375, "G": .48,
    "H": .468, "I": .235, "J": .37, "K": .523, "L": .372, "M": .595, "N": .532, "O": .556, "P": .481, "Q": .655,
    "R": .454, "S": .459, "T": .468, "U": .55, "V": .562, "W": .616, "X": .601, "Y": .442, "Z": .507, "[": .303,
    "\\": .42, "]": .296, "^": .37, "_": .571, "`": .22, "a": .392, "b": .412, "c": .388, "d": .39, "e": .398,
    "f": .359, "g": .445, "h": .42, "i": .224, "j": .235, "k": .415, "l": .266, "m": .68, "n": .452, "o": .403,
    "p": .428, "q": .463, "r": .385, "s": .385, "t": .344, "u": .4, "v": .4, "w": .463, "x": .448, "y": .423,
    "z": .428, "{": .339, "|": .176, "}": .328, "~": .529, " ": .23, "Đ": .55, "đ": .45, "Æ": .661,
    "æ": .682, "Ø": .568, "ø": .42, "ß": .529, "×": .49, "÷": .519, "°": .232, "±": .475, "©": .759, "®": .76,
    "‘": .19, "’": .22, "“": .315, "”": .303, "•": .352, "…": .571, "₫": .44, "€": .481, "£": .55, "¥": .464,
    "–": .42, "—": .648,
}
ASCENT, DESCENT = 1.04, 0.31
MONO_EM = 0.6
SIZES = {"hd-small": 13.5, "hd-note": 14, "hd-title": 18, "hd-mono": 12.5}
VOID = {"rect", "path", "line", "circle", "ellipse", "polygon", "polyline", "use", "image"}


def text_width(s, size, mono):
    if mono:
        return len(s) * MONO_EM * size
    total = 0.0
    for ch in s:
        if ch in _W:
            total += _W[ch]
            continue
        base = [c for c in unicodedata.normalize("NFD", ch) if not unicodedata.combining(c)]
        total += _W.get(base[0], .55) if base else 0
    return total * size


def num(v, default=0.0):
    try:
        return float(re.match(r"-?[\d.]+", v or "").group(0))
    except (AttributeError, ValueError):
        return default


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.figs, self.fig, self.depth, self.in_svg, self.text = [], None, 0, False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if tag == "figure" and "hd" in cls and self.fig is None:
            self.fig = {"svg": None, "rects": [], "texts": [], "issues": [], "caption": False}
            self.depth = 0
            return
        if self.fig is None:
            return
        if tag == "figure":
            self.depth += 1
        if tag == "figcaption":
            self.fig["caption"] = True
        if tag == "svg" and self.fig["svg"] is None:
            self.fig["svg"] = a
            self.in_svg = True
            return
        if not self.in_svg:
            return
        if tag in ("script", "style", "foreignobject"):
            self.fig["issues"].append("<{}> inside the SVG".format(tag))
        for k, v in a.items():
            if v and re.search(r"#[0-9a-fA-F]{3,8}\b", v) and k in ("fill", "stroke", "style", "stop-color"):
                self.fig["issues"].append('hard-coded color {}="{}" (use the kit classes)'.format(k, v))
        if "transform" in a:
            self.fig["issues"].append("transform on <{}>: positions cannot be checked, use plain x and y".format(tag))
        if tag == "rect":
            self.fig["rects"].append((num(a.get("x")), num(a.get("y")), num(a.get("width")), num(a.get("height"))))
        if tag == "text":
            self.text = {"a": a, "cls": cls, "s": ""}

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self.text is not None:
            self.text["s"] += data

    def handle_endtag(self, tag):
        if self.fig is None:
            return
        if tag == "text" and self.text is not None:
            self.fig["texts"].append(self.text)
            self.text = None
        elif tag == "svg":
            self.in_svg = False
        elif tag == "figure":
            if self.depth > 0:
                self.depth -= 1
            else:
                self.figs.append(self.fig)
                self.fig = None


def check_fig(n, fig):
    out = ["fig {}: {}".format(n, i) for i in fig["issues"]]
    svg = fig["svg"]
    if svg is None:
        return out + ["fig {}: no <svg>".format(n)]
    if svg.get("role") != "img" or not svg.get("aria-label"):
        out.append('fig {}: the <svg> needs role="img" and an aria-label'.format(n))
    if not fig["caption"]:
        out.append("fig {}: no <figcaption> saying what the figure shows".format(n))
    vb = [num(v) for v in (svg.get("viewbox") or "0 0 860 400").replace(",", " ").split()]
    vx, vy, vw, vh = (vb + [0, 0, 860, 400])[:4] if len(vb) < 4 else vb[:4]
    boxes = []
    for t in fig["texts"]:
        s = " ".join(t["s"].split())
        if not s:
            continue
        if "—" in s or "–" in s:
            out.append('fig {}: "{}" has an em-dash or en-dash'.format(n, s))
        a, cls = t["a"], t["cls"]
        size = num(a.get("font-size"), 0) or next((SIZES[c] for c in cls if c in SIZES), 16)
        w = text_width(s, size, "hd-mono" in cls)
        x, y = num(a.get("x")), num(a.get("y"))
        anchor = a.get("text-anchor", "start")
        left = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        boxes.append((s, left, y - ASCENT * size, w, (ASCENT + DESCENT) * size))
    for i, (s, bx, by, bw, bh) in enumerate(boxes):
        if bx < vx - 1 or bx + bw > vx + vw + 1 or by + bh > vy + vh + 1:
            out.append('fig {}: "{}" runs past the viewBox'.format(n, s))
        cx, cy = bx + bw / 2, by + bh / 2
        homes = [r for r in fig["rects"] if r[0] < cx < r[0] + r[2] and r[1] < cy < r[1] + r[3]]
        if homes:
            rx, _, rw, _ = min(homes, key=lambda r: r[2] * r[3])
            if bx < rx + 2 or bx + bw > rx + rw - 2:
                out.append('fig {}: "{}" spills out of its box (text {}px, box {}px)'.format(n, s, round(bw), round(rw)))
        for o in boxes[i + 1:]:
            if bx < o[1] + o[3] and o[1] < bx + bw and by < o[2] + o[4] and o[2] < by + bh:
                out.append('fig {}: "{}" overlaps "{}"'.format(n, s, o[0]))
    return out


def check_page(path):
    html = path.read_text(encoding="utf-8")
    p = Page()
    p.feed(html)
    out = []
    kits = html.count("<!-- hand-diagram-kit:start -->")
    if p.figs and kits == 0:
        out.append("no kit on the page: run inject-hand-diagram-kit.py")
    if kits > 1:
        out.append("the kit is on the page {} times: keep one".format(kits))
    for n, fig in enumerate(p.figs, 1):
        out += check_fig(n, fig)
    return len(p.figs), out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    bad = False
    for arg in sys.argv[1:]:
        count, issues = check_page(Path(arg))
        if issues:
            bad = True
            print("{} ({} figures):".format(arg, count))
            for i in issues:
                print("  " + i)
        else:
            print("{} ({} figures): clean".format(arg, count))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
