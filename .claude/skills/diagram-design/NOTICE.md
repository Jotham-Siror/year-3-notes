# Notice — where this skill comes from

This folder is a curated, modified cut of **diagram-design** by Cathryn Lavery.

| | |
|---|---|
| Upstream | https://github.com/cathrynlavery/diagram-design |
| Version | 2.6.192 |
| Commit | `8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6` (2026-12-01) |
| Upstream licence | MIT, © 2025 Cathryn Lavery — reproduced in [`LICENSE`](LICENSE) |
| Installed | 2026-12-02 |

It is **not** the official build. For the full skill — all 54 types, brand onboarding, imports from
draw.io, Mermaid, Excalidraw and PlantUML, PNG/PDF export, animation — install upstream as a plugin.

## Licence

The material taken from upstream stays under the MIT licence in [`LICENSE`](LICENSE), and that file
must travel with it. This is an exception to the repository's own licence, which covers only the
repository's original work. The files written for this workspace (listed below) follow the
repository's licence.

No third-party icon sets were taken, so none of upstream's `THIRD_PARTY_LICENSES.md` applies here.

## What was borrowed

| Here | From upstream | State |
|---|---|---|
| `scripts/verify_geometry.py` | `skills/diagram-design/scripts/verify_geometry.py` | Unmodified, byte for byte |
| `references/primitives-core.md` | same name | Trimmed: dotted-paper variant, icon gallery and font-substitution notes removed; cross-references re-pointed |
| `references/layout-budget.md` | same name | Rewritten around upstream's grid table and budget rows for the 15 installed types |
| `references/type-*.md` (15 files) | same names | Trimmed — see below. Each gains a "Workspace note" and loses its upstream example list |
| `references/style-guide.md` | same name | Upstream's role system, node treatments, stroke tokens and contrast contract; **new values** |
| `assets/examples/*.svg` (15 files) | `assets/example-<type>.html` | The inline SVG extracted and re-coloured. Geometry and wording untouched |
| `SKILL.md` §1, §5, §6, §8 | `SKILL.md` §1, §2, §4, §6, §9, §12 | Rewritten and shortened; the six connector rules and the accessible-SVG contract are upstream's |

Edits made to the type references:

- **All:** "coral" renamed "accent"; the upstream example list replaced by a pointer to the one
  re-skinned example.
- **State:** the lifecycle-phase-map pattern and its routing notes removed.
- **Flowchart, tree, nested:** pointers to types and primitives that are not installed removed.
- **Architecture:** the containment variant removed. Used here as the block-diagram type.
- **Packet structure:** the machine-readable `data-*` contract removed, along with the verifier
  that read it.
- **Waterfall:** the `data-*` contract, its verifier and the comparisons with the dumbbell variant
  removed.
- **Sankey:** two cross-references re-pointed.
- **Line, scatter, bar:** base grammar only. Slopegraph, ridgeline, streamgraph, bump, bubble,
  beeswarm, box plot and dumbbell are not installed.

## What was written for this workspace

- `SKILL.md` — sections 2, 3, 4 and 7, and the whole file's framing.
- `references/style-guide.md` — every value: the palette (from the existing study guides),
  system-font stacks, the 640-wide canvas, the house chart frame, and the rules for symbols and
  subscripts inside a figure.
- `assets/template.svg`, `assets/template-chart.svg`.
- `scripts/check_figure.py`, `scripts/render_preview.js`.
- `assets/examples/README.md`.

## Why the changes

- **SVG, not HTML.** Upstream writes one self-contained HTML page per diagram. This workspace keeps
  figures as `figures/*.svg` beside the knowledge base and inline in study guides, and `CLAUDE.md`
  asks for diagrams inline in replies rather than as files to open.
- **System fonts.** A figure shown through an `<img>` tag cannot load a web font.
- **A narrower canvas.** Upstream draws 1000 units wide for a 1000px display. A markdown column is
  about 800px, where upstream's 8px labels would render near 6px.
- **This workspace's colours**, so that new figures sit beside the 155 existing ones.

## What was deliberately left out

- `scripts/report_issue.py` — drafts and can file GitHub issues on the upstream repository.
- `scripts/mcp_server.py`, the importers and the exporters.
- `scripts/self_check.py` — it validates upstream's single-file HTML contract; `check_figure.py`
  covers the equivalent ground for a standalone SVG.
- Onboarding, client profiles, the dark and terminal skins, animation, icons.
- The other 39 diagram types.

## Updating

There is no automatic update. To refresh, compare against a newer upstream checkout and re-apply
the edits listed above. `verify_geometry.py` can be replaced with the newer file as it stands.
