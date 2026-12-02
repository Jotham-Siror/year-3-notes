---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
file_role: formula-sheet
source: "N2A (11 pp.), R4 (R script, Example 4)"
note: "Every equation in corrected form, tagged to its source. The second half is [added] — formulas the papers need that no source supplied yet."
tags: [formulas, equations, normal-distribution, standardising, regression, correlation]
---

# Formula sheet — Engineering Mathematics IV

`[added]` = not in any source supplied so far. Each one is a standard result, checked numerically.

## 02a — The normal distribution

| Tag | Equation | Source |
|---|---|---|
| `normal-pdf` | $f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-(x-\mu)^2/2\sigma^2},\ -\infty < x < \infty$ | ·N2A p1 |
| — | $X \sim N(\mu, \sigma^2)$ — the second slot is the **variance** | ·N2A p1 |
| — | peak height $1/(\sigma\sqrt{2\pi})$ at $x = \mu$ | ·N2A p1 |
| — | within $\mu \pm 2\sigma$: ≈ 95 %; within $\mu \pm 3\sigma$: ≈ **99.7 %** (printed 99.9 %, V1) | ·N2A p2 |
| `standardise` | $Z = \dfrac{X - \mu}{\sigma}$, $\quad Z \sim N(0,1)$ | ·N2A p3 |
| `std-normal-pdf` | $f_Z(z) = \dfrac{1}{\sqrt{2\pi}}\, e^{-z^2/2}$ | ·N2A p3 |
| — | $\Phi(z) = P(Z < z)$ | ·N2A p3 |
| `upper-tail` | $P(Z > a) = 1 - \Phi(a)$ | ·N2A p5 |
| `lower-neg` | $P(Z < -a) = 1 - \Phi(a)$ | ·N2A p5 |
| `upper-neg` | $P(Z > -a) = \Phi(a)$ | ·N2A p5 |
| `between-pos` | $P(a < Z < b) = \Phi(b) - \Phi(a)$ | ·N2A p6 |
| `straddle` | $P(-a < Z < b) = \Phi(a) + \Phi(b) - 1$ | ·N2A p7 |
| `between-neg` | $P(-b < Z < -a) = \Phi(b) - \Phi(a)$ | ·N2A p7 |
| `abs-less` | $P(\lvert Z\rvert < a) = 2\Phi(a) - 1$ | ·N2A p8 |
| `abs-greater` | $P(\lvert Z\rvert > a) = 2\bigl(1 - \Phi(a)\bigr)$ | ·N2A p8 |
| `abs-complement` | $P(\lvert Z\rvert > a) = 1 - P(\lvert Z\rvert < a)$ | ·N2A p8 |
| — | central 95 %: $\pm 1.96$; central 99 %: $\pm 2.575$ | ·N2A p9 |

All for $0 < a < b$.

## R Example 4 — regression

| Tag | Equation | Source |
|---|---|---|
| `regression-line` | $\hat y = \hat\beta_0 + \hat\beta_1 x$; here $\widehat{\text{sbp}} = 69.1044 + 0.4194\,\text{weight}$ | ·R4 |
| `r-squared` | $R^2 = r^2$ (one explanatory variable) | ·R4 value; identity `[added]` |
| `ci-coefficient` | $\hat\beta_j \pm t_{0.025,\,n-2}\,\mathrm{SE}(\hat\beta_j)$ | ·R4 values; formula `[added]` |
| — | $\sum \hat y = \sum y$, $\quad \sum e = 0$ | ·R4 |

---

## `[added]` — needed by the papers, not yet in any source

**By-hand regression and correlation from summary statistics.** Asked in the 2025 exam Q1(h), Q4(iii),
Q4(v) and the 29 Jan 2026 CAT Q5. Checked against the blood-pressure data: they reproduce R's line.

$$S_{xx} = \sum x^2 - \frac{\left(\sum x\right)^2}{n}$$

$$S_{yy} = \sum y^2 - \frac{\left(\sum y\right)^2}{n}$$

$$S_{xy} = \sum xy - \frac{\sum x \sum y}{n}$$

$$r = \frac{S_{xy}}{\sqrt{S_{xx}\,S_{yy}}}$$

$$b = \frac{S_{xy}}{S_{xx}}, \qquad a = \bar y - b\,\bar x$$

- $S_{xx}$, $S_{yy}$ — sums of squared deviations of $x$ and $y$
- $S_{xy}$ — sum of products of deviations
- $b$ — slope; $a$ — intercept of $y = a + bx$
- $\bar x = \sum x / n$, $\bar y = \sum y / n$

**Spearman's rank correlation** — 2025 exam Q1(c):

$$r_s = 1 - \frac{6\sum d^2}{n(n^2 - 1)}$$

- $d$ — difference between the two ranks of each item

**The sample mean** — 2025 exam Q1(e), Q2(a), Q3(d); 26 Feb 2026 CAT Q2, Q3:

$$\bar X \sim N\!\left(\mu, \frac{\sigma^2}{n}\right), \qquad Z = \frac{\bar X - \mu}{\sigma/\sqrt{n}}$$

- exact for a normal population; approximate for large $n$ otherwise (central limit theorem)

**$\mu$ and $\sigma$ from two percentages** — 2025 exam Q1(g), Q2(b)(i); 29 Jan 2026 CAT Q3:

1. Turn each percentage into a $z$ with the table in reverse.
2. Write $x_1 = \mu + z_1\sigma$ and $x_2 = \mu + z_2\sigma$.
3. Solve the two equations together.

$$\Phi^{-1}(p) = -\Phi^{-1}(1 - p) \quad \text{for } p < 0.5$$

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
