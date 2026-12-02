---
kb: "Engineering Mathematics IV — EMT 3201"
course_code: "EMT 3201"
lecturer: "withheld"
section: "02a — The Normal Distribution"
source: "N2A — 'Topic-2A-Normal-distribution.pdf', 11 pp., handwritten scan; ZT — 'Standard_Normal_Table.pdf', 1 p."
pages: "1-11"
file_role: topic
subtopics:
  - "the normal distribution: density function, notation N(μ, σ²), shape"
  - "spread: the 2σ and 3σ rules; three curves to scale"
  - "probabilities as areas; why tables are used"
  - "the standard normal variable Z and standardising"
  - "reading the standard normal table, including the ADD columns"
  - "P(Z > a) and negative values of z"
  - "six interval results, each with an example"
  - "the central 95 % and 99 %"
  - "any normal X: two worked examples"
  - "the tables in reverse: z from Φ(z)"
key_equations: [normal-pdf, standardise, std-normal-pdf, upper-tail, lower-neg, upper-neg, between-pos, straddle, between-neg, abs-less, abs-greater, abs-complement]
prerequisites: ["continuous random variables, probability density, area under a curve"]
leads_to: ["normal approximation to the binomial and the Poisson (learning outcome 2.3 — not in this handout)", "finding μ and σ from two percentages", "the sampling distribution of the mean"]
verification_flags: 2
tags: [normal-distribution, gaussian, standard-normal, z-score, standardising, phi, normal-tables, add-columns, symmetry, inverse-normal]
---

<!-- TAG LEGEND: [def] definition · [eq] key equation · [ex] worked example with the lecturer's numbers ·
  [exercise] problem set in the source · [fig] figure described from the page · [added] NOT in the source,
  supplied here · ·N2A pN = page N of the handout · ·ZT = the standard normal table ·
  ⚠ VERIFY = flagged error, detail in _verification-log.md · ⚠ SCAN = reading limitation, not an error -->

# 02a — The Normal Distribution

Scope: the whole of the Topic 2A handout, 11 handwritten pages, plus the one-page standard normal
table issued with it.

**The handout covers learning outcomes 2.1 and 2.2 only.** Its first page lists three ·N2A p1:

1. 2.1 — standardise a normal variable and use standard normal tables;
2. 2.2 — use the normal distribution as a model to solve problems;
3. 2.3 — use the normal distribution as an approximation to the binomial and Poisson distributions.

**Outcome 2.3 is not in these 11 pages.** The handout ends after reading the tables in reverse.

**Every number below has been recomputed** (Python `scipy.stats`, 19 Nov 2026). All the lecturer's
answers check. One statement is wrong — the 3σ rule, ⚠ VERIFY V1.

---

## Exam value — read this first

| Skill | In the notes | Examined |
|---|---|---|
| Standardise, then read $\Phi$ from the table | §4–§8 | **Every paper.** 2025 exam Q1(d), Q2(b)(ii) |
| Interval and symmetry results | §6–§7 | inside every normal question |
| Tables in reverse, $z$ from $\Phi(z)$ | §9 | **Four times** — three as the first step of finding $\mu$ and $\sigma$ from two percentages, which the notes do not show (§10); once to find a sample size (26 Feb 2026 CAT Q2) |
| The density formula $f(x)$ | §1 | never asked to be used. Know its shape, not the integral |

---

## 1. The normal distribution ·N2A p1

**Symbols for this topic**

| Symbol | Meaning | Units | Typical value |
|---|---|---|---|
| $X$ | a normal random variable | units of the data | — |
| $\mu$ | mean of $X$ | units of the data | — |
| $\sigma$ | standard deviation of $X$ | units of the data | — |
| $\sigma^2$ | variance of $X$ | (units)² | — |
| $f(x)$ | probability density function | 1/(units) | peak $1/(\sigma\sqrt{2\pi})$ |
| $Z$ | the standard normal variable | none | mean 0, s.d. 1 |
| $z$ | a particular value of $Z$ | none | tables run 0 to 2.99 |
| $\Phi(z)$ | area to the left of $z$: $P(Z < z)$ | none (a probability) | 0.5 at $z = 0$ |
| $a,\ b$ | positive constants in the interval rules | none | — |

**Look-alikes.** $\sigma$ (s.d.) and $\sigma^2$ (variance) — the second slot of $N(\cdot,\cdot)$ is the
**variance**. $Z$ (the variable) and $z$ (a number). $\Phi$ (capital, the area) and $f$ (the height).
See `_nomenclature.md`.

`[def]` Also called the **Gaussian** distribution. One of the most important in statistics:

