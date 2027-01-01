# Authoring specification — Markdown first

## Rationale

Use plain Markdown with a small, deliberately constrained extension, plus YAML front matter. Authors get readable prose, familiar headings, figures, lists and math. The compiler gets typed blocks, metadata and explicit page assignment. Avoid manually authored JSON for entire textbooks: escaping LaTeX and line breaks and editing reordered blocks is needless friction. JSON is appropriate for the generated AST and for schema validation after parsing. YAML is convenient for theme/manifest settings.

This is a proposed contract. The sample renderer uses Pandoc-compatible fenced divs and the math-dollar extension; Cursor can use Pandoc or implement equivalent parsing in the existing application. Do not create a completely ad hoc Markdown dialect if an existing parser already supports equivalent semantics.

## 1. File and page structure

One Markdown file = one facing lesson spread. A manifest lists ordered files. Chapter-level introduction, summary and special page templates can come later. Each file has YAML front matter:

```yaml
---
id: laura-kolmio
title: Kolmio
template: theory-practice
language: fi
---
```

Required fields: unique id (stable ASCII slug); title (human-facing); template (theory-practice or theory-continuation-practice); language (fi initially).

Two outer divs contain the pages. A fenced div opens with at least three colons and attributes inside curly braces; the closing fence has only colons. Use more colons for outer containers and avoid fence collisions. This is a structural construct, not printed text.

```markdown
:::::: {.page .theory}
# Kolmio

Aloittava teksti.

::: {.formula label="Männyn korkeus"}
$$10\cdot1{,}6=16\ \text{m}$$
:::
::::::

:::::: {.page .practice}
# Kokeile itse

:::: {.exercise #kolmio-1 difficulty="1"}
Laske puuttuva sivu.

::: {.solution}
8 cm.
:::
::::
::::::
```

A continuation precedes the practice heading within the right page:

```markdown
:::::: {.page .practice}
:::: {.continuation}
## Ratkaistaan yhtälö

::: {.example title="Ratkaisu"}
$$5x=20$$

$$x=4$$

[check: $5\cdot4=20$.]
:::
::::

# Kokeile itse

... exercise blocks ...
::::::
```

The canonical author text is that one file per spread. Do not maintain a manually synchronized JSON copy. A visual editor may manipulate the normalized AST and emit Markdown later, but must round-trip without stripping content.

## 2. Ordinary Markdown

- # is the printed page or practice heading.
- ## is a theory subsection; ### is an exercise heading inside its exercise. Avoid arbitrary heading depth.
- Paragraphs are separated by a blank line. Use **bold** sparsely.
- Use ordinary ordered/unordered lists and a), b), c) subparts. A parser accepting alphabetic lists should preserve their labels.
- Standard inline links may be used, but the print exporter must turn URLs into appropriate footnotes or noninteractive labels if required.
- Use inline math between single dollars and display math between double dollars. Use standard TeX math, not Unicode art as a substitute for fractions. Finnish decimal comma in math: e.g. `$0{,}15x$`. Use \cdot for multiplication when explicit, a real minus in typeset math, and units with correct spacing. The reference renderer uses MathML; the production renderer may use KaTeX, MathJax or another appropriate backend.
- For multi-step equations use an aligned environment. The operation column is part of the mathematical content; do not let auto line wrapping misalign it.

```markdown
$$\begin{aligned}
5x-4&=16 &&\mid\,+4\\
5x&=20 &&\mid\,/5\\
x&=4
\end{aligned}$$
```

## 3. Reusable components

### Figure and figure row

```markdown
:::: {.figure-row}
::: {.figure}
![Laura mummolan pihalla](../assets/laura-garden.jpg){width=100%}
:::
::: {.figure}
![Laura mittaa varjoa](../assets/laura-measuring.jpg){width=100%}

[caption: Mittaus tehdään samaan aikaan.]
:::
::::
```

A normal image can also be used outside a container. Alt text is required; width defaults to 100% and refers to parent content/cell. Cap widths to valid values. `[caption: …]` alone on a line is an author-friendly special marker; the parser normalizes it to a caption block. A `.figure .soft` style is available for explanatory panels, not required for every figure. Do not interpret arbitrary bracketed sentences as captions.

