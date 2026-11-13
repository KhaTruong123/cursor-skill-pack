#!/usr/bin/env python3
"""Make, check and export .excalidraw diagrams. Python standard library only, no network.

  new   spec.json out.excalidraw   Build a full .excalidraw file from a short spec
                                   (boxes, arrows, notes). Arrows get correct end points
                                   and bindings, labels get sized.
  check file.excalidraw            Report broken files: bad JSON, duplicate ids, text or
                                   arrows pointing to elements that do not exist.
  svg   file.excalidraw out.svg    Export a hand-drawn style SVG with the Patrick Hand
                                   font embedded, so it opens offline in any browser.

Spec format for `new` (all sizes in px, y grows downward):
  {"nodes": [{"id": "a", "label": "Start\\nhere", "x": 0, "y": 0,
              "shape": "rectangle|ellipse|diamond", "color": "green|blue|yellow|red|plain",
              "w": 200, "h": 90}],
   "edges": [{"from": "a", "to": "b", "label": "file", "dashed": false}],
   "notes": [{"text": "side note", "x": 0, "y": 200}]}
  w and h are optional. Shape defaults to rectangle, color to plain.

Works with Python 3.8 or newer. Run with -I so Python ignores the current folder:
  python3 -I excalidraw-tool.py new spec.json diagram.excalidraw
"""
import json
import math
import random
import re
import sys
from pathlib import Path

COLORS = {
    "green": ("#2f9e44", "#b2f2bb"),
    "blue": ("#1971c2", "#a5d8ff"),
    "yellow": ("#f08c00", "#ffec99"),
    "red": ("#e03131", "#ffc9c9"),
    "plain": ("#1e1e1e", "transparent"),
}
INK = "#1e1e1e"
NOTE = "#868e96"
GAP = 6
SNIPPET = Path(__file__).resolve().parent.parent / "assets" / "excalidraw-embed-snippet.html"


# ---------- new ----------

def base(eid, etype, x, y, w, h, seed, stroke=INK, bg="transparent", **extra):
    e = {"id": eid, "type": etype, "x": x, "y": y, "width": w, "height": h, "angle": 0,
         "strokeColor": stroke, "backgroundColor": bg, "fillStyle": "solid", "strokeWidth": 2,
         "strokeStyle": "solid", "roughness": 1, "opacity": 100, "groupIds": [], "frameId": None,
         "roundness": None, "seed": seed, "version": 1, "versionNonce": seed + 1, "isDeleted": False,
         "boundElements": [], "updated": 1, "link": None, "locked": False}
    e.update(extra)
    return e


def text_el(eid, x, y, w, h, s, seed, size, container=None, align="center", valign="middle", color=INK):
    return base(eid, "text", x, y, w, h, seed, stroke=color, text=s, originalText=s, fontSize=size,
                fontFamily=5, textAlign=align, verticalAlign=valign, containerId=container,
                lineHeight=1.25, autoResize=True)


def text_width(s, size):
    return max(len(line) for line in s.split("\n")) * size * 0.55


def border_point(node, tx, ty):
    """Point on the node outline in the direction of (tx, ty), pushed GAP px outward."""
    cx, cy = node["x"] + node["width"] / 2, node["y"] + node["height"] / 2
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    hw, hh = node["width"] / 2, node["height"] / 2
    if node["type"] == "ellipse":
        t = 1 / math.sqrt((dx / hw) ** 2 + (dy / hh) ** 2)
    elif node["type"] == "diamond":
        t = 1 / (abs(dx) / hw + abs(dy) / hh)
    else:
        t = min(hw / abs(dx) if dx else float("inf"), hh / abs(dy) if dy else float("inf"))
    length = math.hypot(dx, dy)
    t += GAP / length
    return cx + dx * t, cy + dy * t


