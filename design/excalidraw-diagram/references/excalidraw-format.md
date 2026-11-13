# .excalidraw file format (what to write)

A `.excalidraw` file is plain JSON. Excalidraw fills in any missing optional field when it opens the file, but write the fields below so the file also draws correctly in the page.

## File wrapper

```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [ ... ],
  "appState": { "viewBackgroundColor": "#ffffff", "gridSize": 20 },
  "files": {}
}
```

## Fields every element has

```json
{
  "id": "short-unique-id", "type": "rectangle",
  "x": 0, "y": 0, "width": 200, "height": 90, "angle": 0,
  "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 1, "opacity": 100,
  "groupIds": [], "frameId": null, "roundness": null,
  "seed": 1001, "version": 1, "versionNonce": 1002, "isDeleted": false,
  "boundElements": [], "updated": 1, "link": null, "locked": false
}
```

- `type`: `rectangle`, `ellipse`, `diamond`, `arrow`, `line`, `text`.
- `x`, `y` = top-left corner in pixels. y grows downward.
- `roughness`: 1 = hand-drawn (default here), 0 = clean, 2 = very rough.
- `seed`: any different integer per element. It fixes the wobble so the drawing does not change on every load.
- `roundness`: `{"type": 3}` for rounded rectangles, `{"type": 2}` for diamonds and curved arrows, `null` for ellipses and text.
- `fillStyle`: `solid` (recommended), `hachure`, `cross-hatch`.
- `strokeStyle`: `solid`, `dashed`, `dotted`.
- ids must be unique in the file.

## Box with a label inside (shape + bound text)

The label is a separate `text` element. The shape lists it in `boundElements`, the text points back with `containerId`.

```json
{ "id": "api", "type": "rectangle", "x": 300, "y": 0, "width": 200, "height": 90,
  "strokeColor": "#1971c2", "backgroundColor": "#a5d8ff", "fillStyle": "solid",
  "roundness": {"type": 3}, "seed": 2001,
  "boundElements": [ {"type": "text", "id": "api-t"} ], "...": "other common fields" },
{ "id": "api-t", "type": "text", "x": 310, "y": 20, "width": 180, "height": 50,
  "text": "Payment\nAPI", "originalText": "Payment\nAPI",
  "fontSize": 20, "fontFamily": 5, "lineHeight": 1.25,
  "textAlign": "center", "verticalAlign": "middle",
  "containerId": "api", "autoResize": true, "strokeColor": "#1e1e1e", "seed": 2002, "...": "other common fields" }
```

- Text height = lines × fontSize × 1.25. Put the text box inside the shape with 10px side padding, vertically centered.
- Use `\n` for a line break. `text` and `originalText` hold the same string.

## Free text (notes, titles)

Same as above with `"containerId": null`, `"textAlign": "left"`, `"verticalAlign": "top"`. Grey `#868e96` for side notes. Width about `longest line chars × 9` at 16px.

## Arrow between two boxes

```json
{ "id": "a1", "type": "arrow", "x": 206, "y": 45, "width": 98, "height": 0,
  "points": [[0, 0], [98, 0]],
  "startBinding": {"elementId": "left-box", "focus": 0, "gap": 6},
  "endBinding": {"elementId": "right-box", "focus": 0, "gap": 6},
  "startArrowhead": null, "endArrowhead": "arrow",
  "roundness": {"type": 2}, "elbowed": false, "lastCommittedPoint": null, "seed": 3001,
  "boundElements": [], "...": "other common fields" }
```

- `x`, `y` = the start point. `points` are relative to it; the first is always `[0, 0]`.
- `width` / `height` = size of the box around all points (absolute values).
- Start about 6px outside the source box edge and end about 6px outside the target box edge.
- Add `{"type": "arrow", "id": "a1"}` to `boundElements` of BOTH boxes. This is what makes the arrow follow when the user drags a box in Excalidraw.
- When Excalidraw saves the file it rewrites bindings as `{"mode": "orbit", "elementId": "...", "fixedPoint": [x, y]}` and adds fields such as `index` and `created`. Both forms open fine and the page draws both. Write the simple `focus` / `gap` form above; keep whatever Excalidraw wrote when you edit a file it saved.
- Arrowheads: `"arrow"`, `"triangle"`, `"bar"`, `"dot"`, or `null`.
- A bend: add a middle point, e.g. `[[0,0],[0,80],[150,80]]`.

## Label on an arrow

A `text` element with `"containerId": "a1"`, 16px, centered, and `{"type": "text", "id": "a1-t"}` in the arrow's `boundElements`. Excalidraw and the page both place it at the middle of the arrow. Leave room: arrows with a label need 110px or more of length.

## Layout grid that works

- Row of boxes: same `y`, same `height` (90), widths 180 to 230, gaps 60 to 80px (no label) or 110+ (label).
- Second row: `y` = first row `y` + 250.
- Total width at most about 760px. Wider drawings get shrunk in the page.

## Self-check before saving

- Every `containerId` points to an element that exists, and that element lists the text in `boundElements`.
- Every arrow binding points to an existing shape, and the shape lists the arrow.
- No two boxes overlap. Labels fit their boxes (`chars × 11 + 30` px at 20px).
- The file parses as JSON (no trailing commas, no comments).
