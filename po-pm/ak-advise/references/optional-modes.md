# Optional advisory modes

### 6. Emit outputs per flags

Write the canonical advice report first, under `plans/reports/` in the current project as `advise-{YYMMDD-HHmm}-{slug}.md`. Then produce each flag output yourself, in order. Do not commit or push.

**`--html`**:
- Input: the advice report. Output: a self-contained HTML file beside it (inline CSS/JS, no network assets, responsive, reduced-motion handling).
- Use the `ak-frontend-design` skill for layout, typography, responsive shell, and tokens.
- Draw the decision flow/alternatives as clean semantic inline SVG/CSS with `<title>/<desc>`.
- Must visualize: needs from you (when present), verdict, requirements/goals, do vs don't columns, alternatives comparison, benefits/trade-offs, unverified claims (when present), and the handoff brief as a verbatim copyable block.

**`--md`**:
- Produce a polished standalone markdown report from the advice content (audience: someone who did not see the conversation). Skip if the canonical report already meets this bar; then `--md` just reports its path.

**`--github`** (needs the `gh` CLI; if it is not installed, say so and give the user the comment body to paste):
- If the input was a GitHub issue/PR: post the advice as a comment on it (`gh issue comment <number> --body-file <body.md>`), leading with Needs from you (when present), then the reframed problem and verdict.
- Otherwise: create a new issue in the current repo (`gh issue create --title "<reframed title>" --body-file <body.md>`) containing the reframing, requirements, goals, done means, advice summary, and the handoff brief verbatim.
- If `gh` fails (auth, permissions), report the exact error; do not fake success.

Report every artifact path and URL in the final response.
