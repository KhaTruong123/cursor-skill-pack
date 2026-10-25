---
name: ak-ui-ux-pro-max
description: "UI/UX design intelligence for web and mobile: style selection, color systems, typography, layout, accessibility, interaction states, responsive behavior, forms, charts, design systems, and code review across React, Next.js, Vue, Svelte, SwiftUI, React Native, Flutter, Tailwind, shadcn/ui, and HTML/CSS."
user-invocable: true
when_to_use: "Invoke for UX strategy, design systems, accessibility, or a UI/UX guideline review of existing interface code."
category: design
keywords: [ui-ux, styles, palettes, fonts, ui-review, accessibility, ux-audit]
argument-hint: "[component|page|design-system] [--style <style>] [--framework <fw>]"
metadata:
  author: agentkit
  version: "1.2.1"
---

> **Source:** AgentKit (agentkit.best). **Author:** AgentKit. **License:** Proprietary, personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# UI/UX Pro Max - Design Intelligence

Comprehensive design guide for web and mobile applications. Contains 50+ styles, 161 color palettes, 57 font pairings, 161 product types with reasoning rules, 99 UX guidelines, and 25 chart types across 10 technology stacks. Searchable database with priority-based recommendations.

## When to Apply

This Skill should be used when the task involves **UI structure, visual design decisions, interaction patterns, or user experience quality control**.

### Must Use

This Skill must be invoked in the following situations:

- Designing new pages (Landing Page, Dashboard, Admin, SaaS, Mobile App)
- Creating or refactoring UI components (buttons, modals, forms, tables, charts, etc.)
- Choosing color schemes, typography systems, spacing standards, or layout systems
- Reviewing UI code for user experience, accessibility, or visual consistency
- Implementing navigation structures, animations, or responsive behavior
- Making product-level design decisions (style, information hierarchy, brand expression)
- Improving perceived quality, clarity, or usability of interfaces

### Recommended

This Skill is recommended in the following situations:

- UI looks "not professional enough" but the reason is unclear
- Receiving feedback on usability or experience
- Pre-launch UI quality optimization
- Aligning cross-platform design (Web / iOS / Android)
- Building design systems or reusable component libraries

### Skip

This Skill is not needed in the following situations:

- Pure backend logic development
- Only involving API or database design
- Performance optimization unrelated to the interface
- Infrastructure or DevOps work
- Non-visual scripts or automation tasks

**Decision criteria**: If the task will change how a feature **looks, feels, moves, or is interacted with**, this Skill should be used.

## Rule Categories by Priority

*Follow priority 1→10 to decide which rule category to focus on first; open the matching domain CSV (see Search Reference) to look up details when needed.*

| Priority | Category | Impact | Domain | Key Checks (Must Have) | Anti-Patterns (Avoid) |
|----------|----------|--------|--------|------------------------|------------------------|
| 1 | Accessibility | CRITICAL | `ux` | Contrast 4.5:1, Alt text, Keyboard nav, Aria-labels | Removing focus rings, Icon-only buttons without labels |
| 2 | Touch & Interaction | CRITICAL | `ux` | Min size 44×44px, 8px+ spacing, Loading feedback | Reliance on hover only, Instant state changes (0ms) |
| 3 | Performance | HIGH | `ux` | WebP/AVIF, Lazy loading, Reserve space (CLS &lt; 0.1) | Layout thrashing, Cumulative Layout Shift |
| 4 | Style Selection | HIGH | `style`, `product` | Match product type, Consistency, SVG icons (no emoji) | Mixing flat & skeuomorphic randomly, Emoji as icons |
| 5 | Layout & Responsive | HIGH | `ux` | Mobile-first breakpoints, Viewport meta, No horizontal scroll | Horizontal scroll, Fixed px container widths, Disable zoom |
| 6 | Typography & Color | MEDIUM | `typography`, `color` | Base 16px, Line-height 1.5, Semantic color tokens | Text &lt; 12px body, Gray-on-gray, Raw hex in components |
| 7 | Animation | MEDIUM | `ux` | Duration 150–300ms, Motion conveys meaning, Spatial continuity | Decorative-only animation, Animating width/height, No reduced-motion |
| 8 | Forms & Feedback | MEDIUM | `ux` | Visible labels, Error near field, Helper text, Progressive disclosure | Placeholder-only label, Errors only at top, Overwhelm upfront |
| 9 | Navigation Patterns | HIGH | `ux` | Predictable back, Bottom nav ≤5, Deep linking | Overloaded nav, Broken back behavior, No deep links |
| 10 | Charts & Data | LOW | `chart` | Legends, Tooltips, Accessible colors | Relying on color alone to convey meaning |