- many measured quantities in the natural sciences follow it;
- under certain conditions it approximates the **binomial** and **Poisson** distributions. ·N2A p1

`[def]` $X$ is **continuous**. Its density depends on $\mu$ and $\sigma$ ·N2A p1:

`[eq: normal-pdf]`

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-(x-\mu)^2/2\sigma^2}, \qquad -\infty < x < \infty$$

`[def]` To say $X$ is normal with mean $\mu$ and variance $\sigma^2$, write ·N2A p1:

$$X \sim N(\mu, \sigma^2)$$

**Features of the curve** ·N2A p1:

- bell-shaped;
- symmetric about $\mu$, so **mean = mode = median**;
- runs from $-\infty$ to $+\infty$;
- $f(x) \ge 0$ everywhere;
- maximum height $1/(\sigma\sqrt{2\pi})$, at $x = \mu$;
- total area under it is 1: $\displaystyle\int_{-\infty}^{\infty} f(x)\,dx = 1$.

## 2. Spread ·N2A p2

**The 2σ and 3σ rules** ·N2A p2:

- about **95 %** of the distribution lies within **two** standard deviations of the mean
  — exact value 95.45 %;
- about **99.7 %** lies within **three**.

The handout prints **"99.9 %"** for the 3σ figure. That is wrong: the exact value is
$2\Phi(3) - 1 = 0.9973$. ⚠ VERIFY V1

**Three curves to the same scale** `[fig]` ·N2A p2 — the smaller $\sigma$, the taller and narrower:

| Distribution | $\mu$ | $\sigma$ | Peak $1/(\sigma\sqrt{2\pi})$ |
|---|---|---|---|
| $X \sim N(50, 4)$ | 50 | 2 | 0.2 |
| $X \sim N(4, \tfrac14)$ | 4 | ½ | 0.8 |
| $X \sim N(0, 1)$ | 0 | 1 | 0.4 |

Peaks recomputed: 0.199, 0.798, 0.399 ✓. Note the second slot: $N(50, 4)$ has $\sigma = 2$, not 4.

## 3. Probabilities are areas ·N2A p2–p3

`[def]` $P(a < X < b)$ is the area under the curve between $a$ and $b$.

- Integrating $f(x)$ would give it, but $f(x)$ is very hard to integrate.
- **Tables are used instead.** ·N2A p2

## 4. The standard normal variable $Z$ ·N2A p3

`[def]` One set of tables serves every $\mu$ and $\sigma$ if $X$ is first **standardised** to mean 0 and
standard deviation 1. The result is $Z$:

$$Z \sim N(0, 1)$$

`[eq: standardise]` For $X \sim N(\mu, \sigma^2)$:

$$Z = \frac{X - \mu}{\sigma}$$

`[eq: std-normal-pdf]` Its density ·N2A p3:

$$f_Z(z) = \frac{1}{\sqrt{2\pi}}\, e^{-z^2/2}, \qquad z \in \mathbb{R}$$

## 5. Reading the standard normal table ·N2A p3–p4, ·ZT

`[def]` The table gives $\Phi(z)$, the area to the **left** of $z$ ·N2A p3:

$$P(Z < z) = \Phi(z)$$

Values are to **four decimal places**.

**How the table is laid out** ·ZT:

1. The row gives $z$ to one decimal place: 0.0 to 2.9.
2. The main columns 0–9 give the **second** decimal place.
3. The **ADD** columns 1–9 give the **third** decimal place: read the number, add it to the last digits.

`[ex]` $P(Z < 0.16)$ ·N2A p4

1. Row 0.1, column 6.
2. $\Phi(0.16) = 0.5636$.

`[ex]` $P(Z < 0.345)$ ·N2A p4

1. $z = 0.34$: row 0.3, column 4 gives 0.6331.
2. Third decimal 5: ADD column 5 in the same row gives 19.
3. $6331 + 19 = 6350$.

$$\Phi(0.345) = 0.6350$$

`[ex]` Example ·N2A p4

| Find | Working | Answer |
|---|---|---|
| (a) $P(Z < 0.429)$ | row 0.4, col 2 = 0.6628; ADD 9 = 32 | **0.6660** |
| (b) $P(Z < 0.85)$ | $\Phi(0.85)$ | **0.8023** |
| (c) $P(Z > 0.85)$ | $1 - \Phi(0.85) = 1 - 0.8023$ | **0.1977** |

Recomputed: 0.6660, 0.8023, 0.1977 ✓.

**The table stops at $z = 2.99$** ($\Phi = 0.9986$). Beyond that, $\Phi(z)$ rounds to 1.0000 at four
decimal places. `[added]`