def build(spec, warnings):
    els, by_id, seed = [], {}, [1000]

    def nseed():
        seed[0] += 7
        return seed[0]

    for n in spec.get("nodes", []):
        label = n.get("label", "")
        stroke, bg = COLORS.get(n.get("color", "plain"), COLORS["plain"])
        shape = n.get("shape", "rectangle")
        w = n.get("w") or max(160, round(text_width(label, 20) + 40))
        h = n.get("h") or max(90, label.count("\n") * 25 + 50)
        roundness = {"type": 3} if shape == "rectangle" else ({"type": 2} if shape == "diamond" else None)
        el = base(n["id"], shape, n["x"], n["y"], w, h, nseed(), stroke=stroke, bg=bg, roundness=roundness)
        th = (label.count("\n") + 1) * 25
        t = text_el(n["id"] + "-t", n["x"] + 10, n["y"] + (h - th) / 2, w - 20, th, label, nseed(), 20,
                    container=n["id"])
        el["boundElements"].append({"type": "text", "id": t["id"]})
        els += [el, t]
        by_id[n["id"]] = el

    for i, ed in enumerate(spec.get("edges", [])):
        a, b = by_id[ed["from"]], by_id[ed["to"]]
        acx, acy = a["x"] + a["width"] / 2, a["y"] + a["height"] / 2
        bcx, bcy = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2
        if ed.get("offset"):
            # shift both ends sideways, so two arrows between the same boxes do not overlap
            length = math.hypot(bcx - acx, bcy - acy) or 1
            ox, oy = -(bcy - acy) / length * ed["offset"], (bcx - acx) / length * ed["offset"]
            acx, acy, bcx, bcy = acx + ox, acy + oy, bcx + ox, bcy + oy
        sx, sy = border_point(a, bcx, bcy)
        ex, ey = border_point(b, acx, acy)
        sx, sy, ex, ey = (round(v, 2) for v in (sx, sy, ex, ey))
        aid = ed.get("id") or "arrow-%d" % (i + 1)
        ar = base(aid, "arrow", sx, sy, round(abs(ex - sx), 2), round(abs(ey - sy), 2), nseed(),
                  strokeStyle="dashed" if ed.get("dashed") else "solid",
                  points=[[0, 0], [round(ex - sx, 2), round(ey - sy, 2)]], lastCommittedPoint=None,
                  startBinding={"elementId": a["id"], "focus": 0, "gap": GAP},
                  endBinding={"elementId": b["id"], "focus": 0, "gap": GAP},
                  startArrowhead=None, endArrowhead="arrow", elbowed=False, roundness={"type": 2})
        a["boundElements"].append({"type": "arrow", "id": aid})
        b["boundElements"].append({"type": "arrow", "id": aid})
        els.append(ar)
        if ed.get("label"):
            lw = round(text_width(ed["label"], 16) + 8, 2)
            if math.hypot(ex - sx, ey - sy) < lw + 40:
                warnings.append("arrow '%s' is too short for its label '%s': move the boxes %d px further apart"
                                % (aid, ed["label"], math.ceil(lw + 40 - math.hypot(ex - sx, ey - sy))))
            t = text_el(aid + "-t", (sx + ex) / 2 - lw / 2, (sy + ey) / 2 - 10, lw, 20, ed["label"], nseed(), 16,
                        container=aid)
            ar["boundElements"].append({"type": "text", "id": t["id"]})
            els.append(t)

    for i, note in enumerate(spec.get("notes", [])):
        s, size = note["text"], note.get("size", 16)
        els.append(text_el(note.get("id") or "note-%d" % (i + 1), note["x"], note["y"],
                           round(text_width(s, size) + 8, 2), (s.count("\n") + 1) * size * 1.25, s, nseed(), size,
                           align="left", valign="top", color=note.get("color", NOTE)))

    return {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com", "elements": els,
            "appState": {"viewBackgroundColor": "#ffffff", "gridSize": 20}, "files": {}}


# ---------- check ----------

