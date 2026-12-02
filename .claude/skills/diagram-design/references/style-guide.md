# Style guide — the house skin

**The single source of truth for colours, fonts and sizes.** Type references and `primitives-core.md`
name everything by role (`{ink}`, `{accent}`, `{node-name}`); look the value up here before writing
any SVG. Never copy a hex value out of another reference file.

> The role system, node treatments, stroke tokens and contrast contract are borrowed from
> diagram-design 2.6.192 (MIT, © 2025 Cathryn Lavery) — see [`../NOTICE.md`](../NOTICE.md).
> The **values** are this workspace's own. They are taken from the existing study guides
> (`fluid-flow/study-guides/*.html`) and knowledge-base figures, so a new figure matches the old ones.

---

## Colour roles

| Role | Value | Purpose |
|---|---|---|
| `paper` | `#ffffff` | Background, default node fill, label masks |
| `paper-2` | `#f6f7f9` | Alternate band fill (layer stacks, zebra rows) |
| `ink` | `#1f2933` | Primary text and primary stroke |
| `ink-strong` | `#111111` | Text on a strong fill |
| `muted` | `#5b6b7b` | Secondary text, default arrows |
| `soft` | `#64748b` | Sublabels, zone and boundary labels |
| `rule` | `rgba(31,41,51,0.12)` | Hairline dividers |
| `rule-solid` | `#c5ced8` | Stronger dividers, baselines |
| `accent` | `#0f6e8c` | The focal element — one or two per figure |
| `accent-tint` | `rgba(15,110,140,0.08)` | Fill behind an accent-bordered box |
| `link` | `#c2410c` | The one other path class a figure must tell apart — warm on purpose, so it stays distinct from the teal `accent` under the common colour-vision deficiencies |

A role at an opacity is written `{ink @ 0.10}` in the references and becomes
`rgba(31,41,51,0.10)`. The same for `{muted @ 0.15}` → `rgba(91,107,123,0.15)` and
`{accent @ 0.12}` → `rgba(15,110,140,0.12)`.

### Series palette — charts with several series only

| Token | Value | Contrast on `paper` |
|---|---|---|
| focal series | `accent` `#0f6e8c` | 5.8:1 |
| `series-1` | `#9a7434` (ochre) | 4.3:1 |
| `series-2` | `#5f7a52` (sage) | 4.8:1 |
| `series-3` | `#9c6b50` (rust) | 4.5:1 |
| `series-4` | `#6e6479` (slate) | 5.6:1 |

Apply in order and never skip one. Fills sit at `0.18` opacity; strokes use the full colour. These
are for charts only — a block diagram or a tree never borrows them.

### Contrast contract

Measured against white `paper` (WCAG 2.x):

| Token | Ratio | Clears |
|---|---|---|
| `ink` | 14.8:1 | text |
| `accent` | 5.8:1 | text |
| `muted` | 5.5:1 | text |
| `link` | 5.2:1 | text |
| `soft` | 4.8:1 | text |

- Text needs 4.5:1; an essential line, arrow, border or data point needs 3:1.
- A translucent colour is measured after it is blended over what it sits on.
- On `paper-2` or inside an `accent-tint` box every ratio drops a little. `soft` falls to 4.4:1 on
  `paper-2`, so use `muted` for text there.
- `rule` and `rule-solid` are decorative. They must never be the only thing carrying a meaning.

### Rules that hold the skin together

- **One accent.** `accent` marks the one or two things the figure is about. If four things look
  important, the focal point has not been chosen yet.
- **No rainbow.** Shape, position and line style carry type; colour carries emphasis.
- **White paper, no texture, no shadows, no gradients.** Borders do the work.
- **Greyscale must survive.** These figures get printed. Anything colour says must also be said by
  a label, a line style or a shape.

---

## Fonts — system fonts only

A figure here is a standalone `.svg` shown through an `<img>` tag (GitHub, a markdown preview) or
inline in a study guide. Neither can be relied on to fetch a web font, so no `@import`, no `<link>`,
no font file. Every stack ends in a generic family.

| Role | `font-family` value | Size | Weight | Used for |
|---|---|---|---|---|
| `node-name` | `system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif` | 12 | 600 | Names of blocks, states, layers |
| `sublabel` | `ui-monospace, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace` | 9 | 400 | Technical detail: ranges, part numbers, values |
| `eyebrow` | same mono stack | 8 | 500, tracked `0.14em`, uppercase | Zone labels, column heads, in-box tags |
| `arrow-label` | same mono stack | 8 | 400, tracked `0.06em` | Labels on arrows, axis ticks, value labels |
| `title` | `Georgia, 'Times New Roman', serif` | 16 | 400 | A title drawn inside the figure (rare — the caption usually does this) |
| `callout` | `Georgia, 'Times New Roman', serif`, italic | 14 | 400 | One or two editorial asides |
| `math` | `Georgia, 'Times New Roman', serif`, italic | as the label it sits in | 400 | Variables — see below |

