---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
file_role: verification-log
source: "BA — 'BASIC BJT AMPLIERS.pdf', 18 pp. · PA — 'Power Amplifier-Class A.pdf', 9 pp. Every page read as a rendered image and against the text layer."
coverage: "27 / 27 pages. Every numerical claim recomputed; both unsolved items solved and tagged [added]."
total_flags: 17
substantive: 6
cosmetic: 11
tags: [verification, errata, corrections, sign-errors, dimensional-check, copied-bullets, symbol-slips]
---

# Verification log — Analogue Electronics II

Every suspected defect in the two handouts: what the page **prints**, what it **should** say, and
**why** — as a check you can repeat.

**Never silently corrected.** The printed version is given verbatim so you recognise it in a CAT or
on the page itself. The topic files teach the corrected form and point here.

| Prefix | Means |
|---|---|
| `V` | **substantive** — changes the physics or the answer |
| `C` | **cosmetic** — typo, mislabel, notation slip; harmless once seen |

IDs run across the whole knowledge base: BA uses V1–V3 and C1–C8; PA uses V4–V6 and C9–C11.

---

## Substantive

| ID | Where | Prints | Should be | Why |
|---|---|---|---|---|
| **V1** | ·BA p7 | "β … does not vary with collector current" | β **does** vary with $I_C$; the analysis **assumes** it constant | Any transistor datasheet plots $h_{FE}$ against $I_C$ and it is not flat. The handout's own design example (·BA p17) allows $75 \le \beta \le 125$ |
| **V2** | ·BA p11 | $A_v = 8.17$ | $A_v = -8.17$ | The CE stage inverts; the handout's own gain formula (·BA p8) has a leading minus. Recomputed: $-18.75 \times 5.885 \times 8/108 = -8.17$ |
| **V3** | ·BA p13 | $A_v = (-g_m V_\pi r_0 /\!/ R_c)\left(\dfrac{R_1/\!/R_2/\!/r_\pi}{R_1/\!/R_2/\!/r_\pi + R_s}\right)$ | $A_v = -g_m (r_o \parallel R_C)\left(\dfrac{R_1\parallel R_2\parallel r_\pi}{R_1\parallel R_2\parallel r_\pi + R_s}\right)$ | Dimensions: $g_m V_\pi r_o$ is a voltage, so the printed "gain" has units of volts. The $V_\pi$ was carried over from the $V_0$ line above |
| **V4** | ·PA p2 | Class B: "The conduction angle $\omega t = 0$" | $\theta = 180°$ | Its own figure (·PA p3) shows conduction for exactly the positive half-cycle. Zero would mean no output at all |
| **V5** | ·PA p3 | Under Class AB: "The transistor is not put in the active region for most parts of the input signal" and "The output contains sharp pulses only" | Delete both for AB. AB is in the active region for **more than half** the cycle; its output is a sine clipped for part of the negative half | The two bullets are repeated word for word under Class C a few lines later — copied in error. The AB figure on the same page shows no pulses |
| **V6** | ·PA p5, eq (2) | $i_c = -\dfrac{-v_{ce}}{r_c + r_e}$ | $i_c = -\dfrac{v_{ce}}{r_c + r_E}$ | From eq (1) with $i_e \approx i_c$: $v_{ce} + i_c(r_E + r_c) = 0$. The handout's own eq (5) uses $-v_{CE}/(r_c + r_e)$, i.e. the single minus. The double minus would give the load line a **positive** slope |

## Cosmetic