## Quick Reference

The table above is the index; the rules themselves — all ten categories, each
rule id with its one-line requirement — are in
`references/quick-reference-rules.md`, whose headings are the §1–§10 this skill
cites elsewhere. Load it to review an existing UI, fix a UI bug, or run the
pre-delivery sweep.

## How to Use This Skill

Use this skill when the user requests any of the following:

| Scenario | Trigger Examples | Start From |
|----------|-----------------|------------|
| **New project / page** | "Build a landing page", "Build a dashboard" | Step 1 → Step 2 (design system) |
| **New component** | "Create a pricing card", "Add a modal" | Step 3 (domain lookup: style, ux) |
| **Choose style / color / font** | "What style fits a fintech app?", "Recommend a color palette" | Step 2 (design system) |
| **Review existing UI** | "Review this page for UX issues", "Check accessibility", "check my site against best practices" | Quick Reference checklist above, plus `references/web-interface-guidelines-review.md` for the external Web Interface Guidelines pass |
| **Fix a UI bug** | "Button hover is broken", "Layout shifts on load" | Quick Reference → relevant section |
| **Improve / optimize** | "Make this faster", "Improve mobile experience" | Step 3 (domain lookup: ux, react) |
| **Implement dark mode** | "Add dark mode support" | Step 3 (domain: style "dark mode") |
| **Add charts / data viz** | "Add an analytics dashboard chart" | Step 3 (domain: chart) |
| **Stack best practices** | "React performance tips"、"SwiftUI navigation" | Step 4 (stack lookup) |

Follow this workflow:

### Step 1: Analyze User Requirements

Extract key information from user request:
- **Product type**: Entertainment (social, video, music, gaming), Tool (scanner, editor, converter), Productivity (task manager, notes, calendar), or hybrid
- **Target audience**: C-end consumer users; consider age group, usage context (commute, leisure, work)
- **Style keywords**: playful, vibrant, minimal, dark mode, content-first, immersive, etc.
- **Stack**: resolve from the user request, package manifests and existing components

### Step 2: Build a design system when the route calls for it

Build a design system for new design decisions or when no existing system applies. All data lives in CSV files under `data/` in this skill folder. Search them yourself: open the file, find rows whose keyword or name columns match the request terms (product type, industry, tone), and read the full matching rows.

1. **Product match** — open `data/products.csv` and find the rows whose `Product Type` or `Keywords` match. Note `Primary Style Recommendation`, `Secondary Styles`, `Landing Page Pattern`, `Dashboard Style`, `Color Palette Focus` and `Key Considerations`.
2. **Reasoning rules** — open `data/ui-reasoning.csv` and find the row whose `UI_Category` matches the product. Apply `Recommended_Pattern`, `Style_Priority`, `Color_Mood`, `Typography_Mood`, `Key_Effects`, the conditional `Decision_Rules` (JSON like `{"if_data_heavy": "add-glassmorphism"}`) and `Anti_Patterns`.
3. **Style** — open `data/styles.csv` and find rows whose `Style Category` or `Keywords` match the chosen style priority. Use `Effects & Animation`, `Best For`, `Do Not Use For`, light/dark support, `Accessibility`, `Implementation Checklist` and `Design System Variables`.
4. **Colors** — open `data/colors.csv` and find the row whose `Product Type` matches. It gives semantic tokens (`Primary`, `On Primary`, `Secondary`, `Accent`, `Background`, `Foreground`, `Card`, `Muted`, `Border`, `Destructive`, `Ring`) plus `Notes`.
5. **Landing pattern** (pages only) — open `data/landing.csv` and find the row whose `Pattern Name` or `Keywords` match the landing pattern from step 1: `Section Order`, `Primary CTA Placement`, `Color Strategy`, `Conversion Optimization`.
6. **Typography** — open `data/typography.csv` and find rows whose `Mood/Style Keywords` or `Best For` match the typography mood. Use `Heading Font`, `Body Font`, `Google Fonts URL`, `CSS Import` and `Tailwind Config`.

