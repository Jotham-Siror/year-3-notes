---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
file_role: reference
source: "ZT — 'Standard_Normal_Table.pdf', 1 p. · TT — 't-table.pdf', 1 p. (a publisher's Table D)"
note: "How to read the two tables issued for this unit. The values themselves are in sources/, untracked."
tags: [tables, standard-normal-table, t-table, critical-values]
---

# The two tables

**The papers need both and print neither** — errata P6 and P11. These are the tables issued.

## Standard normal table ·ZT

| | |
|---|---|
| **Gives** | $\Phi(z) = P(Z < z)$ — area to the **left** of $z$ |
| **Range** | $z = 0.00$ to $2.99$; positive $z$ only |
| **Precision** | four decimal places |
| **Rows** | $z$ to one decimal: 0.0, 0.1, … 2.9 |
| **Main columns 0–9** | the **second** decimal of $z$ |
| **ADD columns 1–9** | the **third** decimal: add the number to the last digits of the main entry |

**Reading $\Phi(0.345)$:** row 0.3, column 4 gives 0.6331; ADD column 5 gives 19; $0.6331 + 0.0019 =
0.6350$. ·N2A p4

**Negative $z$:** use symmetry, $\Phi(-a) = 1 - \Phi(a)$. ·N2A p5

**Beyond 2.99:** not tabulated; $\Phi$ is 0.9986 at 2.99 and rounds to 1.0000 soon after. `[added]`

**Accuracy of the ADD route** `[added]`: it can differ from the exact value by 1 in the fourth decimal —
$\Phi(1.865)$ reads 0.9690, exact 0.96891. Either is accepted.

*The copy supplied has one cell highlighted in yellow (0.9049, at $z = 1.31$). It is a mark on that copy,
not content.*

## t-table ·TT

| | |
|---|---|
| **Gives** | the critical value $t^*$ with **upper-tail** probability $p$ to its right |
| **Rows** | degrees of freedom 1–30, then 40, 50, 60, 80, 100, 1000, and $z^*$ (the normal limit) |
| **Top columns** | upper-tail probability $p$: .25, .20, .15, .10, .05, .025, .02, .01, .005, .0025, .001, .0005 |
| **Bottom row** | confidence level $C$ for the same column: 50 % … 95 % … 99.9 % — the central area between $-t^*$ and $t^*$ |

**Opposite end to the z-table.** The t-table is indexed by the area to the **right**; the z-table gives the
area to the **left**. A 95 % two-sided interval is the column headed $p = .025$, which is also the column
with $C = 95\%$ at the bottom.

**Example from the R regression** ·R4: $n = 26$, so df $= n - 2 = 24$. Row 24, column $p = .025$:
$t^* = 2.064$.

**Last row $z^*$** gives the normal critical values: 1.645 ($p = .05$), 1.960 ($p = .025$), 2.576
($p = .005$). The notes round the last to 2.575 ·N2A p9.

**Not yet used by any handout.** No t-distribution topic has been supplied. The 2025 exam's Q5 (two
samples of 10) and the regression intervals need it.

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
