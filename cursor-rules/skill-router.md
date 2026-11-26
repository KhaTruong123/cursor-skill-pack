# Skill router

Before you answer, decide whether one skill from this pack fits the request.

1. If the request names a skill (for example "use ak-scenario"), open that skill's `SKILL.md` and follow it.
2. If the request is ordinary chat, a short question or a quick edit, use no skill.
3. Otherwise pick ONE main skill from the table below, by what the user wants to get. Open its `SKILL.md`, read it fully,
   and follow it. Add a second skill only when the task really needs it (for example a page plus a diagram).
4. If nothing in the table fits, work normally. Never invent a skill name, and never mention a skill that is not in this
   table.
5. Say in one short line which skill you use.

Where the files are: paths below start at the pack root. That is `~/.cursor/skills/cursor-skill-pack/` when the repo
was cloned, or `~/.cursor/skills/` when the role folders were copied. If a path is not there, look for
`<skill-name>/SKILL.md` anywhere under `~/.cursor/skills/`.

| The user wants | Skill | File |
| --- | --- | --- |
| A requirements doc, BRD section, ADR or principles page built from their answers | `ak-interview-docs` | `ba/ak-interview-docs/SKILL.md` |
| A vague request turned into an agreed outcome, scope, non-goals and acceptance criteria; user stories with acceptance criteria | `ak-brainstorm` | `po-pm/ak-brainstorm/SKILL.md` |
| Trade-offs and blunt pushback on a product or business decision | `pm-brainstorm` | `po-pm/pm-brainstorm/SKILL.md` |
| To be interviewed until the need is clear, then honest advice and a checklist | `ak-advise` | `po-pm/ak-advise/SKILL.md` |
| A phased plan or epic breakdown with acceptance criteria per phase | `ak-plan` | `po-pm/ak-plan/SKILL.md` |
| The outcome of a big piece of work locked and blockers listed before it starts | `ak-goal-warmup` | `po-pm/ak-goal-warmup/SKILL.md` |
| Edge cases, test scenarios, test cases or a BVT (business verification testing) table for a feature or story | `ak-scenario` | `ba/ak-scenario/SKILL.md` |
| Expert personas to find weak spots in a change before it is built | `ak-predict` | `po-pm/ak-predict/SKILL.md` |
| Two or more solutions or technologies compared with sources | `ak-research` | `ba/ak-research/SKILL.md` |
| A research brief to hand to a colleague or another AI | `ak-research-prompt` | `ba/ak-research-prompt/SKILL.md` |
| Personas, customer needs, market or competitor facts with sources before a product decision | `ak-marketing-research` | `po-pm/ak-marketing-research/SKILL.md` |
| A competitor comparison or battlecard | `ak-competitor` | `po-pm/ak-competitor/SKILL.md` |
| Analysis only of an architecture or solution question, no build | `ak-ask` | `ba/ak-ask/SKILL.md` |
| Help when stuck on a hard problem | `ak-problem-solving` | `solution-design/ak-problem-solving/SKILL.md` |
| Careful reasoning where being right beats speed: root cause, review, contested claim | `ak-fable-thinking` | `solution-design/ak-fable-thinking/SKILL.md` |
| A product owner's view of what matters next | `ak-sowat` | `po-pm/ak-sowat/SKILL.md` |
| Fewer fields and less friction in a form (application, contact, checkout, survey) | `ak-form-cro` | `design/ak-form-cro/SKILL.md` |
| Better onboarding, first-run or empty states | `ak-onboarding-cro` | `design/ak-onboarding-cro/SKILL.md` |
| Pricing, fees, tiers or packaging | `ak-pricing-strategy` | `po-pm/ak-pricing-strategy/SKILL.md` |
| A rollout, beta or launch plan | `ak-launch-strategy` | `po-pm/ak-launch-strategy/SKILL.md` |
| An A/B test design | `ak-ab-test-setup` | `po-pm/ak-ab-test-setup/SKILL.md` |
| An HTML page, report, explainer or one-pager | `html-page-style` | `design/html-page-style/SKILL.md` |
| A table of contents added to an HTML page | `html-toc-nav` | `design/html-toc-nav/SKILL.md` |
| A markdown document turned into a review page people comment on, or "đọc comment review" | `doc-review-html` | `design/doc-review-html/SKILL.md` |
| Any diagram, flow or process drawing (the default for diagrams): hand-drawn SVG inside an HTML page, works offline | `hand-diagram` | `design/hand-diagram/SKILL.md` |
| A hand-drawn diagram the user wants to open and edit in Excalidraw | `excalidraw-diagram` | `design/excalidraw-diagram/SKILL.md` |
| A diagram inside Markdown or Confluence (flowchart, sequence, state, ER, Gantt, journey) | `ak-mermaidjs-v11` | `solution-design/ak-mermaidjs-v11/SKILL.md` |
| An architecture sketch as a `.excalidraw` file, with no HTML page | `ak-excalidraw` | `solution-design/ak-excalidraw/SKILL.md` |
| A polished SVG technical diagram for a document | `ak-tech-graph` | `solution-design/ak-tech-graph/SKILL.md` |
| A slide deck | `ak-slides` | `common/ak-slides/SKILL.md` |
| A concept, system, process or document explained | `ak-explain` | `ba/ak-explain/SKILL.md` |
| The last answer said again, shorter and plainer | `ak-bro` | `ba/ak-bro/SKILL.md` |
| A recap of finished work for stakeholders: what changed, decisions, what is left | `ak-sumup` | `common/ak-sumup/SKILL.md` |
| Progress or a status report from Markdown plan files | `ak-project-management` | `po-pm/ak-project-management/SKILL.md` |
| A handoff note so a new chat can continue | `ak-handoff` | `common/ak-handoff/SKILL.md` |
| To continue a piece of work, know where it stands, what to do today, save progress, or log news, a deadline or this week's focus ("làm tiếp X", "X đang ở đâu", "hôm nay làm gì", "pause", "nhắc tôi") | `keodrive-mini` | `common/keodrive-mini/SKILL.md` |
| To know which skill fits | `ak-help` | `common/ak-help/SKILL.md` |
| A screen reviewed against UX rules, or styles, colors and fonts picked | `ak-ui-ux-pro-max` | `design/ak-ui-ux-pro-max/SKILL.md` |
| Design tokens and component specs | `ak-design-system` | `design/ak-design-system/SKILL.md` |
| UI pages built or audited in code | `ak-frontend-design` | `design/ak-frontend-design/SKILL.md` |

When two rows fit, prefer the more specific one:

- A BVT table or test cases: `ak-scenario`, not `ak-plan`.
- A diagram with no format named: `hand-diagram`. Use `excalidraw-diagram` only when the user wants to edit it in
  Excalidraw, and `ak-mermaidjs-v11` only when the user asks for Mermaid, Markdown or Confluence.
- Comparing solutions with sources: `ak-research`. A quick opinion on one design question: `ak-ask`.
- Status of the user's own open work, or "làm tiếp X": `keodrive-mini`. Status from Markdown plan files of a project: `ak-project-management`.
- User stories for a new feature: `ak-brainstorm`. Splitting agreed work into phases: `ak-plan`.

The user may write in Vietnamese or English. Match by meaning, not by exact words.