def check(scene, name="diagram"):
    problems = []
    if scene.get("type") != "excalidraw":
        problems.append("%s: top-level \"type\" is not \"excalidraw\"" % name)
    els = [e for e in scene.get("elements", []) if not e.get("isDeleted")]
    by_id = {}
    for e in els:
        if e.get("id") in by_id:
            problems.append("%s: duplicate id '%s'" % (name, e.get("id")))
        by_id[e.get("id")] = e
        for key in ("x", "y"):
            if not isinstance(e.get(key), (int, float)):
                problems.append("%s: element '%s' has no number for %s" % (name, e.get("id"), key))
    for e in els:
        cid = e.get("containerId")
        if e.get("type") == "text" and cid:
            c = by_id.get(cid)
            if not c:
                problems.append("%s: text '%s' points to missing container '%s'" % (name, e["id"], cid))
            elif not any(b.get("id") == e["id"] for b in c.get("boundElements") or []):
                problems.append("%s: container '%s' does not list its text '%s'" % (name, cid, e["id"]))
        if e.get("type") in ("arrow", "line"):
            pts = e.get("points") or []
            if len(pts) < 2:
                problems.append("%s: arrow '%s' needs at least 2 points" % (name, e["id"]))
            for key in ("startBinding", "endBinding"):
                b = e.get(key)
                if b and b.get("elementId") not in by_id:
                    problems.append("%s: arrow '%s' %s points to missing '%s'" % (name, e["id"], key, b.get("elementId")))
    return problems


# ---------- svg ----------

