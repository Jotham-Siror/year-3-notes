# Packet structure

> Borrowed from diagram-design 2.6.192 (commit `8a6398c`, MIT, © 2025 Cathryn Lavery) and trimmed for this workspace — see [`../NOTICE.md`](../NOTICE.md). Colours and fonts are named by role; resolve them in [`style-guide.md`](style-guide.md).

**Workspace note — coursework uses:** **bit-field layouts** — code words, register and word formats, how an address splits into fields. State the bit-numbering convention (which end is bit 0, which is the MSB) in the caption, because the notes and the diagram must agree.

**Best for:** answering which named fields occupy which bit positions in a fixed-width header. A shared bit-boundary ruler, contiguous field rectangles and absolute row offsets make the layout readable without guessing from label length. Use supplied offsets and widths; if the schema is illustrative, say so visibly.

**Not this type:** Layers shows abstraction levels; it does not map a field's start and width onto one bit scale. Use a table when only the field names and descriptions matter.

## Layout conventions

- Place one horizontal bit-boundary ruler above aligned rows of equal width. Label its first boundary `0` and its last boundary with the row width. The last boundary is exclusive: a 32-bit row contains bits 0–31, not 0–32.
- Use 8, 16, 32 or 64 bits per row. The same horizontal scale applies to every row. Print each row's absolute starting bit offset to its left.
- Label only enough ruler boundaries to keep at least 8px of clear space between neighboring numbers. Thin the labels on a dense ruler; never change the bit scale to make them fit.
- Draw each field as a rectangle. For row offset `r`, field offset `o`, field width `n`, left edge `x0` and pixels per bit `s`, use `x=x0+(o-r)*s` and `width=n*s`. Adjacent field rectangles share an edge; do not add a visual gutter that changes their encoded widths.
- Print a short field name and its absolute inclusive range and width, for example `8–23 / 16b`. A 16-bit field must draw four times as wide as a 4-bit field.
- Cover each row completely in source order, with no overlap or unexplained gaps. Give reserved space an explicit field name and width. This bounded overview refuses fields crossing row boundaries: split a long field into explicitly named parts or use a detail view, rather than silently wrapping it.
- Keep one focal field at most. Highlighting never substitutes for offsets or sizes. Use paper-filled rectangles with readable ink borders and labels.
- Logical bit position increases left to right. This does not by itself specify byte order, bit significance, on-wire transmission order, or a field's interpreted value. State those separately when supplied.

## Complexity budget

- At most 6 fixed-width rows and 9 field cells in one overview.
- A 1200-wide viewBox with readable labels, at least 12px, and horizontal scrolling below that readable width.
- Short names inside narrow fields. Use an abbreviation with a visible explanation if a real name cannot fit; never widen a field or shrink its label to hide the mismatch.
- No variable-length payload, optional-field tree or inferred padding in this overview. State any excluded region explicitly.

## Worked illustrative schema

The examples adapt the bit-offset/width grammar from AxoDen Fieldbook into Diagram Design's house style. This is an illustrative 64-bit frame, not a published network protocol:

| Field | Absolute offset | Width | Printed range |
|---|---:|---:|---|
| Version | 0 | 4 | 0–3 |
| Flags | 4 | 4 | 4–7 |
| Length | 8 | 16 | 8–23 |
| Kind | 24 | 8 | 24–31 |
| Sequence | 32 | 32 | 32–63 |

The first four fields fill the first 32-bit row. Sequence fills the second. The Length cell is four times the width of Version; Sequence is twice the width of Length.

## Anti-patterns

- Equal-width boxes for unequal bit lengths, or widths chosen to accommodate labels.
- A ruler ending at `31` while its full span encodes 32 bit boundaries.
- Resetting printed absolute offsets to zero on every row without declaring a different numbering convention.
- Missing reserved bits, overlapping ranges, or a field visually placed on another row.
- Claiming protocol conformance because the SVG passed a structural checker.

## Example

- `assets/examples/example-packet-structure.svg` — the upstream example in this workspace's colours. A layout reference only: it keeps the upstream canvas and type sizes, and its subject matter is not coursework.