Combine the results into one design system: pattern, style, colors, typography, effects, and the anti-patterns to avoid. When several rows match, prefer the one that fits the most request terms and say which rows you used.

**Example:** for "beauty spa wellness service" (project "Serenity Spa"), match the beauty/spa/wellness rows in `products.csv`, `ui-reasoning.csv` and `colors.csv`, then the style, landing and typography rows they point to.

### Step 2b: Persist Design System (Master + Overrides Pattern)

To keep the design system for **hierarchical retrieval across sessions**, write it to files in the project:

- `design-system/MASTER.md` — Global Source of Truth with all design rules
- `design-system/pages/` — Folder for page-specific overrides

**With page-specific override** (for example a "dashboard" page), also write:
- `design-system/pages/dashboard.md` — Page-specific deviations from Master

**How hierarchical retrieval works:**
1. When building a specific page (e.g., "Checkout"), first check `design-system/pages/checkout.md`
2. If the page file exists, its rules **override** the Master file
3. If not, use `design-system/MASTER.md` exclusively

**Context-aware retrieval prompt:**
```
I am building the [Page Name] page. Please read design-system/MASTER.md.
Also check if design-system/pages/[page-name].md exists.
If the page file exists, prioritize its rules.
If not, use the Master rules exclusively.
Now, generate the code...
```

### Step 3: Supplement with Detailed Lookups (as needed)

Look up a single domain directly for targeted work; a full design system is not a prerequisite. Open the domain's CSV (see Search Reference), search its keyword columns for the request terms, and read the top few matching rows (about 3 unless the user wants more).

**When to use detailed lookups:**

| Need | Domain | Example keywords |
|------|--------|---------|
| Product type patterns | `product` | "entertainment social" |
| More style options | `style` | "glassmorphism dark" |
| Color palettes | `color` | "entertainment vibrant" |
| Font pairings | `typography` | "playful modern" |
| Chart recommendations | `chart` | "real-time dashboard" |
| UX best practices | `ux` | "animation accessibility" |
| Alternative fonts | `typography` | "elegant luxury" |
| Individual Google Fonts | `google-fonts` | "sans serif popular variable" |
| Landing structure | `landing` | "hero social-proof" |
| React Native perf | `react` | "rerender memo list" |
| App interface a11y | `web` | "accessibilityLabel touch safe-areas" |
| AI prompt / CSS keywords | `prompt` | "minimalism" |

### Step 4: Stack guidelines

