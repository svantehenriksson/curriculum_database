# TAJUA Engine (v0.1)

Reusable, template-based publishing engine scaffold for the TAJUA textbook series.

## Current milestone scope

- Parse the five reference spread manuscripts from `tajua-reference/content/`
- Render reusable theory + practice templates, including right-page continuation variant
- Export:
  - A3 facing spread preview HTML (`preview-spreads-a3.html`)
  - A4 single-page preview HTML (`preview-pages-a4.html`)
  - Solutions-only HTML (`solutions.html`)
- Add overflow detection script to preview outputs (`window.__TAJUA_OVERFLOW__`)
- Optional A4/A3 PDF export with headless Chromium

## Requirements

- Python 3.10+
- Python dependencies:
  - PyYAML
  - lxml
  - pypandoc_binary
- For PDF export: Chromium/Chrome executable in PATH

## Setup with `.venv` (recommended)

From repository root:

```bash
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install PyYAML lxml pypandoc_binary
```

## Run

From repository root:

```bash
set PYTHONPATH=tajua-engine\src
.\.venv\Scripts\python.exe -m tajua_engine --manifest tajua-reference/manifest.yaml --out tajua-engine/output
```

With PDF export:

```bash
set PYTHONPATH=tajua-engine\src
.\.venv\Scripts\python.exe -m tajua_engine --manifest tajua-reference/manifest.yaml --out tajua-engine/output --pdf
```

## Notes

- Manuscript format remains Markdown-first with YAML front matter.
- Solutions are removed from student outputs at render time.
- Exercise IDs are validated for uniqueness across the book.
- This is a first implementation milestone scaffold, not yet a full production system.

