---
name: ak-plan
description: Create, validate or review implementation plans with acceptance criteria and executable phases. Use for planning and roadmaps; implementation is a separate step.
user-invocable: true
when_to_use: "Invoke when work needs phases, architecture, or a roadmap."
category: workflow
keywords: [planning, architecture, phases, roadmap, html, github, publish]
argument-hint: "[task] [--fast|--hard|--deep|--two] [--tdd|--no-tasks] [--html] [--github] [--yagni] OR [red-team|validate]"
license: MIT
metadata:
  author: agentkit
  version: "2.2.2"
---

> **Source:** AgentKit (agentkit.best). **Author:** AgentKit. **License:** Proprietary, personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# Plan (`ak-plan`)

Create structured, verifiable implementation plans with phased execution roadmaps, architecture diagrams, and testing strategies.

## Plan Location & Invariants

- **Location**: All plans live under `plans/<timestamp>-<descriptive-slug>/`.
- **Primary Files**: `plan.md` (index/summary) and `phase-NN-<name>.md` (execution details).
- **HTML Artifact**: When `--html` is passed, `plan.html` is the authoritative user-facing plan deliverable.
- **Task Hydration**: Phases hydrate into the IDE's task or todo list when one is available, unless `--no-tasks` is specified.

## Mode & Subcommand Routing

| Mode / Subcommand | Flag / Argument | Purpose | Reference |
|---|---|---|---|
| **Auto-Detect** | (none) | Analyzes task complexity and chooses appropriate mode | `references/workflow-modes.md` |
| **Fast** | `--fast` | 0 research; direct analysis and rapid plan creation | `references/workflow-modes.md` |
| **Hard** | `--hard` | Deep research, codebase scouting, red-team review, validation | `references/workflow-modes.md` |
| **Deep** | `--deep` | Multi-phase exploration for complex/large-scale migrations | `references/workflow-modes.md` |
| **Two Approaches** | `--two` | Compares two distinct architectural approaches with trade-offs | `references/workflow-modes.md` |
| **Validate** | `validate <path>` | Runs critical questions validation gate on a plan | `references/validate-workflow.md` |
| **Red-Team** | `red-team <path>` | 4-persona adversarial review (Assumptions, Failure, Scope, Security) | `references/red-team-workflow.md` |

## Flag Modifiers

- **`--html`**: Outputs a self-contained, interactive editorial HTML plan (`plan.html`). Uses the `ak-frontend-design` skill for layout and hand-written inline SVG for diagrams. See `references/html-output.md`.
- **`--github`**: Creates/updates a GitHub issue with plan summary and links, when the `gh` CLI is installed. See `references/github-wiki-publish.md`.
- **`--tdd`**: Enforces test-first design, test matrix, and verification commands in every phase.
- **`--no-tasks`**: Skips hydrating phases into task management.
- **`--yagni`**: Actively challenges and eliminates any scope not strictly necessary for the stated outcome (see `references/scope-challenge.md`).

### Mode Exclusivity

The mode flags — `--fast`, `--hard`, `--deep`, `--two`, and this skill's own `--auto` (mode-detection) — are mutually exclusive; Mode Detection is a single-choice step. Passing two is a hard stop naming both flags and the reason, never a silent override. `--auto` conflicts with every other mode flag since it is itself a mode-selection flag.

## Planning pipeline

Resolve mutually exclusive modes and modifiers before reading their references. Reuse the
accepted outcome, constraints, non-goals and acceptance criteria. Load only the selected
route; fast plans do not automatically run HTML or publishing. Plan files remain
execution authority; HTML is the requested presentation, not a replacement for phase state.


1. **Intake & Scope Challenge**: Inspect context, parse flags, evaluate scope (see `references/scope-challenge.md`).
2. **Research & Scout (Hard/Deep/Two)**: Research each approach yourself, one at a time, and search the codebase paths (see `references/research-phase.md`, `references/codebase-understanding.md`).
3. **Plan Drafting**: Architect solutions and author phased roadmap files (see `references/solution-design.md`, `references/plan-organization.md`).
4. **Red-Team Gate (when selected mode requires it)**: Execute 4-persona review; resolve all blockers (see `references/red-team-workflow.md`).
5. **Validation Gate**: Run critical question framework; verify file ownership and test commands (see `references/validate-workflow.md`).
6. **Whole-Plan Sweep**: Verify links, frontmatter, and invariants across all phase files.
7. **HTML File (if `--html`)**: Use the `ak-frontend-design` skill, draw the diagrams as inline SVG, then write `plan.html` (see `references/html-output.md`).
8. **Hydrate Tasks**: Sync phases to the IDE's task list when available, otherwise keep the checklists in the plan files (unless `--no-tasks`, see `references/task-management.md`).
9. **GitHub (if `--github`)**: Post issue update (see `references/github-wiki-publish.md`).
10. **Handoff**: Report plan path, summary, and next execution step (implement the plan phase by phase); see `references/post-plan-handoff.md`.

## References Index

- `references/html-output.md` — HTML plan format, visual layout, and diagram embedding
- `references/github-wiki-publish.md` — GitHub issue publishing contract
- `references/output-standards.md` — YAML frontmatter, phase schemas, and quality standards
- `references/plan-organization.md` — directory layout and phase decomposition
- `references/workflow-modes.md` — detailed mode specifications (--fast, --hard, --deep, --two)
- `references/red-team-workflow.md` — red-team personas and critique resolution
- `references/validate-workflow.md` — validation questions and verification criteria
- `references/planning-rules.md` — Core planning rules and invariants
- `references/post-plan-handoff.md` — Mandatory post-plan handoff protocol
