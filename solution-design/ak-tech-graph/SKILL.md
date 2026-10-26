---
name: ak-tech-graph
description: >-
  Generate production-quality SVG technical diagrams — architecture, data
  flow, flowchart, sequence, agent/memory, or concept maps — across 7 visual
  styles. Use when user wants "generate diagram", "draw diagram", "visualize",
  "architecture diagram", "flowchart", or any system/flow they want illustrated.
  Pairs with the ak-mermaidjs-v11 skill for inline-doc diagrams; this skill is
  the publish-grade output mode.
user-invocable: true
when_to_use: "Invoke for publish-grade architecture or flow diagrams."
category: engineering
keywords: [diagrams, architecture, flowchart, sequence, svg, agent, memory, visualization]
argument-hint: "[diagram-type or system description]"
metadata:
  author: agentkit
  version: "1.1.1"
  attribution: "Vendored from fireworks-tech-graph by yizhiyanhua-ai (MIT)"
  license: MIT
  upstream: "github.com/yizhiyanhua-ai/fireworks-tech-graph"
  upstream_sha: "7b22cdd"
  imported_at: "2026-04-28"
---

> **Source:** AgentKit (agentkit.best). **Author:** fireworks-tech-graph contributors (upstream), adapted by AgentKit. **License:** MIT for the upstream text (see LICENSE file); AgentKit changes are personal use by the licence holder. Details: `LICENSE-NOTICE.md` at the repo root.

# Tech Graph

Generate production-quality SVG technical diagrams. You write the SVG by hand.

> Vendored from upstream `fireworks-tech-graph` (yizhiyanhua-ai, MIT). Do not
> install it separately with upstream's `npx skills add` flow.

## Starting Templates

`templates/*.svg` holds one starter SVG per common diagram type (architecture,
agent-architecture, data-flow, flowchart, sequence, state-machine, er-diagram,
use-case, comparison-matrix, timeline). Read the matching template, copy its structure
(`<defs>` markers, `<style>`, layer groups) into the new file, then replace its content
and colors using the chosen style reference.

## Workflow

1. Recover the diagram's entities, edges and claims from source evidence or the user's description; mark uncertain relationships.
2. Preserve a supplied style/brand or select the default Flat Icon style. Load the matching style and diagram-type layout reference.
3. Write the SVG by hand, starting from the matching `templates/*.svg` when one fits, or use the generator script below for box-and-arrow diagrams. Preserve semantic arrow meaning, readable labels, shape boundaries and self-contained SVG assets.
4. Read the file back and run the validation checklist in `references/drawing-recipes.md` and `references/svg-layout-best-practices.md`: well-formed XML, no collisions, text fits, arrows end on shape edges.
5. You cannot render the SVG yourself. Ask the user to open it in a browser and share a screenshot when visual quality matters, then repair what it shows. Otherwise state that visual quality remains unverified.
6. Return the SVG path with actual validation status.

## Generator script (optional)

`scripts/generate-from-template.py` builds an SVG from a JSON description of nodes,
arrows, containers and a style number (1 to 7). It uses only the Python standard library:
no packages, no network, no other programs. It reads the matching `templates/*.svg` and
writes one file, the output path you give it.

- Template types: `architecture`, `data-flow`, `flowchart`, `sequence`, `timeline`,
  `mind-map`, `agent`, `memory`, `use-case`, `state-machine`, `er-diagram`.
- JSON shape: copy one of the examples in `fixtures/*.json` and change the content.
- Always run it with `/usr/local/bin/python3 -I` (Python 3.10 or newer). `-I` makes Python
  ignore installed packages and files in the current folder. Do not use `/usr/bin/python3`.
- Show the user the exact command and wait for approval before you run it. Never run it
  with input taken from an outside file the user has not checked.

In the commands below, replace `<skill-dir>` with the full path of the folder that holds
this `SKILL.md` (for example `~/.cursor/skills/cursor-skill-pack/solution-design/ak-tech-graph`).
Commands run from the user's project folder, so a relative `scripts/...` path will not work.

```bash
/usr/local/bin/python3 -I <skill-dir>/scripts/generate-from-template.py flowchart ./refund-flow.svg '{"title":"Refund request","style":4,"nodes":[{"id":"a","label":"Merchant submits refund","x":80,"y":120,"width":200,"height":60},{"id":"b","label":"Portal checks limit","x":360,"y":120,"width":200,"height":60}],"arrows":[{"source":"a","target":"b","label":"submit"}]}'
```

For a long JSON, write it to a file and pass it on standard input:
`/usr/local/bin/python3 -I <skill-dir>/scripts/generate-from-template.py architecture ./out.svg < ./diagram.json`.

Check that the result is well-formed XML:
`/usr/local/bin/python3 -I -c "import sys, xml.etree.ElementTree as E; E.parse(sys.argv[1]); print('valid')" ./out.svg`.
Then do step 4 and 5 of the workflow as usual.

## Diagram Types & Layout Rules

Load `references/diagram-type-layout-rules.md` once the diagram type is classified: it
holds the per-type layout rules, shape choices, spacing, and viewBox sizes for
architecture, data flow, flowchart, agent architecture, memory architecture, sequence,
comparison matrix, timeline, mind map, class (UML), use case (UML), state machine (UML),
ER, and network topology diagrams.

## Drawing references

Load `references/drawing-recipes.md` for UML mappings, semantic shapes/arrows, spacing, SVG syntax and recovery recipes. Load only the matching style and diagram-type reference.

## Output

- **Default**: `./[derived-name].svg` in current directory
- **Custom**: user specifies path with `--output /path/` or `输出到 /path/`
- **PNG**: not produced here. If the user needs one, tell them to open the SVG in a browser and export or screenshot it, or use any SVG converter they already have

## Styles

| # | Name | Background | Best For |
|---|------|-----------|----------|
| 1 | **Flat Icon** (default) | White | Blogs, docs, presentations |
| 2 | **Dark Terminal** | `#0f0f1a` | GitHub, dev articles |
| 3 | **Blueprint** | `#0a1628` | Architecture docs |
| 4 | **Notion Clean** | White, minimal | Notes and documentation |
| 5 | **Glassmorphism** | Dark gradient | Product sites, keynotes |
| 6 | **Claude Official** | Warm cream `#f8f6f3` | Anthropic-style diagrams |
| 7 | **OpenAI Official** | Pure white `#ffffff` | OpenAI-style diagrams |

Load the matching numbered style reference for exact color tokens and SVG patterns.

## Style Selection

**Default**: Style 1 (Flat Icon) for most diagrams. Load `references/style-diagram-matrix.md` for detailed style-to-diagram-type recommendations.

These patterns appear frequently — internalize them:

**RAG Pipeline**: Query → Embed → VectorSearch → Retrieve → Augment → LLM → Response
**Agentic RAG**: adds Agent loop with Tool use between Query and LLM
**Agentic Search**: Query → Planner → [Search Tool / Calculator / Code] → Synthesizer → Response
**Mem0 / Memory Layer**: Input → Memory Manager → [Write: VectorDB + GraphDB] / [Read: Retrieve+Rank] → Context
**Agent Memory Types**: Sensory (raw input) → Working (context window) → Episodic (past interactions) → Semantic (facts) → Procedural (skills)
**Multi-Agent**: Orchestrator → [SubAgent A / SubAgent B / SubAgent C] → Aggregator → Output
**Tool Call Flow**: LLM → Tool Selector → Tool Execution → Result Parser → LLM (loop)