| ID | Where | Prints | Should be | Why |
|---|---|---|---|---|
| **C1** | ·BA p1 | "large scale signal analysis" | large-signal analysis | Standard term; its pair is "small-signal" |
| **C2** | ·BA p3, Table 1 | $i_b, v_{be}$: "Instantaneous values"; phasor written $I_b, V_b$ | $i_b, v_{be}$: **ac** instantaneous values; phasor $I_b, V_{be}$ | Row 1 is also "instantaneous"; the difference is that row 3 is the ac part only |
| **C3** | ·BA p9 | $\dfrac{1}{r_0} = \dfrac{\partial i_C}{\partial v_{CE}} = \dfrac{\partial}{\partial i_C}\left[\ldots\right]$ | $\dfrac{\partial}{\partial v_{CE}}\left[\ldots\right]$ | Self-reference: you cannot differentiate $i_C$ by $i_C$. The next line differentiates by $v_{CE}$ correctly |
| **C4** | ·BA p11 | $g_m = 18.7\,m\,\dfrac{mA}{V}$ | $g_m = 18.75$ mA/V | The extra "m" would make it µA/V. $0.4875\text{ mA}/0.026\text{ V} = 18.75$ mA/V |
| **C5** | ·BA p14 | $V_0 = -(\beta I_0)R_c$; figure source labelled $\beta I_o$ | $V_0 = -(\beta I_b)R_C$ | The dependent source is controlled by the base current; $I_0$ is never defined. The page's own later line uses $\beta I_b$ |
| **C6** | ·BA p14–p15 | $R_{in} = \dfrac{V_{in}}{I_b} = r_\pi + (1+\beta)R_E$, then $R_{in} = R_1/\!/R_2/\!/R_{ib}$, then $R_i$ | First is $R_{ib}$; second is $R_i$ (= $R_{in}$) | The text itself calls the first $R_{ib}$. One name is used for two different resistances |
| **C7** | ·BA p14, figure | $R_s = 0.5\ \Omega$ | $R_s = 0.5$ kΩ | Figure 8 (·BA p13), the circuit being analysed, gives 0.5 kΩ |
| **C8** | ·BA p15 | $= \beta R_c \dfrac{V_{in}}{R_{ib}}\left(\dfrac{1}{V_s}\right)$ | $= -\beta R_C \dfrac{V_{in}}{R_{ib}}\left(\dfrac{1}{V_s}\right)$ | Minus sign lost between the line above and the line below, both of which carry it |
| **C9** | ·PA p5–p6 | $r_E$ in eq (1) and the figure; $r_e$ from eq (2) on | One symbol, $r_E$ | Same quantity — the ac emitter resistance, $= R_E$ in Figure 1. Also clashes with the textbook $r_e = V_T/I_E$; see `_nomenclature.md` |
| **C10** | ·PA p6, eq (4) | $v_{ce} = v_{CE} - V_{CQ}$ | $v_{ce} = v_{CE} - V_{CEQ}$ | The next line uses $V_{CEQ}$ |
| **C11** | ·PA p1–p3 | "conduction angle $\omega t = 360°$" (and for B, AB, C) | conduction angle $\theta = 360°$ | $\omega t$ is the running phase of the signal; the angle conducted is a separate quantity |

---

## Gaps — not errors, but things the handouts leave out

| Where | What is missing | What the knowledge base does |
|---|---|---|
| ·BA p6–p7 | $g_m$ is used in Figure 3 and on ·BA p7 but never named or defined in words | Named and boxed as the transconductance, `[added]` |
| ·BA p11 | $V_T$ is never given | Uses 0.026 V, the value the printed answers imply |
| ·BA p15–p16 | Example on Figure 8: a bracket opens, then nothing — no working, no answer | Solved, `[added]`: $A_v = -4.53$, $R_i = 8.07$ kΩ |
| ·BA p18 | Design example stops mid-sentence: "considering the following values of β" — none follow | Completed for $\beta$ = 75, 100, 125, `[added]`. Finding: $\lvert A_v\rvert \approx 26$, short of the 33.3 target |
| ·BA p1 | Aims 3–8 (ac load line, emitter follower, common-base, comparison, multistage, power gain) are not covered | Expected in later handouts |
| ·PA p8–p9 | Heading promises "Maximum Output ac Power **and efficiency**"; the handout stops at $P_0 = V_pI_p/2$ | Standard completion to $\eta_{\max} = 25\ \%$, `[added]`, with a note to confirm |
| ·PA p1 | Class D is listed and never described | Noted only |
| ·PA, all | No worked examples, no exercises | — |

## Recomputed and correct

- ·BA p11: $g_m = 18.75$ mA/V, $r_\pi = 8.00$ kΩ, $r_o = 307.7$ kΩ ✓ (printed 18.7, 8, 308).
- ·BA p14 figure: $R_1 \parallel R_2 = 56 \parallel 12.2 = 10.02$ kΩ ✓ (printed 10 kΩ).
- ·BA p17: $|A_v| = 0.4/0.012 = 33.3$ ✓.
- ·BA p18: $R_{E1} + R_{E2} = 20.51$ kΩ ✓, $R_C = 9.49$ kΩ ✓ (printed 9.5), $R_{E1} = 0.237$ kΩ ✓ (printed 0.238).
- ·PA p5–p6: eq (5), slope and vertical intercept ✓ once V6 is corrected.

