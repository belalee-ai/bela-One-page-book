<p align="center">
  <a href="./README.md">简体中文</a> · <strong>English</strong>
</p>

> **Canonical Standalone Repository**: `bela-one-page-book` is actively hosted here (install directly with `npx skills add belalee-ai/bela-One-page-book --skill bela-one-page-book`).

# bela-One-page-book · One-Page Reading Companion

Turn long books (PDF, EPUB, MOBI, TXT, Markdown) into a calm, interactive **one-page reading web app** with a structured overview, expandable mind map, verifiable quotes with page/chapter citations, a tailored reading roadmap, and built-in original-text highlighting & notes.

[Install Guide](docs/INSTALL.md) · [All Screenshots](docs/screenshots.md) · [Detailed Usage](docs/usage.md) · [Test Matrix](docs/TESTING.md) · [v0.3 Notes](docs/release-0.3.md)

---

## Product Thinking

<table>
<tr>
<td width="33%"><a href="docs/images/product-idea-01-reading-needs.png"><img src="docs/images/product-idea-01-reading-needs.png" alt="Product idea 01: solving too little time and interrupted reading"><br><b>01 · Start Without Overwhelm</b></a></td>
<td width="33%"><a href="docs/images/product-idea-02-reading-flow.png"><img src="docs/images/product-idea-02-reading-flow.png" alt="Product idea 02: overview to question to source text"><br><b>02 · Seamless Reading Loop</b></a></td>
<td width="33%"><a href="docs/images/product-idea-03-feature-map.png"><img src="docs/images/product-idea-03-feature-map.png" alt="Product idea 03: simple primary line with rich supporting tools"><br><b>03 · Simple Core, Rich Shelf</b></a></td>
</tr>
</table>

### Highlight & Annotate Directly Inside Original Books (v0.3)

![PDF annotation panel showing highlighted sentences, saved notes, and timestamps](docs/images/pdf-annotation-note.png)

Open original **PDF, EPUB, MOBI, TXT, or Markdown** files right inside the delivered local reader to highlight passages and take notes; return to the one-page guide to browse all your highlights in one place.

---

## Five Switchable Reading Themes

Switch themes anytime at the top of the page without losing your notes or progress: **Matisse**, **Morandi (default)**, **Vintage Paper**, **Swiss Minimal**, and **Night Study**.

<table>
<tr>
<td align="center"><a href="docs/images/theme-matisse.jpg"><img src="docs/images/theme-matisse.jpg" width="160" alt="Matisse theme"><br>Matisse</a></td>
<td align="center"><a href="docs/images/theme-morandi.jpg"><img src="docs/images/theme-morandi.jpg" width="160" alt="Morandi theme"><br>Morandi</a></td>
<td align="center"><a href="docs/images/theme-vintage.jpg"><img src="docs/images/theme-vintage.jpg" width="160" alt="Vintage Paper theme"><br>Vintage Paper</a></td>
<td align="center"><a href="docs/images/theme-swiss.jpg"><img src="docs/images/theme-swiss.jpg" width="160" alt="Swiss Minimal theme"><br>Swiss Minimal</a></td>
<td align="center"><a href="docs/images/theme-night.jpg"><img src="docs/images/theme-night.jpg" width="160" alt="Night Study dark theme"><br>Night Study</a></td>
</tr>
</table>

> Prototype screenshots above showcase the five color palettes; see [docs/screenshots.md](docs/screenshots.md) for the full 15-shot set and portable v0.3 layout differences.

---

## Quick Install

### Option 1: Paste One Prompt to Your AI Agent (Recommended)
Works with **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Gemini CLI**:

```text
Please install the bela-one-page-book skill from https://github.com/belalee-ai/bela-One-page-book
into the proper skill directory for this tool (keep all scripts, assets, and references, not just SKILL.md).
Verify all files are present and test generating the bundled sample page.
```

### Option 2: Skills CLI

```sh
npx skills add belalee-ai/bela-One-page-book --skill bela-one-page-book --global
```

---

## 4-Step Workflow

<p align="center">
  <img src="docs/images/reading-flow.svg" alt="Install & upload book -> Agent extracts and checks citations -> Read interactively" width="760">
</p>

1. **Install once** via CLI or AI prompt.
2. **Attach your book file locally** (never upload private books to GitHub) and ask:
   > Use `bela-one-page-book` to turn this book into an interactive reading page with overview, mind map, cited quotes, and a reading roadmap.
3. **Receive your portable bundle**: `index.html` (standalone web reader), `guide.md` (plain Markdown), `books.json` (for merging future books into one shelf), plus optional local `reader/` tools for original-book highlighting.
4. **Read on your terms** in desktop Chrome or Edge; progress & highlights auto-save in your browser with one-click JSON backup/restore.

---

## Privacy, Boundaries & Credits

- **Local-only output**: The generated webpage contains zero telemetry and makes no model/API calls; book processing happens solely through the AI assistant you choose.
- **OCR caveat**: Scanned image-only PDFs require OCR before text extraction; DRM-encrypted ebooks are not decrypted.
- **Credits**: Powered by [Mozilla PDF.js](https://github.com/mozilla/pdf.js) and inspired by Hallmark, Apple Design (`emilkowalski/skills`), Humanizer-zh, Koboyo Icons, AntV Infographic, and Ian Xiaohei Illustrations.

---

## Changelog

- **2026-12-14 (Agent Skills Standardization)**: Consolidated the installable skill cleanly under `skills/bela-one-page-book/` (only `SKILL.md`, `assets/`, `references/`, and 3 runtime scripts), moved `INSTALL.md`/`TESTING.md` into `docs/` and dev tests into `tests/`, removed `agents/openai.yaml` and duplicate `distributions/redskill/`, and verified all automated CI tests & CLI install.
- **2026-12-14**: Added English `README.en.md`, language toggle, and updated repository status banner (removed outdated 404 link to `bela-skills`).
- **2026-09-23**: Released v0.3 with multi-format original-book reader & highlighting (PDF/EPUB/MOBI/TXT/MD) and automated cross-platform CI checks.
