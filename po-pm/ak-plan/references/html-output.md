# HTML Plan Output Contract (`--html`)

When `--html` is passed, `plan.html` is the primary, authoritative user-facing plan artifact produced after validation and red-team gates.

## Composition

1. **Use the `ak-frontend-design` skill first** for page layout architecture, typography hierarchy, tokens, responsive shell, modal styling, and accessibility.
2. **Diagrams**: Draw architecture, sequence, and implementation workflow diagrams by hand as clean semantic inline SVG/CSS with `<title>` and `<desc>`.

## Artifact Rules

- **Location**: Write `plan.html` in the active plan directory (`plans/<slug>/plan.html`).
- **Self-contained**: Inline CSS and JavaScript, 0 build steps, 0 network-required assets. Safe to open directly via `file://`.
- **Companion `plan.md`**: Keep `plan.md` as a concise metadata index for GitHub and implementation-handoff compatibility; do not duplicate the full plan body.
- **Embedded Visuals**: Embed any generated illustrations as data URIs.

## Required Sections & Features

1. **Header & Roadmap**: Plan title, status, metadata, and overview roadmap.
2. **Visible Phase Outlines**: Every phase shows title, priority, status, dependencies, objective, 3–6 key bullets, touched files, success criteria, and validation gates.
3. **Phase Detail Modals**: Clicking a phase opens an accessible modal displaying the complete phase details with rendered markdown, code blocks, and checkboxes.
4. **Implementation Workflow Diagram**: At least one visual diagram (architecture, sequence, or workflow) rendered inline as SVG/CSS.
5. **Annotated UI/UX Mockups**: When the plan touches UI/UX, embed annotated visual mockups tied to design tokens and interaction states.
6. **Open Questions & Citations**: Visible URL citations for external docs and GitHub issues; clear list of unresolved questions (or "None").

## Design Direction

Use editorial magazine styling: warm paper `#faf7f2`, paper panels `#f0ebe1`, ink `#0a0a0a`, muted `#6b6258`, accent red `#b8232c`, serif headings, monospace labels, and hairline dividers.
