---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
section: "R Example 4 — Simple linear regression: blood pressure on weight"
source: "R4 — the lecturer's R script 'EXAMPLE 4' (supplied twice, as bloodpressuredata1.R and weightbloodpressure.R — identical text); BP — 'bloodpressuredata1.csv', 26 rows"
file_role: worked-example
topic_number: "not known — the script says EXAMPLE 4 and sits in a folder named Regression-analysis"
subtopics:
  - "scatter diagram"
  - "correlation coefficient r"
  - "fitting the least-squares line with lm()"
  - "coefficient of determination R²"
  - "95 % confidence intervals for the coefficients"
  - "fitted values and residuals; their sums"
key_equations: [regression-line, r-squared, ci-coefficient]
prerequisites: ["scatter diagrams", "the idea of a best-fit line"]
leads_to: ["regression by hand from summary statistics (examined; not in this source)", "residual analysis"]
verification_flags: 5
tags: [regression, simple-linear-regression, correlation, r-squared, coefficient-of-determination, confidence-interval, residuals, fitted-values, r-language, lm, confint]
---

<!-- TAG LEGEND: [def] definition · [eq] key equation · [ex] worked example with the lecturer's numbers ·
  [added] NOT in the source, supplied here · ·R4 = the R script · ·BP = the data file ·
  ⚠ VERIFY = flagged issue, detail in _verification-log.md -->

# R Example 4 — Simple linear regression: blood pressure on weight

**What this is.** A worked example done in R, not a handout. The lecturer's script carries five tasks,
the R commands, his results and his interpretation. Everything below follows it.

**Everything in it has been rerun** against `bloodpressuredata1.csv` (Python `scipy.stats`,
19 Nov 2026). Every printed number matches: the line, $r$, $R^2$, the residual range and both
confidence intervals.

**What this does NOT give you.** The script uses R to do the arithmetic. The papers ask for the same
results **by hand from summary statistics** — 2025 exam Q1(h), Q4(iii), Q4(v); 29 Jan 2026 CAT Q5.
Those formulas are not in this source. They are in `_formula-sheet.md`, tagged `[added]`.

---

## Symbols

| Symbol | Meaning | Units | Value here |
|---|---|---|---|
| $x$ | weight — the explanatory (independent) variable | pounds | 143–240 |
| $y$ | systolic blood pressure (sbp) — the response (dependent) variable | mmHg | 124–170 |
| $n$ | number of observations | — | 26 |
| $\beta_0$ | intercept (constant term) | mmHg | estimate 69.10 |
| $\beta_1$ | slope (weight coefficient) | mmHg per pound | estimate 0.4194 |
| $\hat y$ | fitted value, $\hat\beta_0 + \hat\beta_1 x$ | mmHg | — |
| $e$ | residual, $y - \hat y$ | mmHg | −17.18 to 12.14 |
| $r$ | correlation coefficient | none | 0.773 |
| $R^2$ | coefficient of determination | none | 0.598 |

**Look-alikes.** $r$ (correlation) against $R^2$ (its square, here) against **R** (the software). $\beta_0$,
$\beta_1$ are the true coefficients; the fitted numbers are their estimates, $\hat\beta_0$, $\hat\beta_1$.

---

## The data ·R4, ·BP

26 randomly selected males aged 25–30: weight (pounds) and systolic blood pressure (mmHg). Two
columns, **sbp first, weight second** — so in the script `mydata[,1]` is $y$ and `mydata[,2]` is $x$.

## The five tasks ·R4

1. Plot a scatter diagram.
2. Fit a regression line relating sbp to weight.
3. Obtain the fitted values and residuals.
4. Obtain the coefficient of determination.
5. Obtain 95 % confidence intervals for the regression coefficients. Interpret.

*The script answers them in a different order — 1, 2, $R^2$, intervals, then fitted values. ⚠ VERIFY C2*

---

## 1. Scatter diagram and $r$ ·R4

