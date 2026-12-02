---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
semester: "Year 3, Semester 2"
file_role: index
source: "2 handouts, 27 pages"
built: "Two passes. First a page-by-page transcript of each handout (_transcripts/, untracked). Then every page rendered and read against the transcript; equations rewritten in LaTeX; every number recomputed; errors flagged inline and logged; both unfinished items completed and tagged [added]."
coverage: "27/27 pages. Both handouts are internally incomplete — see the Gap map."
total_verification_flags: 17
substantive_flags: 6
cosmetic_flags: 11
tags: [analogue-electronics, bjt, small-signal, hybrid-pi, common-emitter, power-amplifiers, class-a, load-line]
---

# Analogue Electronics II — Knowledge Base Index

**What this is.** A checked map of every handout issued so far for Analogue Electronics II. Start
here, then open the topic file you need.

**Status.** 2 handouts, 27 pages, 17 defects logged. More handouts are expected; add each as the
next numbered file.

**Unit code BEE 3205.** Neither handout prints one; the code comes from the unit's CAT 2
(24 Feb 2026). Not BEE 3203 or BEE 3206, its Semester 2 neighbours.

> Operating instructions live in `CLAUDE.md` at the repository root, not here.

---

## Handout register

| Code | Handout | Pages | Topic file | Cite as |
|---|---|---|---|---|
| **BA** | `BASIC BJT AMPLIERS.pdf` (title misspelt on the handout) | 18 | `01-basic-bjt-amplifiers.md` | ·BA p7 |
| **PA** | `Power Amplifier-Class A.pdf` | 9 | `02-power-amplifiers.md` | ·PA p5 |

Page numbers are the handouts' own "Page N of M", which match the PDF pages.

**One file per handout**, in the order issued — the rule for progressive handouts in
`docs/kb-format.md`. Do not split by theme; the course's final topic map is not known yet.

## Topic map

| Topic | File | Pages | Worked examples | Exercises |
|---|---|---|---|---|
| Linear amplifiers, dc vs ac analysis, notation | `01` §2–3 | ·BA p1–p3 | — | — |
| Hybrid-π model: $r_\pi$, $g_m$, $\beta$, $r_o$ | `01` §4–5 | ·BA p3–p10 | — | — |
| Hybrid-π parameters and gain, $\beta = 150$ | `01` §6 | ·BA p11 | **1** (answers only; working `[added]`) | — |
| CE with divider bias | `01` §8 | ·BA p11–p13 | — | — |
| CE with emitter resistor; reflection rule | `01` §9 | ·BA p13–p15 | — | **1** (Figure 8; solved `[added]`) |
| Emitter bypass capacitor | `01` §10 | ·BA p16 | — | — |
| Design: microphone amplifier | `01` §11 | ·BA p17–p18 | **1** (unfinished; completed `[added]`) | — |
| Power amplifier classes A, B, AB, C | `02` §1–2 | ·PA p1–p4 | — | — |
| Class A: dc and ac load lines | `02` §3 | ·PA p5–p7 | — | — |
| Class A: maximum swing and output power | `02` §4 | ·PA p8–p9 | — | — |

**Every worked example and exercise in the handouts: 3.** All three are covered in `01`. The power
amplifier handout has none.

## Dependency order

1. `01` §2–5 — the small-signal model. Everything else uses it.
2. `01` §6–11 — the CE amplifier in its three forms.
3. `02` — power amplifiers. Needs the Q-point and load-line ideas, not the hybrid-π model.

**From Semester 1.** BJT biasing and the dc load line are in Analogue Electronics I
(`Semester 1/analogue-electronics/knowledge-base/`, files `06` and `13`). The $h$-parameter model
there (`16`) is a **different** small-signal model from the hybrid-π used here; they describe the
same transistor ($h_{fe} \approx \beta$, $h_{ie} \approx r_\pi$).

## Verification summary

Full detail in `_verification-log.md`. The ones most likely to cost marks:

| ID | Where | In one line |
|---|---|---|
| **V2** | ·BA p11 | Printed answer $A_v = 8.17$ has lost its minus sign: **$-8.17$** |
| **V3** | ·BA p13 | Divider-bias CE gain has a stray $V_\pi$; drop it |
| **V4** | ·PA p2 | Class B conducts for **180°**, not "0" |
| **V5** | ·PA p3 | Two Class C bullets pasted under Class AB — ignore them for AB |
| **V6** | ·PA p5 | Double minus in eq (2): $i_c = -v_{ce}/(r_c + r_E)$ |
| **C9** | ·PA p5 | $r_e$ here means $R_E$, not the textbook $V_T/I_E$ |

## Gap map

| Gap | Where | Handled |
|---|---|---|
| Example on Figure 8 has no working and no answer | ·BA p15–p16 | Solved `[added]`: $A_v = -4.53$, $R_i = 8.07$ kΩ |
| Design example stops mid-sentence | ·BA p18 | Completed `[added]`; standard values give $\lvert A_v\rvert \approx 26$, **short of the 33.3 target** |
| Aims 3–8 of the BA handout not covered (ac load line for small signals, emitter follower, common-base, comparison, multistage, power gain) | ·BA p1 | Expected in later handouts |
| Efficiency promised in the heading, never derived | ·PA p8–p9 | Standard result added, `[added]`: $\eta_{\max} = 25\ \%$ |
| Class D listed, never described | ·PA p1 | Noted |
| $V_T$ never stated | ·BA p11 | 0.026 V, the value the printed answers imply |

## Figures

The handouts' figures are **not** reproduced in the topic files — several are textbook or web images
(·BA p3 "Fig. 10.33", ·PA p7 "Fig 3.5", the ·PA p2–p4 waveforms). Each is described in words with a
`[fig]` tag. Cropped page images for local viewing sit in `_transcripts/images/`, untracked.

## Files

| File | Holds |
|---|---|
| `01-basic-bjt-amplifiers.md` | handout BA |
| `02-power-amplifiers.md` | handout PA |
| `_nomenclature.md` | every symbol, and the clash table |
| `_formula-sheet.md` | every equation, corrected, tagged to its page |
| `_verification-log.md` | every defect, every gap, every recomputed number; § Exam papers for the CATs |
| `past-papers/` | two 2026 CATs, transcribed. **Both are op-amp papers — neither handout covers them yet.** Start at `00-past-papers-index.md` |
| `_transcripts/` | **untracked** first-pass transcripts and figure crops. Where a transcript and a topic file disagree, **the topic file wins** |
