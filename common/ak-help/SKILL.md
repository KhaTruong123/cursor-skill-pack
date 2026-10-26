---
name: ak-help
description: Browse the installed skills and pick the right one. Use when the user asks which skills exist, what a skill does, which skill fits a task, or how to use this skill pack.
user-invocable: true
when_to_use: "Invoke when the user asks which skills exist, what one does, or which skill fits their task."
category: meta
keywords: [help, index, skills, usage, browse, which-skill]
argument-hint: "[topic|skill|task]"
metadata:
  author: agentkit
  version: "1.0.1"
---

> **Source:** AgentKit (agentkit.best). **Author:** AgentKit. **License:** Proprietary, personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# Help

Help the user find the right skill when they ask what skills exist, what one does,
or which one fits their task.

## Where to look

Use the list of available skills that Cursor already gives you when it has one. If it
does not, or the user asks for the full list, find the current `SKILL.md` files
yourself. Do not rely on a remembered list or a copied count.

Skill folders, in this order:

1. `<project>/.cursor/skills/` and `<project>/.agents/skills/` (project skills)
2. `~/.cursor/skills/` (user skills; this pack usually sits in
   `~/.cursor/skills/cursor-skill-pack/`)

To list them, show the user this read-only command and run it after approval:

```bash
find ~/.cursor/skills .cursor/skills .agents/skills -name SKILL.md 2>/dev/null
```

When this pack is installed, its `README.md` (for example
`~/.cursor/skills/cursor-skill-pack/README.md`) has a one-line summary of each skill,
grouped by role: `ba/`, `po-pm/`, `design/`, `solution-design/`, `common/`. Read it
first for a quick overview.

Read only the frontmatter (`name`, `description`, `when_to_use`) of the skills that
look relevant. Open a full `SKILL.md` only for the skill you recommend.

## How to answer

- When the task is clear, name the one most specific skill, say in one sentence why,
  and give an example request the user can type, such as
  "Use ak-scenario to list edge cases for the refund form."
- When two skills could fit, name both, say how they differ, and say which one you
  would pick.
- Summarize only the skills that fit the request. Do not paste the full catalog
  unless the user asks for it.
- When the user names a skill that is not installed, say so plainly. Do not invent
  one.

## Name clashes

If two folders hold a skill with the same `name`, a project skill and a user skill
for example, tell the user both paths. Say plainly that it is not certain which one
Cursor loads, and suggest renaming or removing one. Do not pick one silently.