## 6. Upper tails and negative $z$ ·N2A p5

`[eq: upper-tail]`

$$P(Z > a) = 1 - \Phi(a)$$

The table starts at $z = 0$. Negative values come from **symmetry**. For $a > 0$:

`[eq: lower-neg]`

$$P(Z < -a) = \Phi(-a) = 1 - \Phi(a)$$

`[eq: upper-neg]`

$$P(Z > -a) = \Phi(a)$$

In words ·N2A p5:

- $P(Z < -a) = P(Z > a)$
- $P(Z > -a) = P(Z < a)$

`[exercise]` ·N2A p6 — $Z \sim N(0,1)$. Answers to two significant figures. Sketch each.

| Find | Working | Answer |
|---|---|---|
| (a) $P(Z < 1.377)$ | row 1.3, col 7 = 0.9147; ADD 7 = 11 → $\Phi(1.377) = 0.9158$ | **0.92** |
| (b)(i) $P(Z > -1.377)$ | $= P(Z < 1.377) = 0.9158$ | **0.92** |
| (b)(ii) $P(Z > 1.377)$ | $1 - 0.9158 = 0.0842$ | **0.084** |
| (b)(iii) $P(Z < -1.377)$ | $= P(Z > 1.377) = 0.0842$ | **0.084** |

Recomputed: $\Phi(1.377) = 0.91574$ ✓.

## 7. Six interval results ·N2A p6–p8

For $0 < a < b$:

| # | Result | Tag |
|---|---|---|
| 1 | $P(a < Z < b) = \Phi(b) - \Phi(a)$ | `between-pos` |
| 2 | $P(-a < Z < b) = \Phi(a) + \Phi(b) - 1$ | `straddle` |
| 3 | $P(-b < Z < -a) = \Phi(b) - \Phi(a)$ | `between-neg` |
| 4 | $P(\lvert Z\rvert < a) = 2\Phi(a) - 1$ | `abs-less` |
| 5 | $P(\lvert Z\rvert > a) = 2\bigl(1 - \Phi(a)\bigr)$ | `abs-greater` |
| 6 | $P(\lvert Z\rvert > a) = 1 - P(\lvert Z\rvert < a)$ | `abs-complement` |

**Result 2, step by step** ·N2A p7:

$$P(-a < Z < b) = \Phi(b) - \Phi(-a)$$

$$= \Phi(b) - \bigl[1 - \Phi(a)\bigr]$$

$$= \Phi(a) + \Phi(b) - 1$$

**Result 3** ·N2A p7:

$$P(-b < Z < -a) = \Phi(-a) - \Phi(-b)$$

$$= \bigl[1 - \Phi(a)\bigr] - \bigl[1 - \Phi(b)\bigr]$$

$$= \Phi(b) - \Phi(a)$$

**Result 5** ·N2A p8:

$$P(\lvert Z\rvert > a) = P(Z < -a) + P(Z > a)$$

$$= \bigl[1 - \Phi(a)\bigr] + \bigl[1 - \Phi(a)\bigr] = 2\bigl(1 - \Phi(a)\bigr)$$

**The handout's example for each** — all recomputed ✓:

| Result | Example | Working | Answer |
|---|---|---|---|
| 1 | $P(0.345 < Z < 1.751)$ ·N2A p6 | $0.9600 - 0.6350$ | **0.3250** |
| 2 | $P(-2.696 < Z < 1.865)$ ·N2A p7 | $0.9690 + 0.9965 - 1$ | **0.9655** |
| 3 | $P(-1.4 < Z < -0.6)$ ·N2A p7 | $\Phi(1.4) - \Phi(0.6) = 0.9192 - 0.7257$ | **0.1935** |
| 4 | $P(\lvert Z\rvert < 1.433)$ ·N2A p8 | $2(0.9240) - 1$ | **0.8480** |
| 5 | $P(\lvert Z\rvert > 1.433)$ ·N2A p8 | $2(1 - 0.9240)$ | **0.1520** |

*Result 2's exact value is 0.9654; the table route gives 0.9655 because $\Phi(1.865)$ reads as 0.9690
with the ADD column (exact 0.96891). Both are acceptable.*

`[exercise]` ·N2A p9 — show that:

| Show | Working | |
|---|---|---|
| (a) $P(-1.96 < Z < 1.96) = 0.95$ | $2\Phi(1.96) - 1 = 2(0.975) - 1$ | ✓ |
| (b) $P(-2.575 < Z < 2.575) = 0.99$ | $2\Phi(2.575) - 1 = 2(0.995) - 1$ | ✓ |

