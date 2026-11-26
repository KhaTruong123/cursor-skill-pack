---
name: html-page-style
description: "House style for any HTML page, report, explainer, comparison, research summary or one-pager the user asks for. Light grey page, Space Grotesk and IBM Plex fonts with system fallback, one 760px reading column, real h2 sections, tables in a white card that scrolls, light and dark mode, works offline. Use whenever you write or rewrite an .html file meant for a person to read, and when the user says: làm trang HTML, viết báo cáo HTML, html page, explainer page, make this a page, trang giải thích."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT. Details: `LICENSE-NOTICE.md` at the repo root.

# html-page-style

Pages in this style look like a clean product page: light grey background, bold display headings, tables in a white card. No framework, no CDN, no web fonts loaded from the internet, no build step. One self-contained `.html` file that opens by double-click, also with no network.

## Steps

1. Copy `assets/page-template.html` (next to this file) to the target path. Do not retype the CSS. Keep the `<style>` block and the mục lục block at the end exactly as they are.
2. Replace the `<title>`, the `<h1>`, the `.sub` line and the sample sections with the real content.
3. Language follows the user's request. English page: set `<html lang="en">` (the nav title then says "Contents"). Vietnamese page: keep `lang="vi"`.
4. If the page explains a flow, layers, who-does-what or before/after, add a diagram with the `hand-diagram` skill (or `excalidraw-diagram` when the user wants to edit it in Excalidraw).
5. Open the file in a browser (`open path/to/page.html` on macOS) and check: sections show in the nav on the left, nothing runs off the right edge at phone width, dark mode reads well.

## Writing rules

- Conclusion first. The first `h2` is "Kết luận" / "Summary": one sentence, then 3 to 5 bullets.
- Then one `h2` per area, big picture before detail. End with "Câu hỏi còn mở" / "Open questions" and "Nguồn" / "Sources" when there are any.
- Short sentences, one idea each, active voice with a named subject. Common words. Explain any acronym the first time.
- Bullets over long paragraphs. A table for any comparison of 3+ items across 2+ attributes. Wrap every table in `<div class="tbl">` so it scrolls sideways on a phone.
- Numbers and names exact. Never invent a fact to fill a section; leave the section out.
- No em-dash or en-dash. Use a comma, a colon, or two sentences.
- No buzzwords (seamless, robust, leverage, empower, unlock, world-class). Replace with a number or a concrete fact.
- No banners, emoji headers, gradients or shadows. The only card is the white box around tables (and `pre`). Section spacing does the rest; `h2` has no rule above it.
- In a table, the first column is bold. Put a short explanation under it as `<span class="note">...</span>`, which shows as a small grey line.
- Use `.ok` / `.warn` spans for a short green or orange word ("Đã thử", "Chưa thử"), never for whole paragraphs.

## Design tokens (already in the template)

| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#f6f7f5` | `#121715` | page background |
| `--surface` | `#ffffff` | `#1a211e` | table card, `pre` |
| `--fg` | `#1c2321` | `#e4ebe8` | text |
| `--muted` | `#5a6662` | `#9aa8a3` | sub line, table headers, captions, sources |
| `--rule` | `#d9dfdc` | `#2e3833` | card borders, lines between table rows |
| `--accent` | `#1f6f5c` | `#6cc4aa` | links, list bullets, nav highlight, `.ok` |
| `--accent-soft` | `#e2efea` | `#1f3a31` | `code` background |
| `--warn` | `#9a5b12` | `#e0a85a` | `.warn` |

Layout: `main` max 760px, 16px side padding, body 16px / 1.6, paragraphs at most 65 characters wide. `h1` 28-38px and `h2` 21px in Space Grotesk, text in IBM Plex Sans, code and table headers (small, uppercase) in IBM Plex Mono. When those fonts are not installed, the page uses the system font. Install them (free, from Google Fonts or IBM) for the full look. Nothing loads from the internet.

## Do not

- Do not add Mermaid, Tailwind, Bootstrap, Google Fonts or any `<script src=...>` from a CDN. The page must work when the network blocks them.
- Do not split CSS or JS into separate files. One file is the deliverable.
- Do not build headings from `<div>` or `<p>`: the nav only sees real `h1`/`h2`/`h3`.
