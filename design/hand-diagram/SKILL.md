---
name: hand-diagram
description: "Draw hand-drawn style diagrams as plain inline SVG inside an HTML page: soft colored boxes, labeled arrows, the Patrick Hand font embedded so it works with no network, light and dark mode. Six ready patterns: flow, layer stack, before/after, swimlane, two doors into one thing, cases into one rule. Use for any diagram in an HTML page, and when the user says: vẽ diagram, thêm sơ đồ, vẽ tay, minh họa, hand-drawn diagram, before/after diagram, swimlane. Use excalidraw-diagram instead only when the user wants to edit the drawing in Excalidraw."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT for the skill text, the kit and the scripts. The embedded Patrick Hand font is by Patrick Wagesreiter under the SIL Open Font License 1.1 (see `assets/patrick-hand-OFL.txt`). Details: `LICENSE-NOTICE.md` at the repo root.

# hand-diagram

Inline SVG that looks sketched in a notebook. You write the SVG yourself by copying a pattern and changing the labels and coordinates. Nothing draws it at runtime: no script, no CDN, no Mermaid, no Excalidraw. The browser shows the SVG as it is.

Files in this skill:
- `assets/hand-diagram-kit.html`: the kit (font, colors, arrow heads). Goes once into each page.
- `assets/hand-diagram-patterns.html`: six finished figures to copy.
- `scripts/inject-hand-diagram-kit.py`: pastes the kit into a page.
- `scripts/check-hand-diagram.py`: finds text that spills out of a box, overlapping text and rule breaks, with no browser.

## When a diagram earns its place

Draw when a reader would otherwise have to rebuild a mechanism from prose: something moving between parties, which layer belongs to whom, what changes between two options, who does which step in what order. If one sentence says it, write the sentence. One figure makes one point. Usually 1 to 3 per page, right under the paragraph they explain.

Never add a fact to make a diagram work. Every box, label and number must already be in the page or its source. A table beats a diagram for a grid of facts.

## Steps

1. **Add the kit once per page.**
   - With Python (`python3 --version` works): `python3 -I <this skill folder>/scripts/inject-hand-diagram-kit.py page.html`. Running it again refreshes the kit, it never adds a second copy.
   - Without Python: copy the whole content of `assets/hand-diagram-kit.html` unchanged and paste it right after the page's first `</style>`. If a `<!-- hand-diagram-kit:start -->` block is already there, do nothing.
2. **Pick the closest pattern** in `assets/hand-diagram-patterns.html` and copy its whole `<figure class="hd">...</figure>`:
   - P1 flow, left to right: what passes through whom.
   - P2 layer stack: which layer is ours, which already exists.
   - P3 two paths: before/after or today/proposed, the changed box outlined in red.
   - P4 swimlane: numbered steps across 2 to 4 parties, about 8 steps at most.
   - P5 two doors, one room: two ways into the same thing.
   - P6 cases into one rule: parallel cases feeding one shared conclusion.
3. **Rewrite labels and coordinates.** Keep `role="img"`, an `aria-label` and a one-sentence `<figcaption>` that states the claim. Delete every example label you did not replace.
4. **Check.**
   - With Python: `python3 -I <this skill folder>/scripts/check-hand-diagram.py page.html`. Fix every line it prints, then run it again until it prints `clean`. It measures text with the real widths of the embedded font, so it matches the browser within 1 to 3 px.
   - Without Python: for each text inside a box, count characters. At 16px a character is about 7px wide, at 13.5px about 6px. Text width plus 24px must fit inside the box width. Check that no two text lines are closer than 20px vertically when they share x.
5. **Look at it.** Ask the user to open the page in the browser, or open it yourself if you can. Light and dark mode both work through the kit classes.

## Drawing rules

- viewBox width 860. Height fits the content. The kit gives the SVG `min-width:600px`, so on a phone the figure scrolls sideways inside its frame and text stays readable.
- Grid: boxes share top edges and centre lines. Gaps of 60 to 80px between boxes in a row so arrow labels fit.
- Line spacing: 21px between two `hd-small` lines, 22px between a 16px line and the line under it.
- Text sizes: plain 16px for box names, `hd-small` 13.5px for a second line, `hd-note` 14px muted for side remarks, `hd-mono` for keys and field names, `hd-title` 18px for a row heading.
- Labels are 1 to 4 words. A sentence goes in the figcaption or an `hd-note` line, never inside a box.
- Label every arrow that is not obvious with what moves: `file`, `API call`, `payout order`. Solid arrow (`hd-line` with `marker-end="url(#hd-ar)"`) = the main flow. Dashed (`hd-dash`) = a parallel or optional path, or a lane line. Red arrow: `hd-line-red` with `url(#hd-ar-red)`.
- Color has the same meaning on every page, at most three colors per figure:
  - `hd-green`: ours, the thing this page is about
  - `hd-blue`: a partner, or something that already exists
  - `hd-yellow`: a standard, an optional step, a shared rule
  - `hd-red`: a risk, a gap, or the one thing that changes
  - plain `hd-box`: an outside party
- Same language as the page. No em-dash or en-dash anywhere. Arrows go in the drawing, not in prose.
- Only `rect`, `text`, `path` and `line` with plain `x`/`y`. No `transform`, no `<tspan>`, no `<script>`, `<style>` or `<foreignObject>` inside the SVG. No hex colors in the SVG: use the kit classes so dark mode works.

## With other skills

- `html-page-style` makes the page, `html-toc-nav` adds the table of contents, this skill draws the figures. They live side by side on one page.
- `excalidraw-diagram` is the other choice: use it only when the user wants to open and edit the drawing in Excalidraw.
