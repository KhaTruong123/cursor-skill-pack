# Workflow Modes

## Auto-Detection (Default Planning Mode)

When no flag specified, analyze task and pick mode:

| Signal | Mode | Rationale |
|--------|------|-----------|
| Simple task, clear scope, no unknowns | fast | Skip research overhead |
| Complex task, unfamiliar domain, new tech | hard | Research needed |
| Major refactor, 5+ areas, architectural debt | deep | Need per-phase scouting |
| Ambiguous approach, multiple valid paths | two | Compare alternatives |

Ask the user in chat if detection is uncertain.

## Scope Challenge Integration

Step 0 (Scope Challenge, see `scope-challenge.md`) runs before mode detection and can influence it. Without `--yagni`, it records HOLD SCOPE without presenting a scope-reduction fork:
- If user selects **EXPANSION** → auto-suggest `--hard` or `--two`
- If user selects **REDUCTION** → auto-suggest `--fast`
- If user selects **HOLD** → proceed with auto-detected mode

Mode can still be overridden by explicit flags (`--fast`, `--hard`, etc.). The scope step is skipped only when the task is trivial. `--fast` changes planning depth only; it does not authorize scope reduction. Preserve the full requested scope unless the user passes `--yagni` or directly instructs a named cut.

## Fast Mode (`--fast`)

No research. Analyze → Plan → Hydrate Tasks. Fast mode reduces workflow depth, not the requested product scope.

1. Read repository instructions and follow existing documentation navigation to locate current requirements, architecture, and standards; confirm them against relevant source and tests.
2. Create the plan yourself.
3. Hydrate tasks (unless `--no-tasks`).
4. **Implementation option:** ask the assistant to implement `{absolute-plan-path}/plan.md`.

## Hard Mode (`--hard`)

Research → Scout → Plan → Red Team → Validate → Hydrate Tasks.

1. Research up to 2 aspects yourself, one after the other (see `research-phase.md`).
2. Read repository instructions and search the codebase (see `codebase-understanding.md`) when owning evidence is missing or ambiguous.
3. Use the research and scout findings to write the plan.
4. Post-plan red team review (see `red-team-workflow.md`).
5. Post-plan validation (see `validate-workflow.md`).
6. Hydrate tasks (unless `--no-tasks`).

## Deep Mode (`--deep`)

Per-phase scouting for large architectural overhauls.

1. Research + Scout Phase 1.
2. Plan Phase 1 in detail, outline Phases 2+.
3. During implementation, each subsequent phase gets a dedicated scout pass before execution.
4. Post-plan red team review & validation.

## Two Approaches Mode (`--two`)

Researches and presents 2 distinct architectural solutions with concrete trade-offs for user selection.

1. Research both viable technical approaches.
2. Draft candidate architectures and trade-off matrix.
3. Present the approaches to the user in chat as numbered options and ask which one to use.
4. Materialize the selected approach into full plan phases.