So the central 95 % lies between $\pm 1.96$, and the central 99 % between $\pm 2.575$. **Worth knowing
cold** — they return as critical values in hypothesis testing.

## 8. Any normal variable $X$ ·N2A p9–p11

**Method:** standardise with $Z = (X - \mu)/\sigma$, then use §5–§7.

`[ex]` **Example 1** ·N2A p9–p10 — metal strips: length $X \sim N(150, 10^2)$ cm. Find the probability a
strip is (a) shorter than 165 cm; (b) within 5 cm of the mean.

(a)

$$z = \frac{165 - 150}{10} = 1.5$$

$$P(X < 165) = P(Z < 1.5) = \Phi(1.5) = 0.9332$$

**Answer: 0.93** (2 s.f.) ✓

(b) "Within 5 cm of the mean" means $\lvert X - 150\rvert < 5$. Divide by $\sigma = 10$:

$$P\!\left(\frac{\lvert X - 150\rvert}{10} < \frac{5}{10}\right) = P(\lvert Z\rvert < 0.5)$$

$$= 2\Phi(0.5) - 1 = 2(0.6915) - 1 = 0.383$$

**Answer: 0.383** ✓ *(The handout's last line, a two-figure rounding, is cut off at the page edge —
⚠ SCAN L1. Nothing is lost.)*

`[ex]` **Example 2** ·N2A p11 — a lab technician grades reports every day. Time $T \sim N(12, 2^2)$
minutes. Estimate the number of days in the year he takes (a) longer than 17 min; (b) less than 10 min;
(c) between 9 and 13 min.

The handout gives **answers only**: 2, 58 and 228 days. Working `[added]`, using 365 days (the
answers imply it):

(a)

$$z = \frac{17 - 12}{2} = 2.5, \qquad P(T > 17) = 1 - \Phi(2.5) = 1 - 0.9938 = 0.0062$$

$$365 \times 0.0062 = 2.3 \;\Rightarrow\; \textbf{2 days}$$

(b)

$$z = \frac{10 - 12}{2} = -1, \qquad P(T < 10) = 1 - \Phi(1) = 1 - 0.8413 = 0.1587$$

$$365 \times 0.1587 = 57.9 \;\Rightarrow\; \textbf{58 days}$$

(c)

$$z_1 = \frac{9 - 12}{2} = -1.5, \qquad z_2 = \frac{13 - 12}{2} = 0.5$$

$$P(9 < T < 13) = \Phi(0.5) + \Phi(1.5) - 1 = 0.6915 + 0.9332 - 1 = 0.6247$$

$$365 \times 0.6247 = 228.0 \;\Rightarrow\; \textbf{228 days}$$

All three match the handout ✓.

## 9. The tables in reverse ·N2A p11

`[def]` Given $\Phi(z)$, find $z$. Written $z = \Phi^{-1}(p)$.

`[ex]` $\Phi(z) = 0.9406$ ·N2A p11

1. 0.9406 is in the main body, row 1.5, column 6.
2. $\Phi^{-1}(0.9406) = 1.56$ ✓.

`[ex]` $P(Z < z) = 0.9579$ ·N2A p11

1. 0.9579 is not in the main body. Take the entry just **below** it: 0.9573, at $z = 1.72$.
2. Difference: $9579 - 9573 = 6$.
3. In row 1.7, find 6 in the ADD section: it is in **column 7**.
4. So the third decimal is 7.

$$\Phi^{-1}(0.9579) = 1.727$$

Recomputed: 1.7268 ✓.

## 10. What the handout does not cover — but the papers ask

| Missing | Where examined | Status |
|---|---|---|
| **Finding $\mu$ and $\sigma$ from two percentages** — two reverse look-ups, then two simultaneous equations $x = \mu + z\sigma$ | 2025 exam Q1(g), Q2(b)(i); 29 Jan 2026 CAT Q3 | **not in the notes.** The reverse look-up (§9) is the first step only |
| $\Phi^{-1}$ of a probability **below 0.5** (a negative $z$) | same three questions | not shown. By symmetry, $\Phi^{-1}(p) = -\Phi^{-1}(1-p)$ `[added]` |
| Normal approximation to the binomial and Poisson (outcome 2.3) | not yet seen on a paper | expected in a later handout (2B?) |
| The sampling distribution of the mean, $\bar X \sim N(\mu, \sigma^2/n)$ | 2025 exam Q1(e), Q2(a), Q3(d); 26 Feb 2026 CAT Q2, Q3 | not in this handout. Uses §5–§8 once $\sigma/\sqrt n$ replaces $\sigma$ |

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
