# TAJUA! design specification — proposed v0.1

## Intent

The series should look like a thoughtfully illustrated, serious but inviting mathematics textbook. The author values narrative motivation, clear mathematical reasoning, visually useful illustrations, a low-clutter page, and increasingly independent exercises. The existing drafts establish the direction: white paper, burgundy headings, a thin heading rule, panoramic or paired illustrations, generous whitespace, understated tinted calculation and definition boxes, and a facing exercise page.

The references are not final designs. It is more important to obtain a coherent, legible printed textbook than to match every PDF pixel.

## 1. Page geometry

| Property | Proposed standard |
|---|---|
| Individual page trim | A4 portrait, 210 × 297 mm |
| Facing spread | A3 landscape, 420 × 297 mm, with real page boundaries at 210 mm |
| Inside (gutter-side) margin | 13 mm each page, mirrored |
| Outside margin | 12 mm |
| Top margin | 11 mm |
| Bottom margin | 14 mm, excluding folio |
| Content width | 185 mm |
| Main content height | 272 mm |
| Columns | Default one main column **per page**; optional two equal columns inside a component |
| Column gap | 3 mm |
| Vertical spacing | 1.5 mm base increment; use 3 or 4.5 mm for larger semantic breaks |
| Folios | small burgundy 9 pt, outside bottom corners, automatically numbered |
| Gutter rule | Very light hairline in preview only; omit in final print pages |

The A3 spread is a review/export view, not a giant single-page data model. The printed book must export separate A4 pages in reading order. Even-numbered pages on the left, odd on the right, with a cover or front matter handling parity. The sample starts at logical page 2. No manual imposition or folding at this stage.

Never conflate a two-column A4 page with a two-page A3 spread. References 02 and 03 were A4 landscape spreads (effectively A5 leaves): normalize rather than preserve their sizes. Do not hide overflowing content behind the folio, crop it, or shrink the complete page.

Bleed: initial white-margin design needs no bleed. Add configurable printer-specific trim/bleed settings later; do not assume any specific printing company's requirements.

## 2. Visual identity

The canonical starting tokens are in theme.yaml. These are design proposals informed by the references, not values recovered from a professional style guide.

- Body face: Lato regular; fallback Arial, then sans-serif. Use Lato Bold for emphasis and headings. The Lato reference font files and their OFL notice are included in assets/fonts/. Embed the selected, appropriately licensed font in exported print PDFs. Check font fallback during rendering.
- Body: 11.5 pt, line height 1.26 (about 14.5 pt); avoid body below 11 pt for the first print test.
- Page heading: 22 pt bold burgundy, left-aligned; underline a 100 mm portion of the page, 0.6 pt, with a short gap.
- Second-level heading: 14 pt bold burgundy; exercise subheading: 12 pt bold ink.
- Numbers and formula results: burgundy; display math around 16 pt, multi-line examples 14 pt. Use a proper math renderer with clear fractions, aligned equalities and readable symbols.
- Ink: #222126; burgundy: #620D3C; muted: #676568; separators: #D9D4D7. Avoid excessive accent colors.
- Soft formula card: #F1F5F6; definition card: #F5F1EE; note card: #EDF3F5; radius 2 mm, padding 3 mm. Boxes expand to actual content rather than being tall fixed-size blocks.
- Captions: 9.5 pt, muted gray, line height 1.2. Labels in diagrams at least 9 pt at final print scale (larger where possible).
- All meaningful type should remain searchable and selectable in the PDF. Preserve vector line art and math where practical; never output a page as a raster screenshot.

The reference headings vary between 17–23 pt and between Lato, Arial, Helvetica and DejaVu Sans. Commonize rather than keep those variations. The burgundy values vary from #571240 and #5C0838 to #681747 and #660D3A; the chosen #620D3C is intentionally a compromise.

## 3. Template A — Theory page

One vertically flowing content area. A typical story-based theory page:

1. Main heading (exactly one, mandatory).
2. Lead paragraph with one well-posed question or reason to investigate.
3. One large scene or a pair of related illustrations.
4. Explanation bridging the scene to an abstract representation.
5. Diagram, formula, or worked example.
6. Interpretation of the solution in the original context.
7. Small definition/summary box when there is a genuine rule worth remembering.

Flexible ordering below the heading is desirable. Abstract topics may place the equation first and illustrate several interpretations. Do not invent a story for every concept. A proof or insight can be the motivation instead. Don't force every page to use every component.

## 4. Template B — Practice page

A typical facing page begins with the recurring heading **Kokeile itse** (same wording and typography; no exclamation point, consistent with the source). Follow with ordered exercises. Exercise numbers are generated, restarting at 1 per spread. Each may contain an optional bold heading, a problem statement, ordinary a/b/c subparts, equations, a figure or an optional hint. Number column 7 mm wide; body blocks align consistently, separated by light hairlines where appropriate.

