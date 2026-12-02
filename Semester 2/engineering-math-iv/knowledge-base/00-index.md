---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
semester: "Year 3, Semester 2"
file_role: index
source: "1 handout (11 pp., handwritten scan), 1 R worked example with its data, 2 tables"
built: "Every handout page read as a rendered image; every worked number recomputed in Python; the R example rerun on its data. Errors flagged inline and logged."
coverage: "Topic 2A, outcomes 2.1–2.2, and one regression example. Partial — see the gap map."
total_verification_flags: 7
tags: [statistics, normal-distribution, standard-normal, regression, correlation, r-language]
---

# Engineering Mathematics IV — Knowledge Base Index

**What this is.** A checked map of the material supplied so far for EMT 3201. Start here.

**Status: partial.** One handout, one R example, two tables. **Most of what the papers examine is not
here yet** — sampling, the sampling distribution of the mean, hypothesis tests. See the gap map.

**Not EMT 3101.** Engineering Mathematics III (Semester 1) is Gamma, Beta, Maclaurin and Bessel.
This unit is statistics.

> Operating instructions live in `CLAUDE.md` at the repository root, not here.

---

## Source register

| Code | Source | Size | File | Cite as |
|---|---|---|---|---|
| **N2A** | `Topic-2A-Normal-distribution.pdf` — handwritten, scanned | 11 pp. | `02a-normal-distribution.md` | ·N2A p4 |
| **R4** | R script "EXAMPLE 4", regression (supplied as `bloodpressuredata1.R` and `weightbloodpressure.R` — identical) | 1 script | `r-example-04-regression.md` | ·R4 |
| **BP** | `bloodpressuredata1.csv` — 26 rows, sbp and weight | data | `r-example-04-regression.md` | ·BP |
| **MP** | `MathsPhysicsdata.csv` — 10 rows, physics and maths marks | data | `r-example-04-regression.md` (no task supplied) | ·MP |
| **ZT** | `Standard_Normal_Table.pdf` | 1 p. | `_tables.md` | ·ZT |
| **TT** | `t-table.pdf` — a publisher's Table D | 1 p. | `_tables.md` | ·TT |

**Numbering.** The handout is the course's **Topic 2A**, so its file is `02a`. Topic 1 and 2B are
expected; give them `01` and `02b`. The R script is the course's "Example 4" in a regression folder;
its topic number is not known.

## Topic map

| Topic | File | Source | Worked examples | Exercises |
|---|---|---|---|---|
| Normal distribution: pdf, notation, shape, spread | `02a` §1–§3 | ·N2A p1–p3 | — | — |
| Standardising; the $Z$ variable | `02a` §4 | ·N2A p3 | — | — |
| Reading the table, ADD columns | `02a` §5 | ·N2A p3–p4 | 3 (the third has 3 parts) | — |
| Upper tails, negative $z$ | `02a` §6 | ·N2A p5–p6 | — | 1 (4 parts) |
| Six interval results | `02a` §7 | ·N2A p6–p9 | 5 | 1 (2 parts) |
| Any normal $X$ | `02a` §8 | ·N2A p9–p11 | **2** (Example 2: answers only; working `[added]`) | — |
| Tables in reverse | `02a` §9 | ·N2A p11 | 2 | — |
| Simple linear regression in R | `r-example-04` | ·R4, ·BP | 1 (5 tasks) | — |

**Every worked example and exercise in the sources: 15** — 13 worked examples, 2 exercises. All are in the two files above, and every
answer has been recomputed.

## Coverage of the papers

| Paper | Marks fully covered | Partly covered | Not covered |
|---|---|---|---|
| 2025 exam (90 printed) | Q1(d), Q2(b)(ii) | Q1(g), Q2(b)(i) — reverse tables only; Q1(h), Q4(i), (iii), (iv), (v) — R does it, the papers want it by hand | sampling, sample mean, hypothesis tests, Spearman, Q4(ii), (vi), (vii), Q5 |
| 29 Jan 2026 CAT (20) | — | Q3 — reverse tables only; Q5(a), (a)² — $r$ and its meaning | Q1, Q2, Q4 (Poisson), Q5(b) |
| 26 Feb 2026 CAT (17) | — | Q2, Q3 — the table step, once $\sigma/\sqrt n$ is used | Q1, Q4 |

The question maps in `past-papers/` carry the detail.

## Verification summary

Full detail in `_verification-log.md`. The ones that matter:

| ID | Where | In one line |
|---|---|---|
| **V1** | ·N2A p2 | Within $3\sigma$ lies **99.7 %**, not "99.9 %" |
| **V2** | ·R4 | The residual range does not show a bad model; the residuals are about $\pm 2$ standard errors |
| **C1** | ·R4 | Script reads `Bloodpressuredata2.csv`; the file supplied is `bloodpressuredata1.csv` — same data |
| **C3** | ·R4 | The interval, fitted-value and residual lines are commented out — remove `#` to run |

## Gap map

| Gap | Examined in | Handled |
|---|---|---|
| Normal approximation to the binomial and Poisson (outcome 2.3) | not yet | expected in a later handout |
| $\mu$ and $\sigma$ from two percentages | 2025 Q1(g), Q2(b)(i); 29 Jan Q3 | method in `_formula-sheet.md`, `[added]` |
| Regression and $r$ by hand from summary statistics | 2025 Q1(h), Q4; 29 Jan Q5 | formulas in `_formula-sheet.md`, `[added]` |
| Sampling methods, sampling frames | 2025 Q1(a), Q3(a)–(c); both 2026 CATs Q1 | none — no source |
| Sampling distribution of the mean | 2025 Q1(e), Q2(a), Q3(d); 26 Feb Q2, Q3 | formula in `_formula-sheet.md`, `[added]` |
| Hypothesis tests (one- and two-sample) | 2025 Q1(f), Q5; 26 Feb Q4 | none — no source |
| Poisson distribution | 29 Jan Q4 | none — no source |
| Spearman's rank correlation | 2025 Q1(c) | formula in `_formula-sheet.md`, `[added]` |

## Dependency order

1. `02a` §1–§7 — reading probabilities from $Z$.
2. `02a` §8–§9 — any normal $X$; the tables in reverse.
3. `r-example-04` — regression, independent of 02a; uses the t-table for its intervals.

## Files

| File | Holds |
|---|---|
| `02a-normal-distribution.md` | handout N2A |
| `r-example-04-regression.md` | R script R4 with its data |
| `_tables.md` | how to read the z-table and the t-table |
| `_nomenclature.md` | every symbol, and the clash table |
| `_formula-sheet.md` | every equation, corrected; the `[added]` formulas the papers need |
| `_verification-log.md` | every defect in the sources and the papers |
| `past-papers/` | the 2025 exam and two 2026 CATs |

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
