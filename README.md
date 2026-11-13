# Cursor skill pack

Private, personal skill pack for Business Analyst, Product Owner, Project Manager, Designer and Solution Design work
in Cursor. Mostly text. The exceptions: `ak-tech-graph`, `html-toc-nav` and `excalidraw-diagram` each keep one
optional Python script that uses only the standard library, and the three HTML page skills ship small HTML snippets with
inline CSS and JavaScript that run inside the pages they produce (see `INSTALL.md`). Install steps are in `INSTALL.md`. Authors and licenses are in `LICENSE-NOTICE.md`.

## ba/ (Business Analyst)

| Skill | Use it to |
| --- | --- |
| `ak-scenario` | Turn a feature or requirement into edge cases and test scenarios across 12 dimensions. |
| `ak-interview-docs` | Interview the user and turn the answers into a document (requirements, ADR, strategy, principles). |
| `ak-explain` | Explain a concept, system, process or document, with an ELI5 or HTML option. |
| `ak-research` | Research a solution or technology and compare options with evidence. |
| `ak-research-prompt` | Write a self-contained research brief to hand to a person or another AI. |
| `ak-bro` | Restate the last answer in shorter, plainer words. |

## po-pm/ (Product Owner and Project Manager)

| Skill | Use it to |
| --- | --- |
| `ak-brainstorm` | Turn a vague idea into an agreed outcome and compare approaches before work starts. |
| `ak-plan` | Write a phased plan with acceptance criteria. |
| `ak-sowat` | Look at recent work like a product owner and say what matters next. |
| `ak-predict` | Have 5 expert personas debate a proposed change before it is built. |
| `ak-advise` | Interview until the need is clear, then give honest advice and a checklist. |
| `pm-brainstorm` | Brainstorm product and business decisions with trade-offs and blunt feedback. |
| `ak-pricing-strategy` | Work on pricing, packaging and monetization. |
| `ak-launch-strategy` | Plan a product or feature launch. |
| `ak-ab-test-setup` | Design an A/B test: hypothesis, metrics, sample size, stop rules. |
| `ak-competitor` | Do competitor analysis, comparison pages and battlecards. |
| `ak-goal-warmup` | Lock the outcome of a big piece of work, plan it and list blockers before anyone starts. |

## design/ (Designer)

| Skill | Use it to |
| --- | --- |
| `ak-ui-ux-pro-max` | Pick styles, colors, fonts and UX rules from the CSV data in `data/`, and review UI against them. |
| `ak-design-system` | Define design tokens and component specs (primitive, semantic, component). |
| `ak-onboarding-cro` | Improve onboarding and first-run activation. |
| `ak-frontend-design` | Design polished UI pages and audit existing UI for polish. |
| `html-page-style` | Write a calm, single-file HTML page or report (paper colors, system font, one reading column, light and dark mode) that works with no network. |
| `html-toc-nav` | Add a table of contents to an HTML page: a collapsible bar on a phone, a left sidebar on a wide screen, built from the page headings. |
| `excalidraw-diagram` | Draw a hand-drawn diagram as a `.excalidraw` file that opens and stays editable in Excalidraw, and show it inside an HTML page with no network. Use this instead of Mermaid for diagrams in HTML pages. |

## solution-design/ (Solution Design)

| Skill | Use it to |
| --- | --- |
| `ak-mermaidjs-v11` | Write Mermaid v11 diagrams: flowchart, sequence, class, ER, state, Gantt, journey. |
| `ak-excalidraw` | Write `.excalidraw` files for architecture and flow sketches. |
| `ak-tech-graph` | Write publication-quality SVG technical diagrams from the templates, by hand or with the optional generator script. |
| `ak-problem-solving` | Use structured techniques when stuck on a hard problem. |
| `ak-fable-thinking` | Use a careful reasoning protocol when being right matters more than speed. |

## common/

| Skill | Use it to |
| --- | --- |
| `ak-slides` | Build HTML slide decks with charts and clear copy. |
| `ak-handoff` | Write a handoff note so a new chat can continue the work safely. |
| `ak-help` | Browse the installed skills and say which one fits a task. |
