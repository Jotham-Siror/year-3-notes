# Tree / Hierarchy

> Borrowed from diagram-design 2.6.192 (commit `8a6398c`, MIT, © 2025 Cathryn Lavery) and trimmed for this workspace — see [`../NOTICE.md`](../NOTICE.md). Colours and fonts are named by role; resolve them in [`style-guide.md`](style-guide.md).

**Workspace note — coursework uses:** classifications — families of devices, kinds of flow, methods grouped by when they apply.

**Best for:** org charts, dependency trees, taxonomy, file trees, decision breakdowns, skill trees.

## Layout conventions
- Root at top, children fan out below (or root at left, children to right).
- Nodes are small labeled rectangles (`rx=6`), `node-name` role 12px 600 name + optional `sublabel` role 9px. Width 120–180px, height 40–52px.
- **Connectors are orthogonal (elbow-style), never diagonal.** Parent drops a short vertical line, then a horizontal bus connects siblings, then each child has a short vertical drop into its top edge. 1px muted stroke.
- Leaf indicator: thinner stroke (0.8) or different fill — OR let terminal position do the work.
- Max depth: 4 (root + 3 tiers). Max breadth per level: 5.
- Accent on **one** node: root OR critical leaf. Not both.
- Draw connectors before nodes.

## Anti-patterns
- Tree 5+ levels deep on a single page (illegible — split).
- Nodes of wildly varying widths — pick 2 widths max.
- Diagonal connector lines.
- Skipped levels (parent connected to grandchild with no middle).
- Accent on root AND a leaf.

## Example

- `assets/examples/example-tree.svg` — the upstream example in this workspace's colours. A layout reference only: it keeps the upstream canvas and type sizes, and its subject matter is not coursework.
