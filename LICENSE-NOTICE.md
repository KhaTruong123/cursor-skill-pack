# License notice

This repo is a private, personal copy of skills for use in Cursor. It is not for redistribution.

## Where the skills come from

- **AgentKit** (agentkit.best) is a paid kit. Most `ak-*` skills come from it. AgentKit is a "paid remote-only kit", and
  most of its skills ship without a LICENSE file. Some skills say `license: MIT` in their frontmatter, but no MIT
  LICENSE file ships with them, so this pack treats them as proprietary: **personal use by the licence holder only**.
- Four skills are based on MIT-licensed upstream work and keep their original LICENSE file: `ak-interview-docs`,
  `ak-research-prompt`, `ak-handoff` (David Ondrej) and `ak-tech-graph` (fireworks-tech-graph contributors). The
  AgentKit changes on top of them ship in the paid kit, so treat those changes as personal use as well.
- `pm-brainstorm` is a personal skill by KhaTruong123, adapted from the ClaudeKit Engineer brainstorm skill (MIT).
- `cursor-rules/kelvin-plain.md` is a personal reply-style rule by KhaTruong123. It is not a skill.
- `html-page-style`, `html-toc-nav`, `excalidraw-diagram`, `hand-diagram` and `doc-review-html` (in `design/`) are personal skills by KhaTruong123, with
  their scripts, HTML snippets and diagram renderer. `cursor-rules/html-pages.md` is a personal rule that points to them.
- `excalidraw-diagram` and `hand-diagram` embed the **Patrick Hand** font (Copyright 2010-2012 Patrick Wagesreiter) under the **SIL Open
  Font License 1.1**. The full licence text ships at `design/excalidraw-diagram/assets/patrick-hand-OFL.txt` and
  `design/hand-diagram/assets/patrick-hand-OFL.txt`. The font
  is embedded unchanged (the latin, latin-ext and vietnamese subsets served by Google Fonts) and is not sold on its own.
- `excalidraw-diagram` writes the open `.excalidraw` JSON format. It contains no Excalidraw code. Excalidraw itself is
  an MIT project (https://github.com/excalidraw/excalidraw).

## Changes made for this pack

- All runnable scripts were removed (`.py`, `.js`, `.cjs`, `.mjs`, `.ts`, `.sh`, `.ps1`), plus test fixtures and
  tool config. Only Markdown, CSV, SVG, JSON, CSS and LICENSE files remain.
- The three personal HTML page skills add their own optional scripts, written for this pack:
  `design/html-toc-nav/scripts/inject-toc-nav-into-html.py`, `design/excalidraw-diagram/scripts/excalidraw-tool.py`
  and `design/excalidraw-diagram/scripts/sync-excalidraw-into-html.py`, `design/hand-diagram/scripts/inject-hand-diagram-kit.py`
  and `design/hand-diagram/scripts/check-hand-diagram.py`. Standard library only, no network, no other
  programs. MIT, like the skills.
- One exception: `solution-design/ak-tech-graph/scripts/generate-from-template.py` and its example inputs in
  `fixtures/` were added back unchanged from upstream fireworks-tech-graph (MIT). The script uses only the Python
  standard library, makes no network calls and starts no other programs.
- Steps that needed Claude Code only tools (question dialogs, subagents, the `ak` CLI, `~/.claude` paths) were
  rewritten for Cursor chat, or removed.
- The `name` field of each skill now matches its folder name (for example `ak:plan` became `ak-plan`), because Cursor
  needs lowercase letters, numbers and hyphens.
- Each `SKILL.md` has one **Source / Author / License** line under its frontmatter. It matches the table below.

## Per-skill table

| Skill | Author | License in this pack | License declared in the original | Original source |
| --- | --- | --- | --- | --- |
| `ba/ak-scenario` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `ba/ak-interview-docs` | David Ondrej (upstream), adapted by AgentKit | MIT for the upstream text (see LICENSE file); AgentKit changes are personal use by the licence holder | MIT | Upstream: brain-to-docs / interview-style-doc-building, pinned at ce70eda |
| `ba/ak-explain` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `ba/ak-research` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `ba/ak-research-prompt` | David Ondrej (upstream), adapted by AgentKit | MIT for the upstream text (see LICENSE file); AgentKit changes are personal use by the licence holder | MIT | Upstream: research-prompt, pinned at ce70eda |
| `ba/ak-bro` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `ba/ak-ask` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-brainstorm` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `po-pm/ak-plan` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `po-pm/ak-sowat` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-predict` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-advise` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `po-pm/pm-brainstorm` | KhaTruong123, adapted from the ClaudeKit Engineer brainstorm skill | MIT | MIT | Upstream: https://github.com/claudekit/claudekit-engineer |
| `po-pm/ak-pricing-strategy` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-launch-strategy` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-ab-test-setup` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-competitor` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `po-pm/ak-goal-warmup` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `po-pm/ak-marketing-research` | AgentKit | Proprietary, personal use by the licence holder | Proprietary in frontmatter | https://agentkit.best |
| `po-pm/ak-project-management` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `design/ak-ui-ux-pro-max` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `design/ak-design-system` | AgentKit | Proprietary, personal use by the licence holder | MIT in frontmatter, no LICENSE file | https://agentkit.best |
| `design/ak-onboarding-cro` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `design/html-page-style` | KhaTruong123 | MIT | MIT | Personal skill |
| `design/ak-form-cro` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `design/html-toc-nav` | KhaTruong123 | MIT | MIT | Personal skill |
| `design/excalidraw-diagram` | KhaTruong123; embedded font by Patrick Wagesreiter | MIT for the skill, scripts and renderer; SIL OFL 1.1 for the Patrick Hand font | MIT; font OFL 1.1 | Personal skill; font from https://fonts.google.com/specimen/Patrick+Hand |
| `design/hand-diagram` | KhaTruong123; embedded font by Patrick Wagesreiter | MIT for the skill, kit and scripts; SIL OFL 1.1 for the Patrick Hand font | MIT; font OFL 1.1 | Personal skill; font from https://fonts.google.com/specimen/Patrick+Hand |
| `design/ak-frontend-design` | AgentKit | Proprietary, personal use by the licence holder | frontmatter points to a LICENSE.txt that does not ship | https://agentkit.best |
| `solution-design/ak-mermaidjs-v11` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `solution-design/ak-excalidraw` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `solution-design/ak-tech-graph` | fireworks-tech-graph contributors (upstream), adapted by AgentKit | MIT for the upstream text (see LICENSE file); AgentKit changes are personal use by the licence holder | MIT | Upstream: https://github.com/yizhiyanhua-ai/fireworks-tech-graph |
| `solution-design/ak-problem-solving` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `solution-design/ak-fable-thinking` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `common/ak-slides` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `common/ak-handoff` | David Ondrej (upstream), adapted by AgentKit | MIT for the upstream text (see LICENSE file); AgentKit changes are personal use by the licence holder | MIT | Upstream: handoff, pinned at ce70eda |
| `common/ak-help` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |
| `common/ak-sumup` | AgentKit | Proprietary, personal use by the licence holder | none | https://agentkit.best |

## Before you copy this pack to another machine

Check the AgentKit terms yourself. This notice does not grant any right that the AgentKit licence does not grant.
