---
name: html-toc-nav
description: "Add a table-of-contents nav to an HTML page: sticky collapsible bar on a phone, fixed left sidebar from 820px wide, highlights the section being read, built from the page's own h1/h2/h3 at load time. Use for any HTML page with 3+ sections, and when the user says: thêm mục lục, TOC, table of contents, navigation menu, sidebar mục lục, menu điều hướng."
---

> **Source:** KhaTruong123 (personal skill). **Author:** KhaTruong123. **License:** MIT. Details: `LICENSE-NOTICE.md` at the repo root.

# html-toc-nav

One self-contained block (`assets/toc-nav-snippet.html`: a `<style>` and a `<script>`, about 7 KB) that reads the page headings and builds the nav. No hand-written link list, no network.

## How to apply

Pick the first way that works:

1. **Page made from the `html-page-style` template**: the nav is already in it. Nothing to do.
2. **Python is available** (`python3 --version` prints a version): run
   `python3 -I <this skill folder>/scripts/inject-toc-nav-into-html.py page.html [more.html ...]`
   It is safe to run again: it refreshes the block between `<!-- toc-nav:start -->` and `<!-- toc-nav:end -->`.
3. **No Python**: open `assets/toc-nav-snippet.html`, copy its full content unchanged, and paste it as the last thing before `</body>`. If the page already has a `<!-- toc-nav:start -->` block, replace that block instead of adding a second one. Do not retype or shorten the snippet.

## What it does

- Content root: `[data-toc-root]` if present, else the first of `article`, `main`, `.wrap`, `body`.
- Takes `h1, h2, h3`. A single `h1` is the page title and is left out. Several `h1` become groups labelled "Part N" (change the word with `data-toc-part="Report"` on `<body>`).
- Label = heading text. Override with `data-toc="Short label"`, skip one with `data-toc-skip`.
- Below 820px: sticky bar at the top, collapsed, showing the current section. From 820px: fixed sidebar (200px, 256px from 1180px), page column sits next to it, both centered together.
- Title "Mục lục"; on `<html lang="en">` it says "Contents". Override with `data-toc-title` on `<body>`.
- Colors come from the page tokens `--paper --rule --fg --muted --accent --accent-soft --sans`, with light fallbacks.

## Check

Open the page in a browser. The nav lists the expected sections, a click lands with the heading visible, the highlight follows scrolling, and at phone width the bar collapses without sideways scrolling. Fewer than 3 headings: the nav does not show, which is correct.
