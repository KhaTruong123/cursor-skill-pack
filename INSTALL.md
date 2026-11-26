# Install on the work laptop (Cursor)

Cursor loads skills from a `skills` folder in your home directory, and it also looks inside subfolders. So you can put
this whole repo, or only the role folders you want, under that folder.

| System | Skill folder |
| --- | --- |
| macOS / Linux | `~/.cursor/skills/` |
| Windows | `%USERPROFILE%\.cursor\skills\` (for example `C:\Users\<you>\.cursor\skills\`) |

Create the folder if it does not exist yet.

Before you start: check with IT that you may download it on the work laptop, and check the
AgentKit terms (see `LICENSE-NOTICE.md`).

## Option A: git clone (easy to update)

You need git on the laptop and a sign-in to GitHub (Git asks you to sign in through the browser the first time).

macOS / Linux:

```bash
mkdir -p ~/.cursor/skills
git clone https://github.com/KhaTruong123/cursor-skill-pack.git ~/.cursor/skills/cursor-skill-pack
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.cursor\skills" | Out-Null
git clone https://github.com/KhaTruong123/cursor-skill-pack.git "$env:USERPROFILE\.cursor\skills\cursor-skill-pack"
```

To update later, run `git pull` inside that folder, then restart Cursor.

## Option B: ZIP download (no git needed)

1. Sign in to github.com in the browser.
2. Open `https://github.com/KhaTruong123/cursor-skill-pack`, click **Code**, then **Download ZIP**.
3. Unzip it.
4. Copy the role folders you want (`ba`, `po-pm`, `design`, `solution-design`, `common`) into the skill folder from
   the table above. Example result on Windows: `C:\Users\<you>\.cursor\skills\ba\ak-scenario\SKILL.md`.

Only the HTML page skills, on macOS (after unzipping into `~/Downloads/cursor-skill-pack-main`):

```bash
mkdir -p ~/.cursor/skills
cp -R ~/Downloads/cursor-skill-pack-main/design/html-page-style ~/Downloads/cursor-skill-pack-main/design/html-toc-nav ~/Downloads/cursor-skill-pack-main/design/excalidraw-diagram ~/Downloads/cursor-skill-pack-main/design/hand-diagram ~/.cursor/skills/
```

To update later, download the ZIP again and replace the folders.

## Check that it works

1. Quit Cursor fully and open it again.
2. Open **Cursor Settings**, then **Rules** (skills are listed there, under Skills).
3. You should see names such as `ak-scenario`, `ak-plan` and `ak-mermaidjs-v11`.
4. In chat, try: "Use the ak-scenario skill to list edge cases for a refund request form."
5. More tries for BA and PO work: "Use ak-form-cro to review the fields of a merchant application form", "Use ak-sumup to
   recap what changed in this feature for stakeholders", "Use ak-ask: should refund approval be sync or async?"

If no skill shows up:

- Check the path. Each skill must end up as `<skill folder>/.../<skill-name>/SKILL.md`.
- Check that the folder name and the `name:` line at the top of `SKILL.md` are the same.
- Some Cursor versions only show skills in Agent mode. Switch the chat to Agent.

## Use in one project only (optional)

Instead of the home folder, you can copy skills into a project at `<project>/.cursor/skills/`. They then load only in
that project.

## Check the HTML page skills

1. Quit Cursor fully and open it again. In Agent chat type `/` and look for `html-page-style`, `html-toc-nav` and
   `excalidraw-diagram`.
2. In an empty folder, ask: "Make an HTML page that explains a 4-step leave approval process, with a diagram."
   You should get one `.html` file and one `.excalidraw` file side by side.
3. Open the `.html` file in Chrome. It has a table of contents on the left, a hand-drawn diagram, and under the diagram a
   link to download the `.excalidraw` file.
4. Turn off Wi-Fi and open the page again. Text, font and diagram still show.
5. Open excalidraw.com, menu, Open, pick the `.excalidraw` file. The diagram opens and you can edit it. After you save
   it back (Save to disk, overwrite), ask Cursor to "sync the diagram back into the page".

A finished example: `design/html-page-style/examples/example-page.html` with `examples/kit-flow.excalidraw`.

Optional fallback for older Cursor versions without skills: paste `cursor-rules/html-pages.md` into **User Rules**. It
points the assistant at the three skill files.

## What is not included

The BA and PO skills added on 13/11/2026 (`ak-ask`, `ak-marketing-research`, `ak-project-management`, `ak-form-cro`,
`ak-sumup`) are text only. They need nothing installed.

