---
name: html-page-style
description: "House style for any HTML page, report, explainer, comparison, research summary or one-pager the user asks for. Calm paper colors, system font, one 760px reading column, real h2 sections, tables in a scroll box, light and dark mode, works offline. Use whenever you write or rewrite an .html file meant for a person to read, and when the user says: làm trang HTML, viết báo cáo HTML, html page, explainer page, make this a page, trang giải thích."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT. Details: `LICENSE-NOTICE.md` at the repo root.

# html-page-style

Pages in this style read like a short memo printed on warm paper. No framework, no CDN, no web fonts, no build step. One self-contained `.html` file that opens by double-click, also with no network.

## Steps

1. Copy `assets/page-template.html` (next to this file) to the target path. Do not retype the CSS. Keep the `<style>` block and the mục lục block at the end exactly as they are.
2. Replace the `<title>`, the `<h1>`, the `.sub` line and the sample sections with the real content.
3. Language follows the user's request. English page: set `<html lang="en">` (the nav title then says "Contents"). Vietnamese page: keep `lang="vi"`.
4. If the page explains a flow, layers, who-does-what or before/after, add a diagram with the `excalidraw-diagram` skill.
5. Open the file in a browser (`open path/to/page.html` on macOS) and check: sections show in the nav on the left, nothing runs off the right edge at phone width, dark mode reads well.

## Writing rules

- Conclusion first. The first `h2` is "Kết luận" / "Summary": one sentence, then 3 to 5 bullets.
- Then one `h2` per area, big picture before detail. End with "Câu hỏi còn mở" / "Open questions" and "Nguồn" / "Sources" when there are any.
- Short sentences, one idea each, active voice with a named subject. Common words. Explain any acronym the first time.
- Bullets over long paragraphs. A table for any comparison of 3+ items across 2+ attributes. Wrap every table in `<div class="tbl">` so it scrolls sideways on a phone.
- Numbers and names exact. Never invent a fact to fill a section; leave the section out.
- No em-dash or en-dash. Use a comma, a colon, or two sentences.
- No buzzwords (seamless, robust, leverage, empower, unlock, world-class). Replace with a number or a concrete fact.
- No decorative boxes, banners, emoji headers, gradients, shadows or cards. The look comes from spacing and the thin rule above each `h2`.
- Use `.ok` / `.warn` spans for a short green or orange word ("Đã thử", "Chưa thử"), never for whole paragraphs.

## Design tokens (already in the template)

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#fffdf8` | `#17191c` | page background |
| `--fg` | `#23262b` | `#e6e8eb` | text |
| `--muted` | `#60666f` | `#a0a6ae` | sub line, captions, sources |
| `--rule` | `#e4ded2` | `#33373d` | rules, table borders |
| `--accent` | `#1f6f8b` | `#7cc0d8` | links, nav highlight |
| `--accent-soft` | `#dcebf0` | `#1e3540` | table header, `code` background |

Layout: `main` max 760px, 16px side padding, body 16px / 1.55, `h1` 24px, `h2` 19px with a 1px rule above, `h3` 16px. Font stack `system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`, code in `"SF Mono", Menlo, Consolas, monospace`. Nothing loads from the internet.

## Do not

- Do not add Mermaid, Tailwind, Bootstrap, Google Fonts or any `<script src=...>` from a CDN. The page must work when the network blocks them.
- Do not split CSS or JS into separate files. One file is the deliverable.
- Do not build headings from `<div>` or `<p>`: the nav only sees real `h1`/`h2`/`h3`.
