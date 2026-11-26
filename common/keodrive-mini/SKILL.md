---
name: keodrive-mini
description: "A small work ledger that keeps every open piece of work in one folder, so any new chat can continue it. Says where a piece of work stands, who it waits on and what to do next. Use when the user says: làm tiếp X, X đang ở đâu rồi, hôm nay làm gì, status, còn gì dở, pause, tạm dừng, lưu lại, nhắc tôi, hạn X là ngày, trọng tâm tuần này là, ghi việc mới, or brings news about a piece of work already tracked (a mail, a meeting note, a reply from someone)."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT. Details: `LICENSE-NOTICE.md` at the repo root.

# keodrive-mini

One ledger of the user's open work. The user never has to find an old chat: they open a new chat and say what they want to continue.

This skill has two jobs only:
- **Ledger:** record each piece of work, where it stands, who it waits on and the next step.
- **Coordinator:** when the user wants the work done, pick the skill that does it (from `cursor-rules/skill-router.md`) and hand the ledger item to that skill.

It never does the work itself: no drafting, research, analysis, plans or pages inside this skill.

## Setup facts

- `SCRIPT` = `scripts/keodrive-mini.py` next to this `SKILL.md`. Find the real path first (for example `~/.cursor/skills/cursor-skill-pack/common/keodrive-mini/scripts/keodrive-mini.py`).
- Run it with `/usr/bin/python3 -I "$SCRIPT" <command>`. Standard library only, Python 3.9 or newer, no network.
- The ledger lives OUTSIDE this skill pack: `~/keodrive-mini/ledger/*.md`, one file per item, plus `~/keodrive-mini/priorities.md`. The environment variable `KEODRIVE_MINI_HOME` moves it.
- Never write ledger content into the skill pack folder. The pack may be public; the ledger is work data and stays on this machine only.
- First use: if `~/keodrive-mini/ledger` does not exist, run `init` and say so in one line.

## Item file

Frontmatter: `title, kind (task|explore), status (doing|waiting|todo|sleeping|done|dropped), priority, waiting_on, next, due (YYYY-MM-DD or empty), last_touched (YYYY-MM-DD), sources`.

Body:
- `## Đang ở đâu`: two to four sentences, the current state only. Rewrite it, do not append.
- `## Lịch sử`: one line per change, newest first: `- YYYY-MM-DD: what happened (source)`.
- For `kind: explore` also `## Nghĩ tới đâu`, `## Ý đã loại`, `## Câu hỏi còn mở`.

`next` is always one concrete step, and names who does it ("Anh gửi ...", "Đợi Minh trả lời ...").

Commands:
- `new <slug> <title...>`: creates the file from `assets/item-template.md`. Slug is kebab-case.
- `find <words...>`: items that contain all the words, most recent first. Exit code 1 means none.
- `today [--limit 5]`: the items to look at today, with the reason each is on the list.
- `list [--all]`: every open item.

## 1. "Làm tiếp X" or "X đang ở đâu"

1. `find` with two or three words of X (try Vietnamese and English, a person's name, a ticket number). Two hits: take the most recent and name the other in one line. No hit: ask if this is new work, and offer to create it.
2. Read the file. If `sources` names a file or folder that is open in this workspace and checking is cheap, check it now instead of trusting the ledger.
3. Answer short, in this order:
   - **Đang ở đâu:** one or two sentences.
   - **Đợi ai:** the person, and since when.
   - **Làm gì tiếp:** the user's own step first, then other people's.
   - **Rủi ro:** only if there is one.
   Then name the skill that would do the next step, in one line, and offer to hand it over.
4. Write back what you learned: `status`, `waiting_on`, `next`, `last_touched`, "Đang ở đâu", and one "Lịch sử" line.

## 2. News about an item (a pasted mail, meeting notes, a reply)

It is section 1, not a new item. Find the item first, read the news, answer in the section 1 shape, then write back. Record only what changed (status, who it waits on, next step, dates). If the news calls for work (a reply, a prep note, an analysis), do not do it here: name the skill and hand it over, as in section 8.

## 3. "Hôm nay làm gì", "status", "còn gì dở"

Run `today`. Answer with those items only (at most 5), each as two lines: the title and why it is on the list; the user's next step. End with the line the script prints about the other items. Offer the full list (`list`) only if asked.

## 4. "Pause", "tạm dừng", "lưu lại"

Write the state of the work in this chat into its item now. Create the item with `new` if it does not exist and a next step is owed. For an `explore` item, record the thinking so far, ideas dropped and open questions. Reply with one line saying what was saved.

## 5. "Nhắc tôi", deadlines

This skill cannot send a message later: Cursor only runs while the user is chatting. So:
- Write the date into `due` and the reminder text into `next`. `today` puts the item at the top from 3 days before the date, and marks it "quá hạn" after.
- Say in one line that the reminder shows when the user asks "hôm nay làm gì", and suggest a calendar entry for anything that must not be missed.

## 6. "Trọng tâm tuần này là ..."

Write it under `## Tuần này` in `~/keodrive-mini/priorities.md`, with the matching item slugs in backticks (for example `` `refund-approval-flow` ``), and set `updated:`. `today` ranks those items above other open items. A standing rule goes under `## Luật đã nói` with the date. Confirm in one line.

## 7. Close or drop

"Xong X", "bỏ X": set `status: done` or `dropped`, rewrite `next` to "Không còn việc.", add a "Lịch sử" line. "Ngủ X": `status: sleeping`.

## 8. Hand-off: the user says "làm đi", "làm tiếp" or asks for the work itself

1. Pick ONE skill from `cursor-rules/skill-router.md` that fits the next step. If none fits, say so and work without a skill.
2. Say in one line: which skill, and which ledger item it works on.
3. Open that skill's `SKILL.md` and follow it, with the ledger item (its "Đang ở đâu", `next` and `sources`) as the context.
4. When that skill finishes, come back to the ledger: write the result path into `sources`, update `next`, `status`, `last_touched`, and add a "Lịch sử" line.

## Rules

- Reply in the user's language. Plain words, short sentences, conclusion first.
- Never use the long dashes "—" or "–" in replies or in ledger files.
- Change only files inside `~/keodrive-mini/`. Never edit the skill pack from this skill.
- Never put passwords, keys, tokens or customer personal data into the ledger. Write "see <system> ticket 123" instead.
- Work on an item always goes through section 8. This skill only reads and writes the ledger and chooses who does the work.