No scripts, with one optional exception. Every step in these skills is something the Cursor assistant does by reading
and writing text files, so nothing needs Python, Node or admin rights.

The exception is `solution-design/ak-tech-graph/scripts/generate-from-template.py`. It draws an SVG diagram from a
JSON description. It uses only the Python standard library: no `pip install`, no network, no other programs. You
can skip it, and the skill still works by writing the SVG by hand.

Two more optional scripts, same rules (standard library only, no network, no other programs, run with `-I`):

- `design/html-toc-nav/scripts/inject-toc-nav-into-html.py` adds or refreshes the table of contents in HTML files.
- `design/excalidraw-diagram/scripts/excalidraw-tool.py` has three commands:
  - `new spec.json out.excalidraw` builds a full `.excalidraw` file from a short list of boxes, arrows and notes
    (example: `design/excalidraw-diagram/assets/example-spec.json`). It places arrow ends on the box edges, binds
    arrows to boxes so they follow when you drag a box in Excalidraw, and warns when a label is too long for its arrow.
  - `check file.excalidraw` reports broken files: bad JSON, duplicate ids, labels or arrows that point to nothing.
  - `svg file.excalidraw out.svg` exports a hand-drawn style SVG with the font embedded, for slides or documents.
- `design/excalidraw-diagram/scripts/sync-excalidraw-into-html.py` copies each `.excalidraw` file into its page,
  adds the drawing snippet, and runs the same check.

They need only Python 3.8 or newer. Nothing is required: no Playwright, no browser engine, no `pip install`, no
Node. Without Python, the skills still work: the assistant writes the `.excalidraw` JSON itself from
`references/excalidraw-format.md` and pastes the snippet from `assets/` into the page. Only the SVG export has no
script-free path; use Excalidraw's own Export image instead.

Try the diagram tool on macOS (Python from Xcode Command Line Tools is at `/usr/bin/python3`):

```bash
cd ~/Desktop
python3 -I ~/.cursor/skills/excalidraw-diagram/scripts/excalidraw-tool.py new ~/.cursor/skills/excalidraw-diagram/assets/example-spec.json test.excalidraw
python3 -I ~/.cursor/skills/excalidraw-diagram/scripts/excalidraw-tool.py check test.excalidraw
python3 -I ~/.cursor/skills/excalidraw-diagram/scripts/excalidraw-tool.py svg test.excalidraw test.svg
open -a Safari test.svg
```

If you cloned the whole repo instead of copying the three folders, the path is
`~/.cursor/skills/cursor-skill-pack/design/excalidraw-diagram/...`.

The HTML page skills also ship `assets/*.html` snippets with inline CSS and JavaScript. They are not run in Cursor:
they are pasted into the pages the assistant writes and run in your browser when you open the page. They make no
network calls. The diagram snippet embeds the Patrick Hand font as data, so pages work when web fonts are blocked.

To use it on macOS, check that you have Python 3.10 or newer at `/usr/local/bin/python3`:

```bash
/usr/local/bin/python3 --version
```

Always run the script with `-I`, which makes Python ignore installed packages and files in the current folder:

```bash
/usr/local/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/solution-design/ak-tech-graph/scripts/generate-from-template.py flowchart ./test.svg '{"title":"Test","nodes":[{"id":"a","label":"Start","x":80,"y":120,"width":160,"height":60}]}'
```

Open `test.svg` in Safari to see the result. In Cursor, keep auto-run of terminal commands off, so you approve each run.

## Hand-drawn diagrams in HTML pages (hand-diagram)

`design/hand-diagram` draws diagrams as plain SVG written straight into the page, from six ready patterns (flow, layers,
before/after, swimlane, two doors, cases into one rule). Nothing draws them at runtime: no script, no CDN, no Excalidraw.
The Patrick Hand font is embedded in the kit, so the page looks the same with Wi-Fi off. This is the default for
diagrams in HTML pages. `excalidraw-diagram` stays for when you want to edit the drawing in Excalidraw.

Two optional scripts, Python 3.8 or newer, standard library only, no network, run with `-I`:

- `scripts/inject-hand-diagram-kit.py page.html` pastes the kit into the page once (running it again refreshes it).
- `scripts/check-hand-diagram.py page.html` reports text that spills out of a box, overlapping text, missing captions,
  hex colors and dashes. It measures text with the real widths of the embedded font, so no browser is needed. It
  prints `clean` when the page is fine.

