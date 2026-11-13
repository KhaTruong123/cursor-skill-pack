---
name: excalidraw-diagram
description: "Draw hand-drawn style diagrams as .excalidraw files that open and stay editable in Excalidraw (excalidraw.com, File, Open), and show the same diagram inside an HTML page with no network. Use for flows, who-talks-to-whom, layers, before/after, step sequences and option comparisons, and when the user says: vẽ diagram, vẽ sơ đồ, excalidraw, whiteboard, hand-drawn diagram, minh họa, sơ đồ vẽ tay. Never use Mermaid for these."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT for the skill text, the scripts and the diagram renderer. The embedded Patrick Hand font is by Patrick Wagesreiter under the SIL Open Font License 1.1 (see `assets/patrick-hand-OFL.txt`). Excalidraw is a separate MIT project; this skill only writes its open file format. Details: `LICENSE-NOTICE.md` at the repo root.

# excalidraw-diagram

The `.excalidraw` file is the source. The HTML page shows a copy of it, drawn by a small offline script with a hand-drawn look. The user can open the file in Excalidraw, edit it, save it, and you copy it back into the page.

Format details and copy-paste element templates: `references/excalidraw-format.md`. A finished example that is known to open in Excalidraw: `assets/example-flow.excalidraw`.

## When a diagram earns its place

Draw when a reader would otherwise rebuild a mechanism from prose: something moving between parties, which layer belongs to whom, what changes between two options, who does which step in what order. One figure makes one point. Usually 1 to 3 per page, right under the paragraph they explain. A table beats a diagram for a grid of facts. Never add a fact to the picture that the page does not state.

## Steps

1. **Plan on paper first.** List the boxes (max about 8), the arrows and what each arrow carries. Pick the layout: left to right for a flow, top to bottom for layers or steps, two rows when it would be wider than 760px.
2. **Write `name.excalidraw`** next to the page. Keep the whole drawing at most about 760px wide so text is not shrunk in the page. Two ways:
   - With Python (`python3 --version` works): write a short spec (boxes, arrows, notes, see `assets/example-spec.json`), then run `python3 -I <this skill folder>/scripts/excalidraw-tool.py new spec.json name.excalidraw`. It computes arrow end points, bindings and label sizes, and warns when an arrow is too short for its label. Delete the spec afterwards unless the user wants it.
   - Without Python: write the JSON yourself, following `references/excalidraw-format.md`.
   Either way, check it: `python3 -I <this skill folder>/scripts/excalidraw-tool.py check name.excalidraw` (without Python, go through the self-check list at the end of the reference file).
3. **Put it in the page** where the figure belongs:
   ```html
   <figure class="xd" aria-label="One sentence saying what the figure shows">
     <div class="xd-canvas"></div>
     <script type="application/json" class="xd-scene" data-src="name.excalidraw">{}</script>
     <figcaption>One sentence: the claim this figure makes.</figcaption>
   </figure>
   ```
4. **Copy the file into the page and add the drawing kit.**
   - With Python (`python3 --version` works): `python3 -I <this skill folder>/scripts/sync-excalidraw-into-html.py page.html`. It fills every `xd-scene` from its `data-src` file, adds or refreshes the kit block before `</body>`, and prints problems (bad JSON, duplicate ids, text pointing to a missing container).
   - Without Python: paste the JSON of the file, minified, between the `<script ...>` and `</script>` tags (replace every `</` inside it with `<\/`). Then copy the full content of `assets/excalidraw-embed-snippet.html` unchanged and paste it right before `</body>`, once per page. If a `<!-- xd-kit:start -->` block exists, replace it instead of adding a second one.
5. **Check.** Open the page in a browser. Boxes, arrows and labels must not overlap, no text may stick out of its box, and the link "Tải name.excalidraw để sửa trong Excalidraw" appears under the figure. Fix coordinates in the `.excalidraw` file, then repeat step 4.
6. **SVG file, only when the user asks** for an image to paste into slides, Confluence or a document: `python3 -I <this skill folder>/scripts/excalidraw-tool.py svg name.excalidraw name.svg`. The SVG embeds the font and opens offline. Without Python, tell the user to open the page and use the browser, or Excalidraw's own Export image.
7. **Tell the user** they can edit it: excalidraw.com, menu, Open, pick the file. After they save it back ("Save to disk", overwrite), repeat step 4 when they ask to sync.

## Drawing rules

- Labels 1 to 4 words, 2 lines at most inside a box. Sentences go in the figcaption, not in the drawing.
- Label every arrow that is not obvious with what moves ("file", "API call", "payment"). Solid arrow = main flow. Dashed = optional, parallel or "comes back later".
- Color has a fixed meaning, max three colors per figure:
  - green `#2f9e44` on `#b2f2bb`: ours, the thing this page is about
  - blue `#1971c2` on `#a5d8ff`: a partner or a tool that already exists
  - yellow `#f08c00` on `#ffec99`: optional, a standard, a shared rule
  - red `#e03131` on `#ffc9c9`: a risk, a gap, the one thing that changes
  - black `#1e1e1e` outline, no fill: an outside party
  - grey `#868e96` free text: side notes
- Font: `fontFamily: 5` (Excalidraw's hand font) for everything. The page draws it with the embedded Patrick Hand font, which has Vietnamese.
- Sizes: box text 20px, arrow labels 16px, notes 16px. Box at least `chars × 11 + 30` px wide for 20px text. Gaps between boxes 60 to 80px when the arrow has no label, 110px or more with a label.
- Same language as the page. No em-dash or en-dash in labels.

## Limits to tell the user about

- The page drawing is close to Excalidraw's look, not pixel-identical. Excalidraw is the source of truth for editing.
- Images pasted into Excalidraw are not shown in the page (only a frame). Keep diagrams to shapes, arrows and text.