Use the stack file that matches the project's stack. The only stack file shipped is `data/stacks/react-native.csv` (columns `Category`, `Guideline`, `Description`, `Do`, `Don't`, `Code Good`, `Code Bad`, `Severity`, `Docs URL`). For a React Native project, search its `Category`, `Guideline` and `Description` columns for keywords such as "list performance navigation". For other stacks, keep the existing framework and use the general domains.

## Search Reference

### Available Domains

| Domain | CSV file | Search these columns | Example Keywords |
|--------|----------|----------------------|------------------|
| `product` | `data/products.csv` | Product Type, Keywords | SaaS, e-commerce, portfolio, healthcare, beauty, service |
| `style` | `data/styles.csv` | Style Category, Keywords, Best For | glassmorphism, minimalism, dark mode, brutalism |
| `typography` | `data/typography.csv` | Font Pairing Name, Mood/Style Keywords, Best For | elegant, playful, professional, modern |
| `color` | `data/colors.csv` | Product Type, Notes | saas, ecommerce, healthcare, beauty, fintech, service |
| `landing` | `data/landing.csv` | Pattern Name, Keywords | hero, hero-centric, testimonial, pricing, social-proof |
| `chart` | `data/charts.csv` | Data Type, Keywords | trend, comparison, timeline, funnel, pie |
| `ux` | `data/ux-guidelines.csv` | Category, Issue, Description | animation, accessibility, z-index, loading |
| `google-fonts` | `data/google-fonts.csv` | Family, Category, Classifications, Keywords | sans serif, monospace, japanese, variable font, popular |
| `react` | `data/react-performance.csv` | Category, Issue, Keywords | waterfall, bundle, suspense, memo, rerender, cache |
| `web` | `data/app-interface.csv` | Category, Issue, Keywords, Platform | accessibilityLabel, touch targets, safe areas, Dynamic Type |
| `prompt` | `data/styles.csv` (`AI Prompt Keywords`, `CSS/Technical Keywords` columns) | Style Category | (style name) |
| reasoning | `data/ui-reasoning.csv` | UI_Category | (product type) |

`data/google-fonts.csv` is large (about 1,900 rows). Search it for the keyword rather than reading it whole; `Popularity Rank` helps break ties. `data/design.csv` and `data/draft.csv` are long-form Chinese style write-ups kept as background reference; they are not part of the lookup.

### Available Stacks

| Stack | File |
|-------|-------|
| React Native | `data/stacks/react-native.csv` |
| Other detected stack | No stack file; retain the existing framework and use the general domains |

## Example workflow

A worked end-to-end example — "Make an AI search homepage" through all four
steps — is in `references/example-workflow.md`.

## Output Formats

Present the design system in chat as Markdown (headings for pattern, style, colors, typography, effects and anti-patterns, with a table for color tokens). Use the same Markdown when persisting to `design-system/MASTER.md`.

## Tips for Better Results

### Query Strategy

- Use **multi-dimensional keywords** — combine product + industry + tone + density: `"entertainment social vibrant content-dense"` not just `"app"`
- Try different keywords for the same need: `"playful neon"` → `"vibrant dark"` → `"content-first minimal"`
- Follow the scenario table: build a full design system (Step 2) for new systems, and look up a single domain (Step 3) for targeted questions.
- Use the stack file only when it matches the detected stack; do not force React Native onto web/Vue projects.

### Common Sticking Points

| Problem | What to Do |
|---------|------------|
| Can't decide on style/color | Redo the Step 2 lookups with different keywords |
| Dark mode contrast issues | Quick Reference §6: `color-dark-mode` + `color-accessible-pairs` |
| Animations feel unnatural | Quick Reference §7: `spring-physics` + `easing` + `exit-faster-than-enter` |
| Form UX is poor | Quick Reference §8: `inline-validation` + `error-clarity` + `focus-management` |
| Navigation feels confusing | Quick Reference §9: `nav-hierarchy` + `bottom-nav-limit` + `back-behavior` |
| Layout breaks on small screens | Quick Reference §5: `mobile-first` + `breakpoint-consistency` |
| Performance / jank | Quick Reference §3: `virtualize-lists` + `main-thread-budget` + `debounce-throttle` |

## Common rules for professional UI

Load `references/professional-ui-rules.md` when implementing App UI
(iOS/Android/React Native/Flutter). It covers the frequently missed details that
make an interface read as unprofessional: icons and visual elements, App
interaction, light/dark contrast, and layout spacing.

## Pre-delivery checklist

Load `references/pre-delivery-checklist.md` before delivering. It carries the UX
validation pass, the §1–§3 review sweep, and the visual, interaction, dark-mode,
layout and accessibility checks.