Without Python the skill still works: the assistant pastes `assets/hand-diagram-kit.html` by hand and checks widths with
the rule of thumb in `SKILL.md`.

Try it on macOS:

```bash
cp ~/.cursor/skills/cursor-skill-pack/design/html-page-style/assets/page-template.html ~/Desktop/hd-test.html
/usr/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/design/hand-diagram/scripts/inject-hand-diagram-kit.py ~/Desktop/hd-test.html
/usr/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/design/hand-diagram/scripts/check-hand-diagram.py ~/Desktop/hd-test.html
```

Then in Cursor ask: "Use hand-diagram to add a before/after diagram of the refund flow to ~/Desktop/hd-test.html."
Open the page in Chrome. The diagram shows in the hand font, and the check prints `clean`.

## Review pages with comments (doc-review-html)

`design/doc-review-html` turns a markdown file into a review page: you select text, leave comments, and the assistant
fixes the markdown from them. Unlike the other HTML skills, it needs its scripts. They use only the Python standard
library (Python 3.9 or newer, the one at `/usr/bin/python3` is fine), make no network calls and run with `-I`.

- Keep `doc-review-html` and `html-toc-nav` in the same parent folder. The build looks for the table of contents
  script next to it.
- Comments are saved by a small local server on `127.0.0.1:47615`. The build starts it. It listens only on this
  machine and stops at logout. If background programs are not allowed on the laptop, start it by hand when you review.
- Try it on macOS:

```bash
printf '# Test\n\n## One\n\nHello.\n\n## Two\n\nWorld.\n\n## Three\n\nDone.\n' > ~/Desktop/review-test.md
/usr/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/design/doc-review-html/scripts/build-review-page.py ~/Desktop/review-test.md --round 1 --title "Test"
```

  Open the printed `Open:` link, select a word, add a comment and save. A file `review-test.review-comments.round1.json`
  appears next to the markdown.
- Fonts: pages ask for Space Grotesk, IBM Plex Sans and IBM Plex Mono and fall back to the system font. Nothing is
  downloaded. Install those three free fonts on the laptop for the full look.

## Let Cursor pick the skill (skill router rule)

`cursor-rules/skill-router.md` tells Cursor to read each request, pick one skill from this pack, open its `SKILL.md`
and follow it. It lists all skills with their file paths. Ordinary chat uses no skill. Without the rule, Cursor
still picks skills by their descriptions, but less reliably.

For every project (recommended):

1. Open **Cursor Settings**, then **Rules**.
2. Under **User Rules**, paste the whole content of `cursor-rules/skill-router.md`.
3. Open a new chat and try: "Write BVT scenarios for a merchant sign-up form." The reply should say it uses
   `ak-scenario`.

To copy the file content on macOS:

```bash
pbcopy < ~/.cursor/skills/cursor-skill-pack/cursor-rules/skill-router.md
```

For one project only: copy `cursor-rules/skill-router.mdc` into `<project>/.cursor/rules/`. It has
`alwaysApply: true`, so it loads in every chat of that project. Cursor reads only `.mdc` files in that folder.

```bash
mkdir -p .cursor/rules && cp ~/.cursor/skills/cursor-skill-pack/cursor-rules/skill-router.mdc .cursor/rules/
```

The paths in the rule start at the pack root, so the rule works both when you cloned the repo and when you copied the
role folders. When you add or remove a skill, update the table in both files.

## Reply style: Kelvin Plain (optional)

`cursor-rules/kelvin-plain.md` holds the plain-words reply style. Cursor has no output style setting, so use it as a
User Rule. A User Rule applies to every chat in every project.

1. Open **Cursor Settings**, then **Rules**.
2. Under **User Rules**, paste the whole content of `cursor-rules/kelvin-plain.md`.
3. Open a new chat and check that the replies follow it.

To copy the file content on macOS:

```bash
pbcopy < ~/.cursor/skills/cursor-skill-pack/cursor-rules/kelvin-plain.md
```

When the file changes after a `git pull`, paste it again. Cursor does not reload User Rules from a file.

## Work ledger (keodrive-mini)

Nothing to install beyond the pack. In a Cursor chat, say "hôm nay làm gì" or "ghi việc mới: ...". On first use the
skill creates `~/keodrive-mini/ledger/` and `~/keodrive-mini/priorities.md`. Your work notes stay in that folder, outside
the pack, so a `git pull` of the pack never touches them. Test it by hand:

```bash
/usr/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/common/keodrive-mini/scripts/keodrive-mini.py init
```
