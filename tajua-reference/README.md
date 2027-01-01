# TAJUA! — Reference pack for Cursor

**Version:** 0.1, editorial prototype / 1 January 2027

## What we are trying to build

A small, repeatable textbook publishing system, not a bespoke PDF for each lesson. The author's content should be easy to read, edit and review in plain Markdown. A parser creates a structured document tree; a renderer applies a reusable theme, page templates and components. JSON is useful internally, not as the primary manuscript format.

The five original spreads were made by the author in collaboration with ChatGPT. They are **drafts, not professionally typeset masters**. Preserve their visual language and pedagogical intentions, but do not replicate inconsistent font sizes, overfull/empty boxes, duplicated layers, errors, or arbitrary spacing.

## Start here

1. Read [DESIGN_SPEC.md](DESIGN_SPEC.md) and [MANUSCRIPT_SPEC.md](MANUSCRIPT_SPEC.md).
2. View the five original draft screenshots under `references/`. See [REFERENCE_AUDIT.md](REFERENCE_AUDIT.md) for what to keep/change.
3. Read the five Finnish Markdown manuscripts in `content/`. **05-kolmio.md is the main golden example**, 01 and 02 are standard algebra spreads, 03 and 04 test theory continuing onto the right.
4. View `output/laura-layout-proof.pdf`, generated separately from the normalized manuscript as an A3 visual reference. It is a provisional design target, not a final print master.
5. Open `output/demo-spreads.html` in a browser after extracting the entire ZIP. This is a generated ten-page browser preview; its CSS pagination has not been visually verified in Chromium here. It contains actual content, not placeholder mockups. `output/solutions.html` is separate.
6. Read [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), then adapt the ideas into the existing Cursor codebase. Do not blindly replace your architecture with the small demonstrator.

## Package structure

```
tajua-reference/
  README.md
  DESIGN_SPEC.md
  MANUSCRIPT_SPEC.md
  REFERENCE_AUDIT.md
  ACCEPTANCE_CRITERIA.md
  theme.yaml                    canonical starter design tokens
  manifest.yaml                 example book order
  block-contract.yaml           proposed declarative validation contract
  content/                      editable source .md files
  assets/                       extracted illustrations and new geometry SVGs
  references/                   five original draft spread screenshots
  templates/spread.css          provisional shared CSS (not five hardcoded pages)
  render_demo.py                Pandoc -> normalized document tree -> HTML
  render_laura_pdf.py            independent PDF visual proof, not CSS printing
  output/
    demo-spreads.html
    solutions.html
    laura-layout-proof.pdf
```

The demonstrations derive from the same five Markdown manuscripts. The PDF proof uses a separate, intentionally limited renderer of the Laura HTML structure because the execution environment lacked a working Chromium binary. Assets containing old baked-in captions/text are draft inputs and should be checked or replaced before printing, especially the cycling panels and deposit-price diagram.

### Run locally

Dependencies for the reference HTML: Python 3, PyYAML, lxml, Pandoc 3.x. Install the two Python libraries using your environment's package manager. In your own project you can use Node or another CommonMark parser rather than Pandoc; the Markdown contract is the portable part.

```bash
python render_demo.py
# Optional, needs a working Chromium/Chrome:
python render_demo.py --pdf
```

The optional PDF flag is a starting point only. In production, use the browser's real layout measurements, validate overflow, wait for fonts/images, and implement both A4 single-page and A3 spread exports. The demonstration does not yet implement these production guarantees.

The separate Laura proof script is included for reproducibility on this execution environment; it also needs ReportLab, PyMuPDF, Inkscape. Lato font files and their OFL notice are included in assets/fonts/ for consistent rendering. It is not a request for Cursor to maintain two renderers.

## Implementation direction

Start with the manuscript schema and two page templates. Make the continuation variant an allowed composition of the same components, not a third custom layout. Once these five spreads work, build ten spreads (20 A4 pages) in the real renderer and exercise the acceptance criteria. Do not invest in IDML or a sophisticated WYSIWYG editor until the basic content/layout separation works reliably.

Prefer meaningful pedagogical content and deliberate layouts over decoration. The student-facing book is in Finnish. This engineering handoff is in English.
