---
name: diagram-design
description: Draw a clean, consistent figure for this workspace's study material as a standalone SVG — state machine, flowchart, block diagram, tree, layer stack, nested containment, pyramid, Venn, timeline, bit-field layout, Sankey, waterfall, bar chart, line chart or scatter plot. Use when a diagram, figure, chart or plot is asked for, when a topic is visual and should lead with a diagram, or when adding a figure to a knowledge base or study guide. Carries the house colours, type sizes, layout rules and checking scripts.
license: See NOTICE.md
---

# Diagram design — workspace edition

A curated cut of [diagram-design](https://github.com/cathrynlavery/diagram-design) 2.6.192: 15 of
its 54 diagram types, its design rules and its geometry checker, re-skinned to this workspace and
re-targeted from "one HTML page" to "one SVG figure". What was borrowed, changed and left out is in
[`NOTICE.md`](NOTICE.md).

`CLAUDE.md` and `docs/kb-format.md` outrank this file. Where they disagree with it, they win.

---

## 1. Should this be a figure?

Draw when a reader learns more from the picture than from a sentence, a table or a list.

- A list of things → bullets or a table.
- A before/after of attributes → a table.
- One box with a label → write the sentence.
- A relationship, a flow, a structure, a quantity that splits, a trend → draw it.

**The highest-quality move is usually deletion.** A figure is finished when nothing more can be
removed. Aim for a density of about 4 out of 10; past nine boxes it is two figures.

## 2. Where the figure goes

| Destination | What to produce |
|---|---|
| **A tutoring reply** | The figure appears in the conversation, per `CLAUDE.md` ("render diagrams inline in the reply, not as separate files"). Build the SVG in the session's scratch area and show it with whatever the surface offers for rendering a file inline. Never commit a figure made only to explain something in a reply, and never ask the reader to open a repository file to see it. |
| **A knowledge base** | A file at `<subject>/knowledge-base/figures/NN-short-kebab-name.svg`, where `NN` is the number of the topic file that uses it (past papers: `past-papers/figures/<CODE>-<TYPE>-<DATE>-qN.svg`). Reference it as `![what the figure shows](figures/NN-short-kebab-name.svg)`. |
| **A study guide** (`study-guides/*.html`) | The same SVG pasted inline. Prefix **every** `id` in it with the figure's slug — markers too (`07-detector-arrow`) — because every inline figure on the page shares one ID namespace. |

Only SVG is committed. A PNG preview is scratch output; `.gitignore` blocks it.

## 3. Content comes first, and it comes from the notes

These are the workspace's ground rules applied to figures:

- **Never invent.** Every box, state, value and label comes from the knowledge base, the problem
  being worked, or the user. If a slide's figure cannot be interpreted, ask for a screenshot of that
  page; do not fill the gap with something plausible.
- **Teach the corrected form.** If the subject's `_verification-log.md` flags the source figure,
  draw the corrected version and say so in the caption.
- **Check symbols against `_nomenclature.md`.** Where two quantities share a letter, the figure
  spells one out.
- **Verify numbers before drawing them.** A chart or a Sankey plots values that have been computed
  and checked. A balance must balance.
- **Mark anything made up.** A figure whose numbers are only there to show a shape carries the word
  "illustrative" on its face, and "[added]" in its caption if the idea is not in the notes.

## 4. Pick a type

Load the reference for the chosen type before drawing. One figure, one type.

| To show… | Type | Reference |
|---|---|---|
| States, transitions, what triggers each | **State machine** | [type-state.md](references/type-state.md) |
| A procedure with decisions | **Flowchart** | [type-flowchart.md](references/type-flowchart.md) |
| Functional blocks and the paths between them | **Block diagram** | [type-architecture.md](references/type-architecture.md) |
| A classification, parent to children | **Tree** | [type-tree.md](references/type-tree.md) |
| Strictly ordered levels | **Layer stack** | [type-layers.md](references/type-layers.md) |
| One thing inside another | **Nested** | [type-nested.md](references/type-nested.md) |
| A ranked hierarchy or a narrowing | **Pyramid / funnel** | [type-pyramid.md](references/type-pyramid.md) |
| Overlap between sets | **Venn** | [type-venn.md](references/type-venn.md) |
| Events placed in time | **Timeline** | [type-timeline.md](references/type-timeline.md) |
| Which field occupies which bits | **Bit-field layout** | [type-packet-structure.md](references/type-packet-structure.md) |
| A quantity splitting and merging; width is amount | **Sankey** | [type-sankey.md](references/type-sankey.md) |
| A start total walked to an end total by signed steps | **Waterfall** | [type-waterfall.md](references/type-waterfall.md) |
| A few discrete values compared | **Bar chart** | [type-bar.md](references/type-bar.md) |
| A curve or a trend | **Line chart** | [type-line.md](references/type-line.md) |
| Measured points and how they relate | **Scatter plot** | [type-scatter.md](references/type-scatter.md) |

Rules of thumb:

- If a three-column table says the same thing, use the table.
- If two types both seem to fit, choose by the dominant axis and drop the other.

**Not one of these types:** circuit schematics, physical set-ups (tanks, pipes, gates, manometers),
waveforms and timing diagrams, field and vector plots, Karnaugh maps. Draw those as plain technical
figures in the manner of the existing ones under `figures/`. The type references do not apply to
them, but §5–§8 still do: the palette, the type sizes, the grid, the accessible-figure contract and
`check_figure.py`.

## 5. Design rules

Colours, fonts and sizes are named by role everywhere in this skill. The values are in
[`references/style-guide.md`](references/style-guide.md) — read it before writing any SVG.

- **Accent is editorial.** One or two focal elements per figure carry `accent`. Everything else is
  `ink`, `muted` or `soft`.
- **Shape and position carry type; colour carries emphasis.** Colour is never the only signal — the
  figure must still read in greyscale.
- **No shadows, gradients, glows or 3-D.** Borders do the work. Corner radius is 6–8 at most.
- **Legend is a strip along the bottom**, never floating inside the drawing, and it names every
  treatment used and nothing else.
- **Draw order:** paper → zones → arrows → arrow labels → boxes → box text → legend.

### Connector rules — all six, always

The long form, with markup, is in [`references/primitives-core.md`](references/primitives-core.md).

1. **Orthogonal only.** A connector between boxes that do not share an x or a y is a rounded
   right-angle elbow (`r=8`). A straight line is for ends that share an axis. Diagonals fail.
2. **Label gap.** Every arrow label sits on an opaque `paper` mask, 6–10px clear of its stroke,
   beside a vertical segment and never on the line. At most 14 characters, capitals.
3. **No overlaps.** No two connectors share a stroke. Offset parallel runs by 12px or more; use a
   bridge at a single crossing.
4. **Fan the attach points.** Connectors on one edge of a box each get their own point, 12px or
   more apart, at least 8px from a corner.
5. **No transit behind a box** that is not an end of the connector. Reroute.
6. **A label mask must not overlap a box drawn after it.**

Curved transitions in a state machine, Sankey ribbons and chart lines are the documented
exceptions; their type references say how.

### Layout and budget

Box origins, sizes, gaps and padding sit on a 4px grid. The limits — nine boxes, twelve arrows, two
accents, and the per-type rows — are in [`references/layout-budget.md`](references/layout-budget.md).
Over budget means two figures, never smaller type.

### Canvas and type

Figures are shown about 800px wide, so the canvas is narrow: `viewBox="0 0 640 H"` with
`width="800"`. Charts use the house chart frame. Both, and the symbol and subscript rules for
lettering quantities inside a figure, are in the style guide. Nothing may render below 8.5px.

## 6. Every figure is an accessible figure

1. `<svg>` carries `role="img"` and `aria-labelledby` naming its `<title>` and `<desc>`.
2. `<title>` is the first child, before `<defs>`.
3. IDs are `<slug>-title` and `<slug>-desc`, the slug matching the file name. Never bare `title`.
4. `<title>` is the subject's short name, 60 characters or fewer.
5. `<desc>` is one sentence about the content, not the shapes. It doubles as the alt text.
6. No scripts, no external images, no web fonts. The file stands alone.

## 7. Workflow

1. **Plan, in one line.** State the type, what the figure will show, what the accent will mark, and
   anything the budget forces out. If the request already pins all of that, say it and carry on.
2. **Copy a template.** `assets/template.svg` for a structural figure, `assets/template-chart.svg`
   for a chart. Replace the slug, `<title>`, `<desc>` and the body.
3. **Load the type reference** and, if it has one, open its example under `assets/examples/` for the
   layout. The examples keep the upstream 1000-wide canvas — copy their arrangement, not their size.
4. **Draw** in the order given in §5.
5. **Check, then fix from the messages.** From the repository root:

   ```
   python3 .claude/skills/diagram-design/scripts/check_figure.py <figure.svg>
   python3 .claude/skills/diagram-design/scripts/verify_geometry.py <figure.svg>
   ```

   The first checks the house rules: the accessible-figure contract, self-containment, system
   fonts, rendered text size, content inside the canvas, typed-out notation. The second checks
   geometry: overlapping boxes, diagonal or stacked connectors, corner ports, clipped label masks.
   Each finding names the parts and says what to move. Run both until they report nothing.
6. **Render and look**, where a headless browser is available:

   ```
   node .claude/skills/diagram-design/scripts/render_preview.js <figure.svg> <scratch>/preview.png
   ```

   Look for clipped or colliding text, a label far from its connector, a connector ending in empty
   space, uneven gaps between peers, a crowded corner beside an empty band. Fix by restructuring
   before nudging coordinates. If nothing can render it, report "checked automatically, not
   visually reviewed".
7. **Place it** as §2 says, with a caption that anchors it to its source (`·slide 256`, `·WC1 p7`).

## 8. Before handing it over

- [ ] Would a table or a sentence have done? If so, no figure.
- [ ] Every label traceable to the notes or the problem; anything else marked.
- [ ] Symbols checked against `_nomenclature.md`; units on every quantity.
- [ ] Can a box, an arrow or a label still be removed?
- [ ] Accent on two elements at most; the legend covers exactly what is used.
- [ ] Within the budget for the type.
- [ ] Both scripts report nothing; the preview looked at, or the report says it was not.
- [ ] Saved where §2 says, kebab-case, SVG only.
