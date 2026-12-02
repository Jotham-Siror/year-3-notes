---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
file_role: nomenclature
source: "N2A (11 pp.), R4 (R script, Example 4), ZT, TT"
tags: [symbols, notation, clashes]
---

# Nomenclature — Engineering Mathematics IV

## Symbols

| Symbol | Meaning | Units | Typical | First used |
|---|---|---|---|---|
| $X$ | a random variable | units of the data | — | ·N2A p1 |
| $\mu$ | population mean | units of the data | — | ·N2A p1 |
| $\sigma$ | population standard deviation | units of the data | — | ·N2A p1 |
| $\sigma^2$ | population variance | (units)² | — | ·N2A p1 |
| $f(x)$ | probability density function | 1/(units) | — | ·N2A p1 |
| $N(\mu, \sigma^2)$ | normal distribution, mean $\mu$, **variance** $\sigma^2$ | — | — | ·N2A p1 |
| $Z$ | standard normal variable, $N(0,1)$ | none | — | ·N2A p3 |
| $z$ | a particular value of $Z$ | none | 0–2.99 in the table | ·N2A p3 |
| $\Phi(z)$ | $P(Z < z)$, the area to the left of $z$ | none | 0.5 at $z = 0$ | ·N2A p3 |
| $\Phi^{-1}(p)$ | the $z$ with $\Phi(z) = p$ | none | — | ·N2A p11 |
| $a,\ b$ | positive constants in the interval rules | none | — | ·N2A p5 |
| $x$, $y$ | explanatory and response variables | units of the data | — | ·R4 |
| $\beta_0$, $\beta_1$ | regression intercept and slope | units of $y$; units of $y$ per unit $x$ | — | ·R4 |
| $\hat y$ | fitted value | units of $y$ | — | ·R4 |
| $e$ | residual, $y - \hat y$ | units of $y$ | — | ·R4 |
| $r$ | product moment (Pearson) correlation coefficient | none | −1 to 1 | ·R4 |
| $R^2$ | coefficient of determination | none | 0 to 1 | ·R4 |
| $t^*$ | t critical value | none | 2.064 at df 24, 95 % | ·TT |
| df | degrees of freedom | — | $n - 2$ in simple regression | ·TT |

## Clash table

| Looks like | Versus | The trap |
|---|---|---|
| $\sigma$ (standard deviation) | $\sigma^2$ (variance) | **The second slot of $N(\cdot,\cdot)$ is the variance.** $N(50, 4)$ has $\sigma = 2$ ·N2A p2. $N(25, 340)$ in the 26 Feb 2026 CAT has $\sigma = \sqrt{340}$. $N(\mu_x, 4^2)$ in the same paper has $\sigma = 4$ |
| $Z$ (the variable) | $z$ (a number) | $P(Z < z)$: capital is random, lower case is the value you look up |
| $\Phi(z)$ (area, cumulative) | $f(z)$ (height, density) | the table gives $\Phi$, never $f$ |
| main-table column | ADD column | both numbered 1–9. Main columns give the **second** decimal of $z$; ADD columns the **third** |
| $r$ (correlation) | $R^2$ (determination) | $R^2 = r^2$ with one explanatory variable: $0.7735^2 = 0.5983$ |
| $r$ / $R^2$ | **R** (the software) | context only |
| $\beta_1$ (true slope) | $\hat\beta_1$ (estimate) | the script writes $\beta_1$ for both |
| $b$, $a$ (slope, intercept in $y = a + bx$) | $\beta_1$, $\beta_0$ | same quantities, two notations — papers use $a$, $b$; the R example uses $\beta$ |
| $p$ (upper-tail probability, t-table) | $\Phi(z)$ (lower-tail area, z-table) | **the two tables read from opposite ends** — see `_tables.md` |

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
