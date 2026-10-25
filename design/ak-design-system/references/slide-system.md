# Slide System Details

Load only for an HTML deck. Reuse the project's brand template and token contract. The examples are illustrative; source all chart data and resolve current chart/runtime support. Token edits alone do not need this workflow.

## Slide System

Brand-compliant presentations using design tokens + Chart.js + contextual decision system.

### Source of Truth

| File | Purpose |
|------|---------|
| `docs/brand-guidelines.md` | Brand identity, voice, colors |
| generated design token JSON | Token definitions (primitive→semantic→component) |
| generated design token CSS | CSS variables (import in slides) |
| slide animation CSS (if the project has one) | CSS animation library |

### Slide Search

Search the CSVs in `data/` yourself: open the file and find rows whose `keywords` (or name/goal/emotion) columns match the request terms.

- Basic search: for "investor pitch", start with `data/slide-strategies.csv` (`strategy_name`, `keywords`, `goal`, `audience`).
- Domain-specific search: "problem agitation" in `data/slide-copy.csv`; "revenue growth" in `data/slide-charts.csv`.
- Contextual search (Premium System): for slide 2 of 9, take the strategy row's `emotion_arc` and `sparkline_beats` to find the emotion at that position, then look up `data/slide-layout-logic.csv` by `goal` + `emotion` and `data/slide-color-logic.csv` by `emotion`. For a closing CTA after a "frustration" slide, choose the contrasting emotion (hope) and look up the same files.

### Decision System CSVs

| File | Purpose |
|------|---------|
| `data/slide-strategies.csv` | 15 deck structures + emotion arcs + sparkline beats |
| `data/slide-layouts.csv` | 25 layouts + component variants + animations |
| `data/slide-layout-logic.csv` | Goal → Layout + break_pattern flag |
| `data/slide-typography.csv` | Content type → Typography scale |
| `data/slide-color-logic.csv` | Emotion → Color treatment |
| `data/slide-backgrounds.csv` | Slide type → Image category (Pexels/Unsplash) |
| `data/slide-copy.csv` | 25 copywriting formulas (PAS, AIDA, FAB) |
| `data/slide-charts.csv` | 25 chart types with Chart.js config |

### Contextual Decision Flow

```
1. Parse goal/context
        ↓
2. Search slide-strategies.csv → Get strategy + emotion beats
        ↓
3. For each slide:
   a. Query slide-layout-logic.csv → layout + break_pattern
   b. Query slide-typography.csv → type scale
   c. Query slide-color-logic.csv → color treatment
   d. Query slide-backgrounds.csv → image if needed
   e. Apply the layout's animation_class from slide-layouts.csv
        ↓
4. Generate HTML with design tokens
        ↓
5. Check token compliance by hand (see Token Compliance below)
```

### Pattern Breaking (Duarte Sparkline)

Premium decks alternate between emotions for engagement:
```
"What Is" (frustration) ↔ "What Could Be" (hope)
```

Place pattern breaks at about the 1/3 and 2/3 positions.

### Slide Requirements

For HTML slides using this template:
1. Import the generated design-token CSS - single source of truth
2. Use CSS variables: `var(--color-primary)`, `var(--slide-bg)`, etc.
3. Use the project's supported chart renderer; the Chart.js recipe below is an option.
4. Include navigation (keyboard arrows, click, progress bar)
5. Choose alignment for reading order and the existing brand template.
6. Match the deck purpose and use verified data; do not invent persuasive results.

### Chart.js Integration

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>

<canvas id="revenueChart"></canvas>
<script>
new Chart(document.getElementById('revenueChart'), {
    type: 'line',
    data: {
        labels: ['Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [{
            data: [5, 12, 28, 45],
            borderColor: '#FF6B6B',  // Use brand coral
            backgroundColor: 'rgba(255, 107, 107, 0.1)',
            fill: true,
            tension: 0.4
        }]
    }
});
</script>
```

### Token Compliance

```css
/* CORRECT - uses token */
background: var(--slide-bg);
color: var(--color-primary);
font-family: var(--typography-font-heading);

/* WRONG - hardcoded */
background: #0D0D0D;
color: #FF6B6B;
font-family: 'Space Grotesk';
```

### Reference Implementation

Use the project's existing deck/template when available; do not assume a historical sample artifact exists.

### Command

When the user asks for a deck (for example "10-slide investor pitch"), use the `ak-slides` skill with this system.
