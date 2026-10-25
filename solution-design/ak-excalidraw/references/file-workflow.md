# File-Based Workflow

Write `.excalidraw` JSON files by hand. No server, no install, no rendering script.
The user opens the file at https://excalidraw.com (File > Open) or in the Excalidraw
VS Code/Cursor extension.

---

## Workflow

### Step 1: Design (see SKILL.md + design-methodology.md)
Assess depth, map concepts to patterns, plan layout.

### Step 2: Generate JSON

Create `.excalidraw` file with this structure:
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [...],
  "appState": {
    "viewBackgroundColor": "#ffffff",
    "gridSize": 20
  },
  "files": {}
}
```

For element JSON templates, see `element-templates.md`.
For JSON schema details, see `json-schema.md`.
For colors, see `color-palette.md`.

### Step 3: Large Diagrams — Section-by-Section

**Critical**: Build JSON one section at a time for large diagrams.
See `design-methodology.md` -> "Large Diagram Strategy".

1. Create base file with wrapper + first section
2. Add one section per edit
3. Use descriptive IDs: `"trigger_rect"`, `"arrow_fan_left"`
4. Namespace seeds by section (100xxx, 200xxx, etc.)
5. Update cross-section bindings as you go

### Step 4: Check the Geometry

You cannot render the file, so read the JSON back and check it as numbers:

1. **Vision check**: Does the element layout match the planned design?
2. **Overlap check**: Compare each shape's `x`, `y`, `width`, `height`; no two shapes
   overlap unless one is a zone that should wrap the other.
3. **Text fit**: Estimate label width (about 0.6 × fontSize per character for
   monospace); widen the box if the text does not fit.
4. **Bindings**: Every arrow's `startBinding`/`endBinding` points to an existing ID, and
   the bound shape lists the arrow in its `boundElements`.
5. **Fix**: Edit JSON to address issues, then check again (typically 2-4 iterations).

### Step 5: Hand Off and Export

Tell the user the file path and how to open it. If a visual check matters, ask them to
share a screenshot and fix what it shows. For PNG/SVG, the user exports from Excalidraw
(Menu > Export image).

### When to Stop
- Diagram layout matches conceptual design
- No clipped, overlapping, or unreadable text
- Arrows route cleanly to correct elements
- Consistent spacing and balanced composition

---

## Text Rules

The JSON `text` property contains ONLY readable words:
```json
{
  "id": "myElement1",
  "text": "Start",
  "originalText": "Start"
}
```

Settings: `fontSize: 16`, `fontFamily: 3`, `textAlign: "center"`, `verticalAlign: "middle"`

---

## Technical Constraints

- `fontFamily: 3` (monospace) always
- `opacity: 100` for all elements
- `roughness: 0` for modern (unless hand-drawn requested)
- `strokeWidth: 2` standard
- For arrow curves: use 3+ points in `points` array
- Rectangle rounded corners: `"roundness": {"type": 3}`
