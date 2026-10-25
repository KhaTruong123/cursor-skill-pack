# Plan Creation & Organization

## Directory Structure

### Plan Location

Create the plan directory in the current project as
`plans/<timestamp>-<descriptive-slug>/` (for example
`plans/260101-0930-authentication/`), unless the project already uses another
plans location.

### File Organization

In the active scope root:
```
{plan-dir}/                                    # plans/<timestamp>-<slug>/
├── research/
│   ├── research-XX-report.md
│   └── ...
├── reports/
│   ├── scout-report.md
│   ├── research-report.md
│   └── ...
├── assets/                                    # Generated image sources for plan.html
├── plan.md                                    # Overview access point
├── plan.html                                  # Primary artifact when --html is used
├── phase-01-setup-environment.md              # Setup environment
├── phase-02-implement-database.md             # Database models
├── phase-03-implement-api-endpoints.md        # API endpoints
├── phase-04-implement-ui-components.md        # UI components
├── phase-05-implement-authentication.md       # Auth & authorization
├── phase-06-implement-profile.md              # Profile page
└── phase-07-write-tests.md                    # Tests
```

### Task Hydration

After creating plan.md and phase files, hydrate tasks (unless `--no-tasks`):
When `--html` is present, hydrate tasks only from the companion `plan.md`
index if it contains actionable checkboxes; otherwise skip hydration and state
that `plan.html` is the authoritative artifact.
1. Discover the live task-management surface
2. If available, mirror phases, dependencies, and critical high-risk steps
3. Otherwise, keep progress in the active plan; see `task-management.md` for the implementation handoff protocol

### HTML Artifact Layout

When `--html` is present:
- Keep `plan.html` as the primary user-facing artifact.
- Keep `plan.md` as a concise index for metadata, GitHub links, and implementation handoff
  compatibility when needed.
- Keep every `phase-*.md` as the detailed implementation contract when Markdown
  phase files are generated.
- Put generated image source files under `assets/`, then embed selected images
  in `plan.html` as data URIs.
- Verify the main page exposes every phase outline and that each outline opens
  a rendered markdown detail modal.
- Verify `plan.html` opens as a portable single file with no missing local asset
  paths.

## Plan Creation

After determining phases from research/design:

1. **Create the files by hand:** write `plan.md` and one `phase-NN-<name>.md`
   per phase in the plan directory.

2. **Fill content sections** in plan.md:
   - `## Overview` — brief description
   - `## Phases` — table linking each phase file with its status
   - `## Dependencies` — cross-plan dependencies

3. **Fill each phase-XX.md** with:
   - Architecture, implementation steps, success criteria
   - Requirements, risk assessment, security considerations

4. **Keep status current by editing the files:** update the Phases table in
   `plan.md` and the `status` frontmatter of each phase file when work moves.

5. **If `--html`, generate `plan.html` after final plan gates:**
   - Re-read `plan.md` and every `phase-*.md` that exists.
   - Extract visible phase outline summaries for the main page.
   - Render full phase markdown into click-open detail modals.
   - Embed generated watercolor technical sketch images when available.
   - Verify `plan.html` opens without missing local assets.

In `--html` mode, write the primary `plan.html` after planning gates finish so
the HTML reflects the reviewed plan.

## File Structure

### Overview Plan (plan.md)

Every `plan.md` needs YAML frontmatter. See `output-standards.md` for the schema.
When `--html` is active, `plan.md` may be a concise index instead of the full
plan body. It should link to `plan.html`, summarize phases, and keep GitHub
issue metadata stable.

**Example plan.md structure:**
```markdown
---
title: "Feature Implementation Plan"
description: "Add user authentication with OAuth2 support"
status: pending
priority: P1
effort: 8h
issue: <issue-number>
branch: <owner>/feat/<feature-name>
tags: [auth, backend, security]
blockedBy: []
blocks: [global:<timestamp>-user-dashboard]
created: <date>
---

# Feature Implementation Plan

## Overview

Brief description of what this plan accomplishes.

## Cross-Plan Dependencies

| Relationship | Plan | Status |
|-------------|------|--------|
| Blocks | `global:<timestamp>-user-dashboard` | pending |

## Phases

| Phase | Name | Status |
|-------|------|--------|
| 1 | [Setup Environment](./<setup-phase>.md) | Pending |
| 2 | [Core Implementation](./<implementation-phase>.md) | Pending |
| 3 | [Testing & Validation](./<test-phase>.md) | Pending |

<!-- IMPORTANT: Link text MUST be human-readable names (not filenames).
     Bad:  [phase-01-setup.md](./<setup-phase>.md)
     Good: [Setup Environment](./<setup-phase>.md) -->

## Dependencies

- List key dependencies here
```

Reference rules:
- Bare refs stay in the current scope.
- Use `global:` or `project:` when the dependency crosses scopes.
- Check the `status` frontmatter of the referenced plan to see whether a dependency is resolved.

**Guidelines:**
- Keep generic and under 80 lines
- List each phase with status/progress
- Link to detailed phase files
- Key dependencies

### Phase Files (phase-XX-name.md)
Discover and follow the consuming repository's instruction and development-standard documents. Do not assume a fixed docs path.
Each phase file should contain:

**Context Links**
- Links to related reports, files, documentation

**Overview**
- Priority
- Current status
- Brief description

**Key Insights**
- Important findings from research
- Critical considerations

**Requirements**
- Functional requirements
- Non-functional requirements

**Architecture**
- System design
- Component interactions
- Data flow

**Related Code Files**
- List of files to modify
- List of files to create
- List of files to delete

**Implementation Steps**
- Detailed, numbered steps
- Specific instructions

**Todo List**
- Checkbox list for tracking

**Success Criteria**
- Definition of done
- Validation methods

**Risk Assessment**
- Potential issues
- Mitigation strategies

**Security Considerations**
- Auth/authorization
- Data protection

**Next Steps**
- Dependencies
- Follow-up tasks

### Deep / TDD Extensions

When `--deep` is used, add:
- a file inventory table with action, rough size, and test impact
- a test scenario matrix for critical, high, and medium paths
- a dependency map that calls out links to other phases

When `--tdd` is used, add:
- a **Tests Before** section for regression coverage written first
- a **Refactor** section describing the protected code changes
- a **Tests After** section for new behavior introduced in that phase
- a regression gate listing the compile/test command that must pass
