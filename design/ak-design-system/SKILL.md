---
name: ak-design-system
description: Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design tokens, systematic design, brand-compliant presentations.
user-invocable: true
when_to_use: "Invoke to define design tokens, component specs, or slide styling."
category: design
keywords: [design-tokens, components, specs, slides, system]
argument-hint: "[component or token]"
license: MIT
metadata:
  author: agentkit
  version: "1.0.1"
---

> **Source:** AgentKit (agentkit.best). **Author:** AgentKit. **License:** Proprietary, personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# Design System

Token architecture, component specifications, systematic design, slide generation.

## When to Use

- Design token creation
- Component state definitions
- CSS variable systems
- Spacing/typography scales
- Design-to-code handoff
- Tailwind theme configuration
- **Slide/presentation generation**

## Route the Request

For token work, inspect the existing token schema and generator, change only requested values, and verify references/themes. For component work, load component specs and states. For a deck, resolve HTML versus PPTX first and use the `ak-slides` skill (or a PPTX skill, if one is installed); load slide recipes only when needed. Preserve the project's established brand/template rather than creating a new system.

## Token Architecture

Load: `references/token-architecture.md`

### Three-Layer Structure

```
Primitive (raw values)
       ↓
Semantic (purpose aliases)
       ↓
Component (component-specific)
```

**Example:**
```css
/* Primitive */
--color-blue-600: #2563EB;

/* Semantic */
--color-primary: var(--color-blue-600);

/* Component */
--button-bg: var(--color-primary);
```

## Quick Start

**Generate tokens:** copy `templates/design-tokens-starter.json` into the project as `tokens.json`, change only the requested values, then write `tokens.css` by hand. Each JSON leaf becomes one CSS variable named by its path (for example `primitive.color.blue.600` becomes `--color-blue-600`). Keep `{...}` references as `var(--...)` so semantic and component tokens point at the layer below. Put the variables in `:root`, and theme overrides (for example dark mode) in their own selector.

**Validate usage:** search the source files (for example `src/`) for hardcoded values that should be tokens: hex colors (`#[0-9a-fA-F]{3,8}`), `rgb(`/`hsl(` literals, and raw `px` spacing or font sizes in component styles. Report each hit with file and line and the token that should replace it. Token definition files themselves are exempt.

## References

| Topic | File |
|-------|------|
| Token Architecture | `references/token-architecture.md` |
| Primitive Tokens | `references/primitive-tokens.md` |
| Semantic Tokens | `references/semantic-tokens.md` |
| Component Tokens | `references/component-tokens.md` |
| Component Specs | `references/component-specs.md` |
| States & Variants | `references/states-and-variants.md` |
| Tailwind Integration | `references/tailwind-integration.md` |

## Component Spec Pattern

| Property | Default | Hover | Active | Disabled |
|----------|---------|-------|--------|----------|
| Background | primary | primary-dark | primary-darker | muted |
| Text | white | white | white | muted-fg |
| Border | none | none | none | muted-border |
| Shadow | sm | md | none | none |

## Templates

| Template | Purpose |
|----------|---------|
| `design-tokens-starter.json` | Starter JSON with three-layer structure |

## Integration

**With brand:** Extract primitives from brand colors/typography (a brand skill, if one is installed)
**With UI styling:** Component tokens → Tailwind config (see `references/tailwind-integration.md`)

**Related skills:** `ak-ui-ux-pro-max`, `ak-frontend-design`, `ak-slides`

For HTML deck creation only, load `references/slide-system.md`; token/component changes do not need the slide system.

## Best Practices

1. Never use raw hex in components - always reference tokens
2. Semantic layer enables theme switching (light/dark)
3. Component tokens enable per-component customization
4. Use HSL format for opacity control
5. Document every token's purpose
6. HTML slides should reuse the project's valid tokens; presentation exports use their format's equivalent theme contract.