Student work goes in a notebook by default. Insert answer space only for actual workbook-like activities; avoid ruled filler for all tasks. Difficulty is authoring metadata (1 foundation, 2 application, 3 reasoning/extension), not printed by default.

Use progressively deeper tasks:
- recognition and direct calculation;
- independent selection of a method;
- authentic application / model assumptions;
- explanation or investigation.

Do not require all four categories in every exercise set. In particular do not substitute a contrived narrative for meaningful mathematical practice. The Laura reference contains five excellent types of task: missing sides, contextual transfer, time dependence, field measurement, and model validity.

## 5. Theory continuation composition

Two of the four Jaska spreads use the right page partly for theory. Support this as a variant using the same two page templates:

- Top of right page: continuation containing one or more explanatory blocks or worked examples.
- Then a burgundy section divider and smaller heading Kokeile itse.
- Then the same exercise components as usual.

In standard spreads, the full-size top title Kokeile itse aligns with the theory title. In the continuation variant, it is deliberately a section title. Do not force exercises onto a new page simply to preserve symmetry.

## 6. Component rules

| Component | Required content | Visual rule |
|---|---|---|
| Title | Clear subject-specific text | 22 pt burgundy, consistent underline |
| Paragraph | Human-readable prose | Normal body, no box; minimal bold |
| Figure | Source, meaningful alt text | Contain by default; optional human caption |
| Figure row | Two images, or figures + short captions | Equal flexible columns, 3 mm gap, top-align; comparable heights only if natural |
| Formula | One display expression; optional label/unit | Soft cool tint, label left, formula prominent center/right, unit separate when applicable |
| Worked example | Title, steps/argument, result, check or interpretation | Cool tint or clean unboxed step sequence; card height follows content |
| Equation operations | Aligned math and operation column | One equality per line, align equals signs; operation marker at right; no misleading arrows or operations |
| Definition | Title and concise accurate definition | Warm neutral box, restrained burgundy title |
| Note/hint | Helpful qualification | Muted tint, small title optional; no unnecessary filler |
| Exercise | Stable ID, difficulty, question, separately marked solution | Number generated, optional heading; no answer printed |
| Continuation | Theory components before practice title | One contiguous region above separator |

A worked example is not necessarily a rigid form with labeled fields. Its title and check marker are structural; its mathematical steps remain readable Markdown. Use a check that's mathematically relevant (substitution, units, order-of-magnitude, or interpretation). A compact formula card is not required to repeat the example title/check when the surrounding paragraphs supply context.

## 7. Image behavior

- Keep original asset files separate from manuscripts; use stable relative paths. For new assets record provenance, permitted use, source dimensions, and purpose; no online hotlinks in print jobs.
- Default to contain (never distort), max width = content width. Choose width percentages such as 55%, 70%, 100%. For a figure row, width=100% means full *cell*, not full page.
- Explicit crop is permitted for a narrative photograph/illustration only after checking focus, with a stable object position. Never crop technical diagrams, axes, equations, units, arrows, labels, or other instructional information.
- When pairing frames, match visual height when aspect ratios permit. Do not stretch images or use a huge tinted frame around a short image.
- Raster illustrations: preserve useful resolution; aim around 300 ppi at final print size. A larger original source file does not automatically make a good illustration. Warn if effective ppi is too low.
- Vector diagrams: SVG first, do not rasterize if the export backend supports them. Text labels must be readable at final dimensions. Geometric shapes to scale when the lesson relies on relative lengths; otherwise mark explicitly as not to scale.
- Captions are editorial text, not image alt text. Do not print alt descriptions automatically as captions. If there are embedded labels in an imported AI illustration, check them manually; prefer real text and editable SVG for new technical material.
- Decorative art is optional. No need for a stock photo if a clear diagram explains the idea better.

## 8. Series invariants vs creative freedom

**Must be consistent:** trim, mirrored margins, font hierarchy, accent and box styles, rule treatment, folio placement, exercise numbering, math notation, use of local decimal comma, stable chapter/exercise IDs, and meaning of each component.

**Allowed to vary:** amount and ordering of prose, image width, number of exercises, figure arrangement, continuation variant, placement of a meaningful discovery, and the distribution of whitespace.

**Do not standardize:** the excessive empty tinted boxes, duplicated layers, font/size drift, or errors found in the early draft PDFs. Treat all existing prices, images and wording as editorial drafts. Do not use the examples as a claim about actual current fares or ticket prices.

The next visual design iteration should be judged at printed A4 size, not only a zoomed-out monitor view.
