Tajua! — Automated publishing: decisions and next steps
Project notes, 1 January 2027
Why we started
The first textbook spreads (Jaska's algebra chapters and Laura's geometry chapter) were created collaboratively with ChatGPT as individual PDFs. This worked for exploring pedagogy and visual identity, but repeatedly regenerating PDFs for small layout changes was slow and frustrating.

We considered Affinity and InDesign for manual editing and IDML as an editable export format. However, manually assembling every page would defeat much of the advantage of AI-assisted textbook production. We therefore decided, in discussions with ChatGPT and Cursor, to create our own lightweight publishing engine from scratch.
What we have done so far
- Established the principle of separating pedagogical content from page layout.
- Prepared a reference package containing five existing draft spreads, normalized Markdown manuscripts, illustrations, editable geometry diagrams, a visual design specification, theme settings and component rules.
- Identified two main page compositions: theory on the left with Kokeile itse on the right, and a variant with theory continuing onto the right before the exercises.
- Standardized the proposed book format to A4 portrait pages, with A3 landscape facing-spread previews.
- Created a minimal demonstration using Pandoc to parse Markdown, Python to assemble HTML, CSS for layout and MathML for mathematical notation. It generates an HTML preview of ten textbook pages and separates all 16 exercise solutions from the pupil-facing output.
- Created an independent A3 Laura layout proof using ReportLab and PyMuPDF. This is a visual reference, not the output of the final HTML print renderer.
The original PDFs are editorial prototypes, not professionally finalized design masters. The reference package documents visual inconsistencies and some mathematical errors that should not be reproduced.

The package is a starting point for Cursor's implementation, not a finished production engine. The HTML-to-PDF printing pipeline still needs to be tested in a working browser; the state of Cursor's local implementation is separate from the ChatGPT prototype.
Why Markdown rather than JSON?
Our main source files contain long-form pedagogical writing, illustrations, equations and exercises. Markdown is much easier for humans to read, write, review and edit than JSON. It also works well with AI coding agents and Git.

Use Extended Markdown with YAML metadata and structured component blocks. For example:
::: {.formula label="Männyn korkeus"}
$$10\cdot1{,}6=16\ \text{m}$$
:::
This retains the readability of a manuscript while giving the renderer an explicit component type and layout metadata. A parser can convert it to an internal document tree / JSON automatically. JSON remains useful for validation and machine processing, but authors should not need to maintain a separate JSON copy of the book.
Why this file structure?
book/
  manifest.yaml       # ordering of spreads / chapters
  content/*.md        # pedagogical source
  assets/             # illustrations, photos, SVG diagrams
templates/            # page compositions and reusable components
theme.yaml            # typography, colors, spacing, dimensions
renderer/             # parser, layout, preview and exporters
output/               # generated PDFs, HTML and solutions
The exact folder structure may evolve. The important part is separation of concerns:
- The manuscript is independent of the visual design and export format.
- Assets are reusable and replaceable without rewriting the text.
- The manifest controls book order without renaming or editing every chapter.
- Templates and themes define the visual identity once, rather than duplicating layout code for hundreds of pages.
- Generated output is disposable and reproducible; the editable source is authoritative.
- Solutions are encoded alongside the exercises but removed from pupil-facing exports and collected into a separate answer key.
Why vanilla HTML, JavaScript and CSS rather than Paged.js?
We originally considered Paged.js because it adds book-like pagination to HTML. However, our initial design is already organized into explicitly composed pages and facing spreads. Each lesson has a known left and right page, and the illustrations, examples and exercises need deliberate positioning.

Ordinary HTML/CSS and JavaScript are therefore a sensible starting point: simple, easy to inspect and modify with Cursor, fast to preview in a browser, and capable of expressing fixed page dimensions, flexible component layouts and print rules. A browser can export the assembled pages to PDF. JavaScript can measure actual layout, detect overflowing content and eventually implement interactive adjustment.

Paged.js is not used in the existing reference prototype. Reconsider it if we later need sophisticated automatic pagination of continuous manuscripts, running headers, footnotes or other print features that become cumbersome to implement ourselves. Do not introduce it merely for the sake of using a framework.
What we should strive for
1. Working engine: Render the five reference spreads using shared templates, then a 20-page textbook mock-up. No hand-coded individual pages.
2. Fast iteration: Instant browser preview, both single pages and facing spreads. Edit Markdown or replace an image, then regenerate immediately.
3. Reliable visual quality: Consistent typography and math rendering; flexible illustrations; explicit overflow warnings rather than clipping or shrinking everything. Preserve meaningful whitespace and avoid monotonous worksheet-like pages.
4. Print-ready export: Individual A4 pages in reading order, optional A3 spread PDF for review, and a separate solutions PDF. Check fonts, vector diagrams, color, page dimensions, margins and image quality against the printer's requirements.
5. Lightweight visual editing: Eventually allow resizing and positioning images, changing spacing, switching component layouts and adjusting pages visually. Store these changes as persistent layout metadata alongside the source so they survive regeneration.
6. Optional professional publishing integration: Affinity can be useful for covers or exceptional finishing touches. Avoid mandatory PDF re-import and manual correction of every page; that creates divergent source and layout versions. Consider IDML export to Affinity or InDesign if native editable documents become necessary.
The ultimate aim is not merely to make one mathematics textbook. It is to build a repeatable, AI-assisted publishing system that can produce hundreds of pages across mathematics, physics, biology, languages and other subjects while retaining human editorial judgment and consistent quality.