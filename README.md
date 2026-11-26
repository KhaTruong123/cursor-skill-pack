# Cursor skill pack

Personal skill pack for Business Analyst, Product Owner, Project Manager, Designer and Solution Design work
in Cursor. Mostly text. The exceptions: `ak-tech-graph`, `html-toc-nav`, `excalidraw-diagram` and `hand-diagram` each keep
optional Python scripts, and `doc-review-html` needs its Python scripts that uses only the standard library, and the three HTML page skills ship small HTML snippets with
inline CSS and JavaScript that run inside the pages they produce (see `INSTALL.md`). Install steps are in `INSTALL.md`.
Authors and licenses are in `LICENSE-NOTICE.md`.

Skills sit in role folders (`ba/`, `po-pm/`, `design/`, `solution-design/`, `common/`). The tables below group them by
the BA and PO task they help with. The Folder column says where each one lives.

To have Cursor pick the right skill by itself, turn on the rule `cursor-rules/skill-router.md` (steps in `INSTALL.md`).

## Requirements, user stories and acceptance criteria

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-interview-docs` | `ba/` | You have the knowledge in your head or in a stakeholder's, and want it turned into a requirements doc, BRD section, ADR or principles page by answering questions. |
| `ak-brainstorm` | `po-pm/` | A request is vague and you need an agreed outcome, constraints, non-goals and acceptance criteria before anyone builds. |
| `pm-brainstorm` | `po-pm/` | You are weighing a product or business decision and want trade-offs and blunt pushback. |
| `ak-advise` | `po-pm/` | You want to be interviewed until the need is clear, then get honest advice, a checklist and success metrics. |
| `ak-plan` | `po-pm/` | You need a phased plan or epic breakdown where each phase has acceptance criteria. |
| `ak-goal-warmup` | `po-pm/` | A big piece of work is about to start and you want the outcome locked and the blockers listed first. |

## Test scenarios and BVT (business verification testing)

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-scenario` | `ba/` | You need edge cases and test scenarios for a feature or user story, across 12 dimensions (data, roles, timing, errors, money, and more). Ask it for a table you can paste into your BVT sheet. |
| `ak-predict` | `po-pm/` | Before a change is built, you want 5 expert personas (architecture, security, performance, UX, operations) to find the weak spots. |

## Analysis and research

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-research` | `ba/` | You need to compare solutions or technologies with sources, for example two ways to handle refunds or settlement files. |
| `ak-research-prompt` | `ba/` | You want a self-contained research brief to hand to a colleague or another AI. |
| `ak-marketing-research` | `po-pm/` | You need personas, customer needs, market or competitor facts with sources and dates before a product decision. |
| `ak-competitor` | `po-pm/` | You need a competitor comparison or battlecard, for example how other merchant portals handle a feature. |
| `ak-ask` | `ba/` | You have an architecture or solution question ("should this be sync or async", "where should this rule live") and want analysis only, no build. |
| `ak-problem-solving` | `solution-design/` | You are stuck on a hard problem and want structured ways to reframe it. |
| `ak-fable-thinking` | `solution-design/` | Being right matters more than speed: root causes, reviews, contested claims. |

## Product decisions and UX of the portal

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-sowat` | `po-pm/` | You want a product owner's view of what matters next, and weak priorities challenged. |
| `ak-form-cro` | `design/` | A form in the portal (merchant application, contact, checkout, survey) has drop-off and you want fewer fields and less friction without losing fields that compliance or fraud checks need. |
| `ak-onboarding-cro` | `design/` | You want to improve first-run onboarding, empty states and time to first value. |
| `ak-pricing-strategy` | `po-pm/` | You work on pricing tiers, fees or packaging. |
| `ak-launch-strategy` | `po-pm/` | You plan a feature rollout, beta or launch. |
| `ak-ab-test-setup` | `po-pm/` | You design an A/B test: hypothesis, metric, sample size, when to stop. |

## Documents, diagrams and slides

| Skill | Folder | Use it when |
| --- | --- | --- |
| `html-page-style` | `design/` | You want a report, explainer or one-pager as a single-file HTML page in the artifact look (grey page, display headings, tables in a white card) that works with no network. |
| `html-toc-nav` | `design/` | An HTML page has 3 or more sections and needs a table of contents. |
| `doc-review-html` | `design/` | You wrote a document in markdown and want a review page where readers select text and leave comments, then have the assistant fix the source from those comments, round by round. |
| `hand-diagram` | `design/` | You want a hand-drawn diagram inside an HTML page: flow, layers, before/after, swimlane. Plain SVG with six ready patterns, works offline. The default for diagrams in HTML pages, instead of Mermaid. |
| `excalidraw-diagram` | `design/` | You want a hand-drawn diagram that opens and stays editable in Excalidraw, also shown inside an HTML page. |
| `ak-mermaidjs-v11` | `solution-design/` | You want a diagram inside Markdown or Confluence: flowchart, sequence, state, ER, Gantt, user journey. |
| `ak-excalidraw` | `solution-design/` | You want an architecture or flow sketch as a `.excalidraw` file. |
| `ak-tech-graph` | `solution-design/` | You want a polished SVG technical diagram for a document. |
| `ak-slides` | `common/` | You need an HTML slide deck with charts and clear copy. |

## Explain, recap, status and handoff

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-explain` | `ba/` | You need a concept, system, process or document explained, with an ELI5 or HTML option. |
| `ak-bro` | `ba/` | The last answer was too long or too technical. |
| `ak-sumup` | `common/` | A piece of work is done and you want a recap for stakeholders: what changed, decisions, how it works, what is left. |
| `ak-project-management` | `po-pm/` | You keep plans as Markdown files and want progress, status reports or a checklist synced. |
| `ak-handoff` | `common/` | You want a handoff note so a new chat can continue the work. |
| `keodrive-mini` | `common/` | You want one ledger of your open work and a coordinator: any new chat can say where a piece of work stands, who it waits on and what to do today, then hand the next step to the right skill. It never does the work itself. The ledger lives in `~/keodrive-mini/`, outside this pack. |
| `ak-help` | `common/` | You are not sure which skill fits a task. |

## Design (mainly for designers)

These came with the pack for design work. A BA or PO rarely needs them. They stay in the pack.

| Skill | Folder | Use it when |
| --- | --- | --- |
| `ak-ui-ux-pro-max` | `design/` | You review a screen against UX rules, or pick styles, colors and fonts. Useful to a PO for UI review. |
| `ak-design-system` | `design/` | A designer defines design tokens and component specs. |
| `ak-frontend-design` | `design/` | Someone builds or audits UI pages in code. |
