---
kb: "Electrical Measurement and Instrumentation — BEE 3203"
file_role: verification-log
purpose: "Suspected errors found in this unit's material. Currently exam papers only — there are no lecture notes for this unit."
sources_covered: "past papers only"
---

# Verification log — Electrical Measurement and Instrumentation (BEE 3203)

**How to use this.** Where a paper is wrong, the paper file keeps the wrong text in its `[q]` block and
carries a `⚠ VERIFY` marker; the correction lives here and nowhere else. Teach the corrected form, and tell
him the paper is wrong rather than silently fixing it.

There is **no lecture-note material for this unit**, so this log has no V-series (source) entries — only the
P-series below.

---

## Exam papers

Defects in the **assessment papers themselves**. Entry IDs are `P1`, `P2`, … and each is referenced by a
`⚠ VERIFY` marker at the matching question in `past-papers/<paper>.md`.

> **⚠ This unit's P-series is its own.** Never quote a P-number without naming the unit.

| IDs | Paper |
|---|---|
| **P1–P5** | CAT 1, **date not printed** (2026 likely) |

★ marks the worst defect on each paper. The next entry is **P6**.

> **Standing caveat for this unit.** There are no lecture notes for BEE 3203, so nothing below can be
> checked against taught material — only against physics.

---

### P1 · BEE 3203 CAT 1 — no date, time or duration printed
- **Paper:** the header gives the school, programme, unit and "CAT1". No date, time or duration.
- **Issue:** the paper cannot be placed in time from the page alone. The filename uses "2026" from the
  batch it arrived with.
- **How to handle:** ask him for the date and fix the filename when known.
- **Severity:** record-keeping.

### P2 · BEE 3203 CAT 1, Q1(d) — no marks printed; the heading total is already met without it
- **Paper:** "QUESTION ONE (20 MARKS)". Parts a, b, c, e, f, g print 2, 4, 2, 4, 4, 4. Part (d) prints
  nothing.
- **Issue:** the six printed parts sum to **20** on their own, so (d) either carries no marks or the
  heading is wrong.
- **How to handle:** answer (d) anyway — it feeds (e). Treat the paper as 30 marks.
- **Severity:** marks allocation.

### P3 · BEE 3203 CAT 1, Q1(d) — the resistance cannot be found from the data given ★
- **Paper:** "a temperature sensor developed from an N-type material with L=10mm, A=2mm^2, determine its
  resistance when it measures a temperature of 100°."
- **Issue:** $R = \rho L / A$ needs the resistivity $\rho$, or the electron concentration and mobility that
  give it ($\rho = 1/(n e \mu_n)$). None is given, nor how either changes with temperature. "100°" has no
  scale.
- **How to handle:** write $R = \rho L/A$ with $L/A = 10\ \text{mm} / 2\ \text{mm}^2 = 5000\ \text{m}^{-1}$,
  say what is missing, and state an assumed resistivity (or doping and mobility) and that the temperature
  is 100 °C before giving a number.
- **Severity:** unanswerable as printed.

### P4 · BEE 3203 CAT 1, Q1(c) — "total resistance" with no sensor resistances
- **Paper:** "implement the combination circuit and determine their total resistance. Utmost two sensors can
  be in parallel."
- **Issue:** no resistance is given for any sensor, so the total can only be written symbolically.
  "Utmost" is used for "at most".
- **How to handle:** draw the series–parallel circuit and give the total in symbols — for example, with
  sensors 3 and 4 in parallel: $R_T = R_1 + R_2 + R_3R_4/(R_3 + R_4)$.
- **Severity:** underspecified.

### P5 · BEE 3203 CAT 1, Q2(b) — direction of change and core permeability not given
- **Paper:** "the effective magnetic path length changes due to diaphragm deflection … no pressure … 3.5 mm
  … 400 kN/m² … deflection of 0.8 mm … determine the value of inductance … at 500 kN/m²."
- **Issue 1:** the paper does not say whether deflection **shortens** or **lengthens** the path.
- **Issue 2:** no relative permeability is given for the "soft-iron core". A 3.5 mm "effective path" only
  makes sense as an **air gap**, where $L = N^2 \mu_0 A / l$.
- **Worked on the air-gap reading** (Python, 19 Nov 2026; $N = 500$, $A = 100\ \text{mm}^2$):
  - deflection at 500 kN/m², by linearity: $0.8 \times 500/400 = 1.0$ mm
  - no pressure, $l = 3.5$ mm: $L = 8.98$ mH
  - gap closes, $l = 2.5$ mm: $L = 12.57$ mH
  - gap opens, $l = 4.5$ mm: $L = 6.98$ mH
- **How to handle:** state both assumptions (air gap; deflection closes the gap — the usual design) and give
  12.6 mH, noting the other reading.
- **Severity:** ambiguity — changes the answer.

---

<sub><i>Compiled by Jotham-JS — Jotham Siror · Jesus Saves · 2026</i></sub>
