---
kb: "Electromagnetic Fields — EEE3202"
file_role: past-paper
paper_id: "BEE3202-CAT3-REMEDIAL-2026-10-15"
paper: "BEE3202 Electromagnetic Fields and Waves — Continuous Assessment Examinations: CAT 3 (Remedial)"
unit_code: "BEE3202"
institution: "Strathmore University — School of Computing and Engineering Sciences (SCES)"
programme: "Bachelors of Electrical and Electronics Engineering"
date: "2026-10-15"
time: "8.45-9.45 hrs"
rubric: "Answer ALL questions in this paper"
total_marks: 30            # Q1 2 + 4 + 9 = 15 · Q2 4 + 11 = 15 (heading printed "(Two marks)")
status: unsolved
source: "one photograph supplied 2 Nov 2026 (sources/papers-2026/cat3-remedial-2026-10-15.png). Current cohort. The handwritten V1–V4 equations below the figure are his, not paper text."
kb_sections: ["04-computational-em §§ 1, 2, 3, 5, 6, 7"]
---

# BEE3202 CAT 3 (Remedial) — 15 October 2026

## Question map

| Part | Marks | Topic | KB section |
|---|---|---|---|
| 1a | 2 | Importance of computational electromagnetics | `04` § 1 |
| 1b | 4 | FDM vs FEM, and typical areas of use | `04` § 1 (FEM: check the handout) |
| 1c(i) | — | Derive forward and central first differences from the Taylor series | `04` §§ 2, 3 |
| 1c(ii) | — | Accuracy of the two difference equations | `04` § 3 |
| | 9 | (1c total) | |
| 2a | 4 | Nodal equations, points 1–4 | `04` §§ 5–7 |
| 2b | 11 | Potentials at points 1–4, five iterations | `04` §§ 5–7 |

## Paper text (verbatim)

> [q] **QUESTION ONE (15 marks)**
>
> a) Explain the importance of computational electromagnetics *(2 marks)*
>
> b) Briefly distinguish between Finite Difference Method and Finite Element Method as used in computational electromagnetics and state typical areas where they are used. *(4 marks)*
>
> c) Using Taylor series
>
> $$f(x + \Delta x) = \sum_{k=0}^{\infty} \frac{f^{k}(x)(\Delta x)^k}{k!}$$
>
> i. Derive the following first order difference equations
>
> $$f'(x) = \frac{f(x + \Delta x) - f(x)}{\Delta x} \quad \text{-----------1}$$
>
> $$f'(x) = \frac{f(x + \Delta x) - f(x - \Delta x)}{2\Delta x} \quad \text{--------2}$$
>
> ii. Comment on the accuracy of the equations in c(i)
> *(9 marks)*

> [q] **QUESTION TWO (Two marks)**
>
> A potential system is shown in Fig 1. Using the finite difference method
> a) Write down the nodal equations for points 1-4 *(4 marks)*
> b) Determine the potentials at points 1 to 4. Use five iterations. *(11 marks)*
> ⚠ VERIFY *(heading printed "(Two marks)"; the parts sum to 15)*

```yaml
figure_data:
  id: cat3-2026-fig1
  caption_on_figure: "none printed (referred to as Fig 1)"
  shows: "the SAME stepped mesh as the 23 Oct 2025 exam's Figure Q3c — a lower block 4 cells wide × 2 deep,
          with a 2-wide × 1-deep block on top of its right-hand half — with different boundary values and
          different node numbering"
  grid_lines: "vertical x0…x4 left to right (upper block spans x2→x4); horizontal y0 = top of upper block,
               y1 = top of lower block, y2 = middle line, y3 = bottom"
  free_nodes:
    1: "(x3, y1)"
    2: "(x3, y2)"
    3: "(x2, y2)"
    4: "(x1, y2)"
  labelled_on_figure:
    - "30V above the top edge of the upper block (y0, x2→x4)"
    - "20V above the top edge of the lower block's left portion (y1, x0→x2)"
    - "-20V to the left (edge x0)"
    - "50V to the right (edge x4)"
    - "0V below the bottom edge (y3)"
    - "diagonal gap marks at the corners (x0,y1), (x4,y0), (x0,y3), (x4,y3)"
  node_neighbours:
    1: "up 30 V; right 50 V; down node 2; left (x2,y1) = the re-entrant corner"
    2: "up node 1; right 50 V; down 0 V; left node 3"
    3: "up (x2,y1) = the re-entrant corner; right node 2; down 0 V; left node 4"
    4: "up 20 V; left −20 V; down 0 V; right node 3"
  ambiguity: "the re-entrant corner (x2,y1) carries no label; it is the end of the 20 V segment, so read it as
              20 V — the same reading used for the 2025 exam Q5c (erratum P33)."
  iterations_required: 5
```

## Recurrence

- Q2 is the 23 Oct 2025 exam's Q5(c) on the same mesh, new boundary values (30/20/−20/50/0 for
  20/20/−10/40/0), renumbered nodes, five iterations instead of four.
- Q1(a) is the "need/importance of CEM" question asked on every paper since 2024.
- Q1(c) asks for the first differences; the 2025 exam Q5(b) asked for the second difference.