def fmt(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


class Rough:
    """Two slightly bent strokes per line, like Excalidraw. Seeded, so output is stable."""

    def __init__(self, seed, roughness):
        self.rnd = random.Random(seed)
        self.r = roughness

    def j(self, o):
        return (self.rnd.random() * 2 - 1) * o

    def line(self, x1, y1, x2, y2, passes):
        length = math.hypot(x2 - x1, y2 - y1) or 1
        o = self.r * min(1.8, 0.6 + length * 0.004)
        nx, ny = -(y2 - y1) / length, (x2 - x1) / length
        d = ""
        for _ in range(passes):
            bow = self.j(self.r * min(4, length * 0.01))
            c1 = (x1 + (x2 - x1) * 0.33 + nx * bow + self.j(o), y1 + (y2 - y1) * 0.33 + ny * bow + self.j(o))
            c2 = (x1 + (x2 - x1) * 0.66 + nx * bow + self.j(o), y1 + (y2 - y1) * 0.66 + ny * bow + self.j(o))
            d += "M%s %sC%s %s %s %s %s %s" % (fmt(x1 + self.j(o)), fmt(y1 + self.j(o)), fmt(c1[0]), fmt(c1[1]),
                                               fmt(c2[0]), fmt(c2[1]), fmt(x2 + self.j(o)), fmt(y2 + self.j(o)))
        return d

    def poly(self, pts, closed, passes):
        n = len(pts)
        return "".join(self.line(*pts[i], *pts[(i + 1) % n], passes) for i in range(n if closed else n - 1))

    def jitter(self, d, o):
        return re.sub(r"-?\d+(\.\d+)?", lambda m: fmt(float(m.group(0)) + self.j(o)), d)


def smooth(pts, closed):
    n = len(pts)

    def p(i):
        return pts[i % n] if closed else pts[max(0, min(n - 1, i))]

    d = "M%s %s" % (fmt(pts[0][0]), fmt(pts[0][1]))
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = p(i - 1), p(i), p(i + 1), p(i + 2)
        d += "C%s %s %s %s %s %s" % (fmt(p1[0] + (p2[0] - p0[0]) / 6), fmt(p1[1] + (p2[1] - p0[1]) / 6),
                                     fmt(p2[0] - (p3[0] - p1[0]) / 6), fmt(p2[1] - (p3[1] - p1[1]) / 6),
                                     fmt(p2[0]), fmt(p2[1]))
    return d + ("Z" if closed else "")


def round_rect(x, y, w, h, r):
    return ("M{a} {y}L{b} {y}Q{r_} {y} {r_} {c}L{r_} {d}Q{r_} {bt} {b} {bt}L{a} {bt}Q{x} {bt} {x} {d}L{x} {c}Q{x} {y} {a} {y}Z"
            .format(a=fmt(x + r), b=fmt(x + w - r), c=fmt(y + r), d=fmt(y + h - r), x=fmt(x), y=fmt(y),
                    r_=fmt(x + w), bt=fmt(y + h)))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def font_css():
    try:
        html = SNIPPET.read_text()
    except OSError:
        return ""
    return "\n".join(re.findall(r"@font-face\s*{[^}]*}", html))


def stroke_attrs(e):
    w = e.get("strokeWidth", 1)
    s = 'stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"' % (e.get("strokeColor", INK), w)
    if e.get("strokeStyle") == "dashed":
        s += ' stroke-dasharray="%s %s"' % (8 + w, 8 + w * 2)
    elif e.get("strokeStyle") == "dotted":
        s += ' stroke-dasharray="1.5 %s"' % (6 + w * 2)
    return s


def svg_text(e, box):
    lines = str(e.get("text", "")).split("\n")
    fs = e.get("fontSize", 20)
    lh = fs * e.get("lineHeight", 1.25)
    total = len(lines) * lh
    align = e.get("textAlign", "left")
    anchor = {"left": "start", "center": "middle", "right": "end"}.get(align, "start")
    if box:
        bx, by, bw, bh = box
        x = bx + bw / 2 if align == "center" else (bx + bw - 5 if align == "right" else bx + 5)
        va = e.get("verticalAlign", "middle")
        top = by + 5 if va == "top" else (by + bh - 5 - total if va == "bottom" else by + bh / 2 - total / 2)
    else:
        w = e.get("width", 0)
        x = e["x"] + w / 2 if align == "center" else (e["x"] + w if align == "right" else e["x"])
        top = e["y"]
    family = "'XD Patrick Hand','Patrick Hand',cursive" if e.get("fontFamily", 5) in (1, 5, 8) else (
        "Menlo,monospace" if e.get("fontFamily") == 3 else "system-ui,sans-serif")
    spans = "".join('<tspan x="%s" y="%s">%s</tspan>' % (fmt(x), fmt(top + i * lh + (lh - fs) / 2 + fs * 0.82), esc(s) or " ")
                    for i, s in enumerate(lines))
    return '<text text-anchor="%s" fill="%s" font-size="%s" font-family="%s">%s</text>' % (
        anchor, e.get("strokeColor", INK), fs, family, spans)


def arrow_head(kind, tip, frm, e, rough):
    if not kind:
        return ""
    ang = math.atan2(tip[1] - frm[1], tip[0] - frm[0])
    size = min(22, max(10, math.hypot(tip[0] - frm[0], tip[1] - frm[1]) * 0.45))

    def pt(da, length):
        return tip[0] - length * math.cos(ang + da), tip[1] - length * math.sin(ang + da)

    attrs = stroke_attrs(e).split(' stroke-dasharray')[0]
    passes = 2 if rough.r else 1
    if kind == "arrow":
        p1, p2 = pt(0.45, size), pt(-0.45, size)
        return '<path %s d="%s"/>' % (attrs, rough.line(*p1, *tip, passes) + rough.line(*p2, *tip, passes))
    if kind in ("triangle", "triangle_outline"):
        q1, q2 = pt(0.4, size), pt(-0.4, size)
        d = "M%s %sL%s %sL%s %sZ" % (fmt(tip[0]), fmt(tip[1]), fmt(q1[0]), fmt(q1[1]), fmt(q2[0]), fmt(q2[1]))
        fill = e.get("strokeColor", INK) if kind == "triangle" else "none"
        return '<path %s d="%s"/>' % (attrs.replace('fill="none"', 'fill="%s"' % fill), d)
    if kind == "bar":
        b1, b2 = pt(math.pi / 2, 8), pt(-math.pi / 2, 8)
        return '<path %s d="M%s %sL%s %s"/>' % (attrs, fmt(b1[0]), fmt(b1[1]), fmt(b2[0]), fmt(b2[1]))
    c = pt(0, 5)
    return '<circle %s cx="%s" cy="%s" r="5"/>' % (attrs.replace('fill="none"', 'fill="%s"' % e.get("strokeColor", INK)), fmt(c[0]), fmt(c[1]))


def shape_svg(e):
    r = e.get("roughness", 1)
    rough = Rough(e.get("seed", 1), r)
    passes = 2 if r and e.get("strokeStyle", "solid") == "solid" else 1
    x, y, w, h = e["x"], e["y"], e.get("width", 0), e.get("height", 0)
    bg = e.get("backgroundColor", "transparent")
    fill = bg if bg and bg != "transparent" else None
    out, sa = [], stroke_attrs(e)
    t = e["type"]
    if t in ("rectangle", "frame", "image", "embeddable", "iframe"):
        rad = min(32, 0.25 * min(w, h)) if e.get("roundness") else 0
        outline = round_rect(x, y, w, h, rad) if rad else "M%s %sh%sv%sh%sZ" % (fmt(x), fmt(y), fmt(w), fmt(h), fmt(-w))
        if fill:
            out.append('<path d="%s" fill="%s"/>' % (outline, fill))
        d = "".join(rough.jitter(outline, r * 1.2) for _ in range(passes)) if rad else rough.poly(
            [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True, passes)
        out.append('<path %s d="%s"/>' % (sa, d))
    elif t == "diamond":
        pts = [(x + w / 2, y), (x + w, y + h / 2), (x + w / 2, y + h), (x, y + h / 2)]
        if fill:
            out.append('<path d="M%sZ" fill="%s"/>' % ("L".join("%s %s" % (fmt(a), fmt(b)) for a, b in pts), fill))
        out.append('<path %s d="%s"/>' % (sa, rough.poly(pts, True, passes)))
    elif t == "ellipse":
        cx, cy = x + w / 2, y + h / 2
        if fill:
            out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (fmt(cx), fmt(cy), fmt(w / 2), fmt(h / 2), fill))
        d = ""
        for _ in range(passes):
            start = rough.rnd.random() * 0.6
            pts = []
            for i in range(18):
                a = start + i * 2 * math.pi / 18
                k = 1 + rough.j(r * 0.012)
                pts.append((cx + w / 2 * k * math.cos(a), cy + h / 2 * k * math.sin(a)))
            d += smooth(pts, True)
        out.append('<path %s d="%s"/>' % (sa, d))
    elif t in ("arrow", "line", "freedraw"):
        pts = [(x + p[0], y + p[1]) for p in e.get("points") or []]
        if len(pts) < 2:
            return ""
        if t == "freedraw":
            return '<path %s d="%s"/>' % (sa, smooth(pts, False))
        if e.get("roundness") and len(pts) > 2:
            d = "".join(rough.jitter(smooth(pts, False), r * 0.8) for _ in range(passes))
        else:
            d = rough.poly(pts, False, passes)
        out.append('<path %s d="%s"/>' % (sa, d))
        if t == "arrow":
            out.append(arrow_head(e.get("endArrowhead"), pts[-1], pts[-2], e, rough))
            out.append(arrow_head(e.get("startArrowhead"), pts[0], pts[1], e, rough))
    return "".join(out)


def bounds(els, by_id):
    xs, ys = [], []
    for e in els:
        if e["type"] == "text" and e.get("containerId") in by_id:
            continue
        if e.get("points"):
            xs += [e["x"] + p[0] for p in e["points"]]
            ys += [e["y"] + p[1] for p in e["points"]]
        else:
            xs += [e["x"], e["x"] + e.get("width", 0)]
            ys += [e["y"], e["y"] + e.get("height", 0)]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else (0, 0, 100, 100)


def arrow_mid(e):
    pts = e.get("points") or [[0, 0]]
    n = len(pts)
    if n % 2:
        m = pts[(n - 1) // 2]
    else:
        a, b = pts[n // 2 - 1], pts[n // 2]
        m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
    return e["x"] + m[0], e["y"] + m[1]


def to_svg(scene):
    els = [e for e in scene.get("elements", []) if not e.get("isDeleted")]
    by_id = {e["id"]: e for e in els}
    x0, y0, x1, y1 = bounds(els, by_id)
    pad = 16
    w, h = x1 - x0 + pad * 2, y1 - y0 + pad * 2
    bg = scene.get("appState", {}).get("viewBackgroundColor", "#ffffff")
    body = []
    for e in els:
        if e["type"] == "text" and e.get("containerId") in by_id:
            continue
        attrs = ""
        if e.get("opacity", 100) < 100:
            attrs += ' opacity="%s"' % (e["opacity"] / 100)
        if e.get("angle"):
            attrs += ' transform="rotate(%s %s %s)"' % (fmt(math.degrees(e["angle"])), fmt(e["x"] + e.get("width", 0) / 2),
                                                       fmt(e["y"] + e.get("height", 0) / 2))
        inner = svg_text(e, None) if e["type"] == "text" else shape_svg(e)
        for b in e.get("boundElements") or []:
            t = by_id.get(b.get("id"))
            if not t or t["type"] != "text" or t.get("containerId") != e["id"]:
                continue
            if e["type"] in ("arrow", "line"):
                mx, my = arrow_mid(e)
                lines = str(t.get("text", "")).count("\n") + 1
                th = lines * t.get("fontSize", 20) * t.get("lineHeight", 1.25)
                tw = t.get("width", 40)
                inner += '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (
                    fmt(mx - tw / 2 - 6), fmt(my - th / 2 - 2), fmt(tw + 12), fmt(th + 4), bg)
                inner += svg_text(dict(t, textAlign="center", verticalAlign="middle"), (mx - tw / 2, my - th / 2, tw, th))
            else:
                inner += svg_text(t, (e["x"], e["y"], e.get("width", 0), e.get("height", 0)))
        body.append("<g%s>%s</g>" % (attrs, inner))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s %s %s %s" width="%s" height="%s">\n'
            '<style>%s</style>\n<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>\n%s\n</svg>\n') % (
        fmt(x0 - pad), fmt(y0 - pad), fmt(w), fmt(h), fmt(w), fmt(h), font_css(),
        fmt(x0 - pad), fmt(y0 - pad), fmt(w), fmt(h), bg, "\n".join(body))


# ---------- main ----------

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv):
    if len(argv) < 3 or argv[1] not in ("new", "check", "svg"):
        print(__doc__)
        return 1
    cmd = argv[1]
    try:
        if cmd == "check":
            problems = check(load(argv[2]), Path(argv[2]).name)
            for p in problems:
                print("problem:", p)
            print("ok" if not problems else "%d problem(s)" % len(problems))
            return 2 if problems else 0
        if len(argv) < 4:
            print(__doc__)
            return 1
        if cmd == "new":
            warnings = []
            scene = build(load(argv[2]), warnings)
            problems = check(scene, Path(argv[3]).name)
            for w in warnings:
                print("warning:", w)
            Path(argv[3]).write_text(json.dumps(scene, ensure_ascii=False, indent=1), encoding="utf-8")
            print("wrote %s (%d elements)" % (argv[3], len(scene["elements"])))
        else:
            scene = load(argv[2])
            problems = check(scene, Path(argv[2]).name)
            Path(argv[3]).write_text(to_svg(scene), encoding="utf-8")
            print("wrote %s" % argv[3])
        for p in problems:
            print("problem:", p)
        return 2 if problems else 0
    except (OSError, ValueError, KeyError) as err:
        print("error: %s" % err, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