Proposed future attributes: fit=contain or crop; height/max-height (in explicit units), focal point; only implement once needed. Default contain and natural aspect ratio.

### Formula

```markdown
::: {.formula label="Jaska tienaa" unit="€"}
$$0{,}15x-2{,}80$$
:::
```

One expression; label and unit optional. Label explains meaning, not a decorative badge. Units belong either to the formula or the right-side unit slot, not both.

### Worked example

```markdown
::: {.example title="Männyn korkeus"}
Männyn varjo on 20 m ja Lauran varjo 2 m.

$$20/2=10$$

$$10\cdot1{,}6=16\ \text{m}$$

[check: $16/20=1{,}6/2$.]
:::
```

Title, explanation/steps, conclusion, and a check or interpretation are required for new worked examples. Markdown's expressiveness handles steps rather than forcing each into a JSON field. `[check: …]` is a whole-line marker normalized to a check component. It renders with automatic label Tarkistus. For an informal example, a meaningful interpretation of the computed result can serve as the check.

### Definition / note

```markdown
::: {.definition title="Muuttuja"}
$x$ tarkoittaa tässä tölkkien määrää.
:::

::: {.note title="Pohdi"}
Mikä muuttuu, jos Jaska maksaa myös pääsylipusta?
:::
```

Definition requires title and meaningful statement. Note or hint may omit title and can appear inside an exercise or page.

### Exercise

```markdown
:::: {.exercise #kolmio-2 difficulty="2"}
### Mummolan pihalla

Aurinko paistaa samasta suunnasta kuin Lauran esimerkissä.

a) Omenapuun varjo on 5 m. Kuinka korkea puu on?

b) Lipputangon varjo on 10 m. Kuinka korkea tanko on?

::: {.solution}
a) 4 m. b) 8 m.
:::
::::
```

Stable ID and difficulty are metadata. Title optional. The whole student-visible question is normal Markdown, including figures and subparts. Solution is a single explicit child block; it can contain math, prose and images.

**Never expose solutions in the student HTML/PDF**, including hidden DOM, CSS-hidden metadata, or accessibility text. Strip solution nodes before producing pupil-facing output. Separate solution export uses the same exercise IDs and generated numbers.

A future `.answer-space` or `.hint` could be defined when needed. They should not create meaningless white boxes. A hint can currently use a note with title Vihje.

## 4. Parsing/validation architecture

Parse Markdown to an AST. Normalize the small number of fenced div types and whole-line markers into internal typed nodes. Use the document tree (JSON in memory if convenient) rather than parsing HTML by regex. Validate before layout:

- two top-level page containers, theory then practice;
- one page heading on theory; one Kokeile itse heading on practice, with an optional preceding continuation;
- only permitted block types in each context;
- unique spread IDs and exercise IDs across the book;
- exactly one solution per exercise, not nested elsewhere;
- valid difficulty, valid relative asset paths, no traversal beyond allowed assets directory;
- figure row: two items initially; no missing images or unknown width/crop attrs;
- formula: exactly one display expression;
- worked example: title, substantive steps, check/interpretation;
- valid math syntax, correct references and page parity;
- reject unsupported attributes/types rather than silently discarding them.

See block-contract.yaml for the first declarative contract; it is not an implemented JSON Schema validator. The small renderer validates a subset (structure, links and solutions). Cursor should implement the remainder as appropriate for the actual parser and architecture.

## 5. Golden examples in this pack

- 01-lausekkeet.md: rich photo + infographic, formula card with label/unit, substitution example, exercise with figure pair.
- 02-vakiotermi.md: single image, costs, worked example, definition, note, travel exercises.
- 03-yhtalo.md: story -> equation -> right continuation -> worked solution -> exercises.
- 04-abstrakti.md: multiple interpretable visualizations of one abstract equation; aligned operations; continuation.
- 05-kolmio.md: narrative, two photos, a scale-correct diagram, compact formula and definition, five increasingly independent tasks.

All are adaptations for the reference system, not verbatim transcriptions. Corrections and deviations are documented in REFERENCE_AUDIT.md.
