# Layout grid and complexity budget

> Borrowed from diagram-design 2.6.192 (commit `8a6398c`, MIT, © 2025 Cathryn Lavery) and trimmed to
> the types installed here — see [`../NOTICE.md`](../NOTICE.md).

## 4px grid

**Structural geometry divides by 4:** box origins, widths, heights, gaps, padding.

Off-grid by design: type sizes (the role ramp in [`style-guide.md`](style-guide.md)), radii,
data-derived positions, text baselines, arrow markers, `.5` offsets that keep a 1px stroke crisp,
stroke widths and opacity.

| Category | Allowed values |
|---|---|
| Box width / height | 80, 96, 112, 120, 128, 140, 144, 160, 180, 200, 240, 320 |
| Gap between boxes | 20, 24, 32, 40, 48 |
| Padding inside boxes | 8, 12, 16 |
| Border radius | 4, 6, 8 |

Never let content touch the `viewBox` edge: keep a 24px margin, and add about 60px at the bottom
for a legend strip.

## Complexity budget — per figure

Universal limits, for every type:

| Limit | Rule |
|---|---|
| Max boxes / nodes | 9 |
| Max arrows / transitions | 12 |
| Max accent elements | 2 |
| Max callouts | 2 |

Per-type limits, on top of those:

| Type | Limit |
|---|---|
| State machine | transitions ≤ states × 2 |
| Flowchart | ≤ 3 exits per decision |
| Block diagram (architecture) | ≤ 3 zones |
| Tree | depth ≤ 4, breadth ≤ 5 per level |
| Layer stack | ≤ 6 layers |
| Nested | ≤ 6 levels |
| Pyramid | ≤ 6 layers |
| Venn | ≤ 3 circles |
| Bit-field layout (packet structure) | ≤ 6 rows, ≤ 9 field cells, one bit scale, no field wrapping across rows |
| Sankey | 3 stages, ≤ 8 nodes, ≤ 12 flows |
| Waterfall | ≤ 8 bars including totals, ≤ 1 subtotal |
| Bar chart | ≤ 8 bars (≤ 6 on the house chart frame) |
| Line chart | ≤ 5 series |
| Scatter plot | ≤ 30 points |

**Over budget → two figures:** an overview and a detail. Never shrink the type to fit.