---

## Exam papers

Defects in the **assessment papers themselves**, not the handouts. Entry IDs are `P1`, `P2`, … and each
is referenced by a `⚠ VERIFY` marker at the matching question in `past-papers/<paper>.md`. **The full entry
lives here only.** IDs run across the whole `past-papers/` folder.

> **⚠ This unit's P-series is its own.** `P1` here is not `P1` in Analogue Electronics I or any other
> unit. Never quote a P-number without naming the unit.

| IDs | Paper |
|---|---|
| **P1–P3** | CAT 1, **13 January 2026** |
| **P4–P7** | CAT 2, **24 February 2026** |

★ marks the worst defect on each paper. The next entry is **P8**.

### P1 · AE II CAT 1 (13 Jan 2026) — header misprints; no unit code
- **Paper:** "ANALOGUE ELECTRONICS II CAT ONS"; "BACHELOR OF SCIENCE IN ELECTRICLAL AND ELECTRONIC
  ENGINEERING". No unit code.
- **Should be:** "CAT ONE"; "ELECTRICAL". The code, from CAT 2, is BEE 3205.
- **Severity:** cosmetic.

### P2 · AE II CAT 1 (13 Jan 2026) — no marks anywhere
- **Paper:** three questions; no marks on any question and no total.
- **Issue:** nothing shows how the marks split, so nothing can be reconciled.
- **How to handle:** treat the three questions as equal in weight unless told otherwise.
- **Severity:** marks allocation.

### P3 · AE II CAT 1 (13 Jan 2026), Q1 — "input resistance" used for the resistor $R_1$ ★
- **Paper:** "A non-inverting amplifier circuit has an input resistance of 10 kΩ and feedback resistance
  60 kΩ …"
- **Issue:** the input resistance of a non-inverting amplifier is very high — the signal goes straight into
  the + input. The 10 kΩ is the resistor from the − input to ground, usually $R_1$.
- **How to handle:** draw it as $R_1 = 10$ kΩ to ground and $R_f = 60$ kΩ, and say so in one line. Then
  $A_v = 1 + R_f/R_1$.
- **Severity:** wording — changes the circuit drawn if read literally.

### P4 · AE II CAT 2 (24 Feb 2026), Q1(a) — "Backhaussein"
- **Paper:** "State Backhaussein criteria of oscillation"
- **Should be:** the **Barkhausen** criteria.
- **Severity:** cosmetic — but use the right spelling in the answer.

### P5 · AE II CAT 2 (24 Feb 2026), Q1(b) — "Figure 4" for Figure 1
- **Paper:** "Figure 4 shows a Colpitts oscillator." The figure under it is captioned **Figure 1**, and the
  paper has no Figure 4.
- **Severity:** cosmetic.

### P6 · AE II CAT 2 (24 Feb 2026), Q3 — "monostable" on an astable circuit ★
- **Paper:** "Figure 3 shows a monostable multivibrator. a) Explain its operation b) Derive the expression
  for the period T of the output"
- **Issue:** the circuit has no trigger input and no diode across $C$. It is the op-amp **astable**
  (free-running) multivibrator: $C$ charges through $R$ towards the output, and $R_1$, $R_2$ feed a fraction
  of the output back to the + input. A monostable needs a trigger and has one stable state, so it has a
  pulse width, not a period. The question's own request for a period fits the astable.
- **How to handle:** explain and derive for the astable, and say in one line that the paper's name for it
  is wrong. `[added]` The standard result, with $\beta = R_2/(R_1 + R_2)$, is
  $T = 2RC\ln\!\big((1+\beta)/(1-\beta)\big)$ — to be checked against the handout when it is issued.
- **Severity:** wrong circuit name — changes what is explained.

### P7 · AE II CAT 2 (24 Feb 2026), Q2(b)(ii) — two answers run together
- **Paper:** "ii. High threshold voltage hysteresis"
- **Should be:** two items — the **high threshold voltage**, and the **hysteresis** (the gap between the two
  thresholds).
- **How to handle:** give both.
- **Severity:** wording.