```r
plot(mydata[,2], mydata[,1], main='scatter plot', xlab = 'Weight', ylab='sbp')
cor(mydata[,2], mydata[,1])
```

- The plot shows an **increasing trend**: heavier men tend to have higher sbp.
- $r = 0.77$ — a **strong positive** linear relationship.

Recomputed: $r = 0.7735$ ✓.

## 2. The regression line ·R4

```r
model <- lm(mydata[,1] ~ mydata[,2])
```

`[eq: regression-line]`

$$\widehat{\text{sbp}} = 69.1044 + 0.4194 \times \text{weight}$$

- **Slope:** each extra pound goes with about 0.42 mmHg more sbp.
- **Intercept:** 69.1 mmHg at zero weight — a number the line needs, not a real person.

Recomputed: $\hat\beta_0 = 69.1044$, $\hat\beta_1 = 0.41942$ ✓.

## 3. Coefficient of determination ·R4

```r
summary(model)
```

`[eq: r-squared]` For one explanatory variable `[added]`:

$$R^2 = r^2$$

**$R^2 = 0.5983$.** The script's reading:

- about **60 %** of the variation in sbp is explained by weight;
- the other **40 %** is due to error, or to variables not in the model.

Recomputed: $0.7735^2 = 0.5983$ ✓.

**The residuals.** The script says the residual range, $-17.182$ to $12.143$, is "too large … not good
for the model". ⚠ VERIFY V2 — that judgement does not follow. The residual standard error is
8.68 mmHg, so the extremes are about $\pm 2$ standard errors, which is ordinary for 26 points.
Judge a fit by $R^2$, the residual standard error and a residual plot, not by the range alone.

## 4. 95 % confidence intervals ·R4

```r
confint(model, level = 0.95)
```

*This line is commented out in the script — delete the `#` to run it. ⚠ VERIFY C3*

| Coefficient | Estimate | 95 % interval | Recomputed |
|---|---|---|---|
| $\beta_1$ (weight) | 0.4194 | $(0.2746,\ 0.564)$ | $(0.2746,\ 0.5642)$ ✓ |
| $\beta_0$ (constant) | 69.10 | $(42.459,\ 95.749)$ | $(42.459,\ 95.750)$ ✓ — last digit truncated, C4 |

`[eq: ci-coefficient]` How R builds each interval `[added]`:

$$\hat\beta_j \pm t_{0.025,\,n-2}\;\mathrm{SE}(\hat\beta_j)$$

with $t_{0.025,\,24} = 2.064$ (the t-table, df 24, upper-tail 0.025). For the slope:
$\mathrm{SE}(\hat\beta_1) = 0.07015$.

**Reading it** `[added]`: the slope's interval does not contain 0, so weight is a significant
predictor of sbp at the 5 % level.

## 5. Fitted values and residuals ·R4

```r
est_y = fitted.values(model)
sum(est_y)
sum(mydata[,1])
resi = residuals(model)
sum(resi)
```

*All commented out in the script. ⚠ VERIFY C3*

Two checks the script makes:

- the fitted values add up to the same total as the observed values — both **3786**;
- the residuals add up to **zero**.

Both recomputed ✓. They always hold for a least-squares line with an intercept `[added]`.

---

## Running the script `[added]`

1. Put `bloodpressuredata1.csv` and the script in one folder.
2. Change the `setwd(...)` path to that folder — the printed path is the lecturer's own machine.
3. Change `'Bloodpressuredata2.csv'` to `'bloodpressuredata1.csv'`. ⚠ VERIFY C1
4. Remove the `#` from the `confint`, `fitted.values`, `sum` and `residuals` lines.

---

## Other data supplied with it — no task

`MathsPhysicsdata.csv` — 10 students, marks in physics and mathematics. **No script or questions came
with it.** For practice only `[added]`, recomputed: $r = 0.863$; least-squares line
$\widehat{\text{maths}} = 38.74 + 0.5277 \times \text{physics}$; Spearman's $r_s = 0.933$.

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
