# Post-Plan Handoff Protocol

Always finish plan authoring with an explicit handoff so the user knows how to execute the plan.

## Handoff Template

```markdown
### Plan Summary
- **Plan Path**: `{relative-plan-dir}/plan.md`
- **HTML Plan**: `{relative-plan-dir}/plan.html` (when `--html` is active)
- **Status**: Ready for implementation
- **Phases**:
  1. Phase 1: [Phase 1 Title] — [Short description]
  2. Phase 2: [Phase 2 Title] — [Short description]

### Next Recommended Step
To execute this plan, ask the assistant to implement
`{relative-plan-dir}/plan.md` phase by phase (or use an implementation skill,
if one is installed).
```
