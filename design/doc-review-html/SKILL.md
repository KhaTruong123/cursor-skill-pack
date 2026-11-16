---
name: doc-review-html
description: "Build a commentable HTML review page from a markdown document (styled page, table of contents, comment drawer), then read the reader's comments back and fix the source. Use when the user says: review html, tạo bản review, trang review, leave comments on a document, đọc comment review, bật server review, or hands back review comments for a document."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT. Details: `LICENSE-NOTICE.md` at the repo root.

# doc-review-html

A review loop for documents written in markdown. The user opens one HTML page, selects any text that is unclear or wrong, writes a comment, and tells you to read the comments. You fix the markdown and rebuild the page for the next round.

## Setup facts

- `SCRIPTS` = the `scripts` folder next to this `SKILL.md`. Find the real path first (for example `~/.cursor/skills/doc-review-html/scripts` or `~/.cursor/skills/cursor-skill-pack/design/doc-review-html/scripts`).
- The build also needs the `html-toc-nav` skill in the same parent folder (it is in `design/` beside this one).
- Run every script with `/usr/bin/python3 -I`. Standard library only, Python 3.9 or newer, no network, no `pip install`.
- The page uses no web fonts. It asks for IBM Plex Sans, IBM Plex Mono and Space Grotesk and falls back to the system font when they are not installed.

## Rules

- The markdown is the source of truth. Never edit the built `.html`. Always rebuild it.
- One page per source file: `<source-basename>.html` beside the source.
- From round 2 on, the page opens with a "Chỗ đã sửa ở vòng N" before/after table (`--changes`). The build refuses round 2+ without it.
- Comments live in `<source-basename>.review-comments.round<N>.json` beside the page. Never edit or delete that file while a round is open.
- Never guess comments. No json file and nothing pasted means: ask the user whether they have commented yet.
- Page UI is Vietnamese. Chat replies follow the user's language.

## Step 1: Build the page

```bash
/usr/bin/python3 -I "$SCRIPTS/build-review-page.py" "<source.md>" --round 1 --title "<short title>"
```

One command runs four steps: the styled page, the comment drawer (round N), the table of contents, and `review-comment-file-server.py --ensure`. It prints an `Open:` link (`http://127.0.0.1:47615/review?path=...`). Give the user that link, not the bare file.

Then tell the user briefly:

- open the link (`open "<link>"` on macOS);
- how to comment: select text, click "Thêm comment" (or Command+Return), type, click "Lưu". There is also a box for a comment on the whole document;
- every save goes straight into the json file beside the page;
- to hand back, just say "đọc comment review".

### How comments reach the file

A page opened from disk cannot write files, so a small local server does it: `review-comment-file-server.py` on `127.0.0.1:47615` only. It serves `.html` pages inside the home folder that carry the comment layer, and writes only their `.review-comments.round<N>.json` neighbours. Requests from other websites are refused.

- Start when needed: `/usr/bin/python3 -I "$SCRIPTS/review-comment-file-server.py" --ensure` (the build does this). It stops at logout or reboot.
- Optional start at every login: `--install-launch-agent` (undo with `--uninstall-launch-agent`). Ask the user first; on a work laptop, check that background agents are allowed.
- Server off: the page shows a warning and keeps comments in that browser. Once the server is back and the page is reloaded, the comments move into the file.

## Step 2: Read the comments

```bash
/usr/bin/python3 -I "$SCRIPTS/read-review-comments.py" "<source.md>"
```

- Exit code 1 means nothing found. Ask the user to reload the page with the server running, or to paste the comments.
- Check that `round` in the output is the round you expect.

## Step 3: Handle every comment

| Type | Meaning | What to do |
|---|---|---|
| unclear-wording | The reader does not understand the text | Rewrite that passage in the source in plainer words. |
| question | The reader asks something | Answer in chat. If the answer belongs in the document, add it to the source too. |
| disagreement | The reader thinks it is wrong | Check the facts first. If the reader is right, fix the source. If not, keep it and explain why. |
| decision-needed | Only the user can choose | Do not edit. Ask, in one grouped question at the end. |

Edit the source markdown only. Find the passage by `quote` and `section`. `block_id` is only a hint.

## Step 4: Rebuild as round N+1

Write two json files in a temp folder:

- resolved: `[{"quote": "...", "comment": "...", "action": "what you changed or answered", "status": "done"}]`. `status` is `done`, `answered`, `needs-decision` or `declined`.
- changes: `[{"item": "section or line", "before": "old text", "after": "new text"}]`, one entry per real text change. Use `[]` when no text changed.

```bash
/usr/bin/python3 -I "$SCRIPTS/build-review-page.py" "<source.md>" --round <N+1> --resolved "<resolved.json>" --changes "<changes.json>" --title "<same title>"
```

## Step 5: Report in chat

One table: `#`, comment, action, where. Below it: the new page link with its round number, and any decision-needed questions.

## Page look

- Space Grotesk headings, IBM Plex Sans text, IBM Plex Mono for code and table headers (system font when not installed).
- Light grey page, one 760px reading column. Tables sit in a white bordered card and scroll sideways on a phone.
- The first table column is bold. A part in brackets at the end of a first-column cell, like "Debug logs (container logs)", moves to a small grey line under it.
- A "Key: value. Key: value." line right under the title becomes a small grey meta line.
- Light and dark mode follow the system.

## Files

- `scripts/build-review-page.py`: the build. Runs the four steps and enforces `--changes` from round 2.
- `scripts/build-published-review.py`: markdown to the styled page.
- `scripts/build-review-html.py`: the markdown renderer used by the other scripts.
- `scripts/inject-comment-layer.py`: adds or refreshes the comment drawer on any HTML page.
- `scripts/review-comment-file-server.py`: the local server that writes the comment file.
- `scripts/read-review-comments.py`: prints the comments of a page.
- `scripts/review-page-template.html`: shell of the old three-column page, kept for old pages only.
- `assets/comment-layer-snippet.html`: the drawer's CSS and JS. No network calls.
