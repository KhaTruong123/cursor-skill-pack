# Install on the work laptop (Cursor)

Cursor loads skills from a `skills` folder in your home directory, and it also looks inside subfolders. So you can put
this whole repo, or only the role folders you want, under that folder.

| System | Skill folder |
| --- | --- |
| macOS / Linux | `~/.cursor/skills/` |
| Windows | `%USERPROFILE%\.cursor\skills\` (for example `C:\Users\<you>\.cursor\skills\`) |

Create the folder if it does not exist yet.

Before you start: this repo is private. Check with IT that you may download it on the work laptop, and check the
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

To update later, download the ZIP again and replace the folders.

## Check that it works

1. Quit Cursor fully and open it again.
2. Open **Cursor Settings**, then **Rules** (skills are listed there, under Skills).
3. You should see names such as `ak-scenario`, `ak-plan` and `ak-mermaidjs-v11`.
4. In chat, try: "Use the ak-scenario skill to list edge cases for a refund request form."

If no skill shows up:

- Check the path. Each skill must end up as `<skill folder>/.../<skill-name>/SKILL.md`.
- Check that the folder name and the `name:` line at the top of `SKILL.md` are the same.
- Some Cursor versions only show skills in Agent mode. Switch the chat to Agent.

## Use in one project only (optional)

Instead of the home folder, you can copy skills into a project at `<project>/.cursor/skills/`. They then load only in
that project.

## What is not included

No scripts, with one optional exception. Every step in these skills is something the Cursor assistant does by reading
and writing text files, so nothing needs Python, Node or admin rights.

The exception is `solution-design/ak-tech-graph/scripts/generate-from-template.py`. It draws an SVG diagram from a
JSON description. It uses only the Python standard library: no `pip install`, no network, no other programs. You
can skip it, and the skill still works by writing the SVG by hand.

To use it on macOS, check that you have Python 3.10 or newer at `/usr/local/bin/python3`:

```bash
/usr/local/bin/python3 --version
```

Always run the script with `-I`, which makes Python ignore installed packages and files in the current folder:

```bash
/usr/local/bin/python3 -I ~/.cursor/skills/cursor-skill-pack/solution-design/ak-tech-graph/scripts/generate-from-template.py flowchart ./test.svg '{"title":"Test","nodes":[{"id":"a","label":"Start","x":80,"y":120,"width":160,"height":60}]}'
```

Open `test.svg` in Safari to see the result. In Cursor, keep auto-run of terminal commands off, so you approve each run.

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
