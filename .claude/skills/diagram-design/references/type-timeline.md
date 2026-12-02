# Timeline

> Borrowed from diagram-design 2.6.192 (commit `8a6398c`, MIT, © 2025 Cathryn Lavery) and trimmed for this workspace — see [`../NOTICE.md`](../NOTICE.md). Colours and fonts are named by role; resolve them in [`style-guide.md`](style-guide.md).

**Workspace note — coursework uses:** chronologies — periods and events for the history unit, or the order in which results build on each other. Honest spacing matters more here than anywhere.

**Best for:** release history, project milestones, incident timelines, roadmaps, changelog visualizations.

## Layout conventions
- Horizontal hairline baseline across the middle (`stroke-width=1`).
- Tick marks at time boundaries (quarters, months, sprints) with date labels below in the `arrow-label` role.
- Events: small filled circles (`r=4`) on the baseline. Labels alternate above and below to prevent collision, connected to the circle with a 1px hairline drop.
- Major milestones: `accent` circle (`r=6`) + bold `node-name`-role label.
- Time scale must be honest: if intervals are non-equal, space the circles non-equally. Don't fake linear spacing for aesthetics. Break the axis visibly if a region is too dense.

## Anti-patterns
- Equal-spacing events that aren't equally spaced in time.
- Missing axis labels ("what unit is this?").
- Crowded labels without vertical offset — illegible.

## Example

- `assets/examples/example-timeline.svg` — the upstream example in this workspace's colours. A layout reference only: it keeps the upstream canvas and type sizes, and its subject matter is not coursework.
