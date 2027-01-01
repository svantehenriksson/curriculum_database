# Acceptance criteria for Cursor

This is the next engineering milestone, not a claim that the included provisional renderer already passes every item.

## Phase 1 — Five reference spreads

- Parse the five Markdown files without custom per-chapter code. Reuse shared page and semantic-block templates.
- Render all five as ten A4 pages and five A3 review spreads. For parity starting at 2, left/right must be 2–3, 4–5, 6–7, 8–9, 10–11. Never output two pages stacked vertically when spread export was requested.
- No missing, cut-off, stretched or overlapping content. For math, verify aligned equals signs, operation column, unit rendering, decimal comma and special characters.
- Font sizes and color palette come from theme settings. Body must stay readable. Certain content may need author-controlled reflow/splitting; do not silently shrink or truncate.
- Inspect the left/right pair at actual print size, not only thumbnails. A sensible visual reference is output/laura-layout-proof.pdf, not a pixel-match target. It is an independent visual proof with some artistic differences.
- Reference screenshots are useful for component proportions and content order, not definitive typography.
- Produce solutions separately. Verify 3 + 3 + 2 + 3 + 5 = 16 exercises in this set, each with a matching ID and one solution, none present in student output.
- Verify every asset path and effective render resolution. Inspect diagrams: in Laura's main schematic check exact linear factor ten; in the exercise graphic check labels, dimensions and answer keys.
- Render equations as real mathematical formulas; where possible PDF text and vector elements remain searchable/editable. Do not flatten the pages into images.
- Keep Markdown files readable after any tool-driven edit. No need for authors to edit a JSON blob.

## Phase 2 — Ten spreads / twenty pages

Extend with five new topics using the same engine, not five new page implementations. Suggested choices: rectangle/square; parallelogram/trapezoid; circle; Pythagoras; prism/cube. The initial reference pack itself is the first ten pages.

Stress-test:
- long heading and dense equation;
- no photo, one large photo, two photos and a technical diagram;
- a short spread with natural whitespace, a full practice page with many parts, and a right continuation;
- optional discovery and note blocks;
- overflow intentionally introduced: report exact spread ID, page, last visible/overflowing component and amount of overflow. Ideally flag whole components before printing.
- missing assets, invalid sizes, invisible captions, duplicated IDs, missing solutions, forged/malformed fences, unsupported attributes, invalid math.
- check that a theme change affects every spread consistently, with content unchanged.

## Exports

1. A4 single-page PDF (reader/printer order, no crop marks initially).
2. A3 facing PDF (visual review), two pages side-by-side exactly.
3. Browser preview, with page/spread view and fast rerender.
4. Separate solutions export keyed by exercise ID and printed number.
5. Optional future IDML only after the above works.

Use a consistent renderer if possible. Ensure browser print waits for fonts, MathML/KaTeX and image load. For A4 export, page geometry must not be altered to squeeze onto a sheet; for A3 export, spread must not span two physical PDF pages. Test PDF dimensions and physical page count automatically.

## Done means

Cursor can add one new manuscript, put its illustrations in assets, add it to the manifest and render it without writing new layout code. The author can change the text in Markdown, tune a figure width, or change global color/font settings and regenerate reliably. Major editorial problems remain visible rather than hidden by automation.
