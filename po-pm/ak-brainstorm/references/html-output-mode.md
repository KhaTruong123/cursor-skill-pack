## HTML Output Mode (`--html`)

When `--html` is present, capture the accepted brainstorm outcome as a
self-contained HTML brief the user can preview before delivery starts. The brief
augments the handoff; it never replaces the four contract fields passed to the
next workflow.

- Write `brainstorm.html` in the repository's configured report location.
  Self-contained: inline CSS and JavaScript, no build step, no network-required
  assets, safe to open directly from disk. Keep it accessible, responsive, and
  reduced-motion friendly.
- Include the contract fields, including Trade-offs and Better approaches when present, the compared approaches with trade-offs, the
  recommendation and its rationale, and any unresolved risks or questions.
- **Implementation workflow diagram (required):** render at least one inline
  diagram (HTML/CSS/SVG) that visualizes what the chosen direction will build
  and how its steps or components connect — the delivery flow, not only the
  decision tree.
- **UI/UX mockups with annotations (required when the topic touches UI/UX):**
  embed annotated mockups of the proposed interface directly in the HTML so the
  user previews intended UI before planning. Derive layout, color, type,
  spacing, and component states from the project design guidelines
  (`docs/design-guidelines.md` when present, otherwise a restrained built-in
  editorial contract). Add callouts tying each element to design tokens,
  interaction states, and the acceptance evidence it satisfies.
- Use the `ak-frontend-design` skill first for layout, tokens, responsive
  shell, and design critique.
- Draw the implementation workflow diagram as clean semantic inline SVG/CSS
  with `<title>/<desc>`.