Named exceptions to the sizes: a group heading may be 14 in the `node-name` face; a chart's
category or series name is 10–11 in the `node-name` face; legend keys and tick labels may be 7–11.

**Text width budget.** 0.60em per character for sans, 0.62em for mono, plus letter-spacing. Size a
box or a mask as `characters × budget × font-size + 16`, then round up to a multiple of 4.

### Symbols and mathematics inside a figure

SVG cannot render LaTeX. The LaTeX rule in `CLAUDE.md` governs prose and equations around the
figure; inside it:

- A **variable** is set in the `math` role (italic serif). A **unit**, a number or a word is upright.
- A subscript or superscript is a `<tspan>` moved with `dy` and returned afterwards — this works in
  every browser, which `baseline-shift` does not:

  ```svg
  <text x="40" y="96" font-size="12" fill="{ink}" font-family="{math}" font-style="italic">V<tspan
        dy="3" font-size="8" font-style="normal">OH</tspan><tspan dy="-3"> </tspan></text>
  ```

- Use the real character: `×`, `−` (not a hyphen), `≤`, `Ω`, `µ`, `→`. Never `V_OH`, `x^2` or `*`.
- Before lettering a symbol, check the subject's `_nomenclature.md` clash table. Where two
  quantities share a letter, the figure spells one of them out.
- An equation longer than a short label does not belong in the figure. Put it in the text beside
  the figure, in LaTeX.

---

## Canvas — sized for an 800px column

Text renders at `font-size × display width ÷ viewBox width`. The ramp above bottoms out at 8px, and
a figure here is shown about 800px wide. So the canvas is narrow, and the `width` attribute scales
it up:

| Preset | `viewBox` | `width` × `height` attributes | Use |
|---|---|---|---|
| **figure** (default) | `0 0 640 H`, `H` a multiple of 4, at most 480 | `800` × `H × 1.25` | Everything structural |
| **chart** | `0 0 640 360` (`400` with a legend strip) | `800` × `450` (`500`) | Bar, line, scatter, waterfall |
| **wide** | `0 0 800 H` | `1000` × `H × 1.25` | Only inside a study guide that scrolls it; never in the knowledge base |

At ×1.25 an 8px label renders at 10px and a 12px name at 15px. Nothing may render below 8.5px;
`scripts/check_figure.py` measures this.

A 640-wide canvas holds three or four boxes across. That is the point: if a figure needs more, it
is two figures.

**Chart frame.** The chart references describe a `0 0 1000 500` frame. Use this one instead, and
keep their font sizes:

| | Upstream frame | House frame |
|---|---|---|
| `viewBox` | `0 0 1000 500` | `0 0 640 360` |
| Plot area, x | 80 → 960 | 56 → 616 |
| Plot area, y | 40 → 420 (baseline) | 24 → 296 (baseline) |
| Value-axis tick labels, right-aligned at | x = 72 | x = 48 |
| Category or tick labels, baseline at | y = 440 | y = 312 |
| Axis titles | rotated beside the axis | horizontal: value axis at (56, 14), other axis right-aligned at (616, 332) |
| Legend strip | below, `viewBox` +60 | rule at y = 352, row at y = 375, `viewBox` height 400 |
| Bars or points across | up to 8 | up to 6 |

`assets/template-chart.svg` is this frame drawn out. Scale any other upstream chart coordinate by
0.64 and round to the grid. An axis title always names the quantity **and** its unit.

---

## Stroke, radius, grid

| Token | Value | Use |
|---|---|---|
| `stroke-thin` | `0.8` | Tag outlines, leaf nodes, gridlines |
| `stroke-default` | `1` | Most strokes |
| `stroke-strong` | `1.2`–`1.4` | Arrows, the focal path |
| `radius-sm` | `2`–`4` | Tags, masks |
| `radius-md` | `6` | Boxes |
| `radius-lg` | `8` | Zones, states |
| `grid` | `4` | Box origins, sizes, gaps and padding divide by 4 |

## Node type → treatment

| Type | Fill | Stroke | Coursework reading |
|---|---|---|---|
| `focal` (1–2) | `accent-tint` | `accent` | The block or state the figure is about |
| `backend` | `paper` | `ink` | An ordinary block or state |
| `store` | `ink @ 0.05` | `muted` | Something that holds state or stores: memory, register, reservoir |
| `external` | `ink @ 0.03` | `ink @ 0.30` | Outside the system being studied |
| `input` | `muted @ 0.10` | `soft` | A source or an input |
| `optional` | `ink @ 0.02` | `ink @ 0.20`, dashed `4,3` | Present only in some cases |
| `security` | `accent @ 0.05` | `accent @ 0.50`, dashed `4,4` | A boundary — a control volume, a system boundary |

Say what each treatment means in the legend. A reader should never have to guess.
