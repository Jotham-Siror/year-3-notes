---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
file_role: nomenclature
source: "BA (18 pp.) and PA (9 pp.)"
tags: [symbols, units, notation, clashes]
---

# Nomenclature — Analogue Electronics II

## Notation rule ·BA p3

| Form | Example | Meaning |
|---|---|---|
| lower-case, CAPITAL subscript | $i_C,\ v_{CE}$ | total instantaneous (dc + ac) |
| CAPITAL, CAPITAL subscript | $I_C,\ V_{CE}$ | dc |
| lower-case, lower-case subscript | $i_c,\ v_{ce}$ | ac part only |
| CAPITAL, lower-case subscript | $I_c,\ V_{ce}$ | phasor |

A trailing $Q$ marks the Q-point: $I_{CQ}$, $V_{CEQ}$, $I_{BQ}$.

## Symbols

| Symbol | Meaning | Units | Typical | First used |
|---|---|---|---|---|
| $\beta$ | ac common-emitter current gain, $\partial i_C/\partial i_B$ | — | 50–300 | ·BA p4 |
| $g_m$ | transconductance, $I_{CQ}/V_T$ | A/V | 10–100 mA/V | ·BA p6 |
| $r_\pi$ | diffusion (base–emitter input) resistance, $\beta V_T/I_{CQ}$ | Ω | 1–20 kΩ | ·BA p4 |
| $r_o$ (also printed $r_0$) | transistor output resistance, $V_A/I_{CQ}$ | Ω | 50 kΩ–1 MΩ | ·BA p9 |
| $V_T$ | thermal voltage | V | 0.026 V | ·BA p5 |
| $V_A$ | Early voltage | V | 50–300 V | ·BA p9 |
| $I_S$ (also printed $I_s$) | saturation (scale) current | A | $10^{-15}$–$10^{-12}$ A | ·BA p5 |
| $V_{BE(on)}$ | base–emitter turn-on voltage | V | 0.7 V | ·BA p11 |
| $v_\pi$, $V_\pi$ | small-signal base–emitter voltage (same as $v_{be}$) | V | mV | ·BA p6 |
| $R_{ib}$ | resistance looking into the base | Ω | — | ·BA p10 |
| $R_{oc}$ | resistance looking into the collector, $= r_o$ | Ω | — | ·BA p10 |
| $R_i$ (also $R_{in}$) | input resistance of the whole amplifier | Ω | — | ·BA p12 |
| $R_o$ | output resistance of the whole amplifier | Ω | — | ·BA p12 |
| $R_s$ | source (signal generator) resistance | Ω | 0.5 kΩ in the examples | ·BA p12 |
| $R_B$ | base bias resistor | Ω | 100 kΩ | ·BA p3 |
| $R_1,\ R_2$ | voltage-divider bias resistors | Ω | — | ·BA p12 |
| $R_C$ | collector resistor | Ω | — | ·BA p3 |
| $R_E$ | emitter resistor | Ω | — | ·BA p13 |
| $R_{E1},\ R_{E2}$ | unbypassed / bypassed parts of the emitter resistor | Ω | — | ·BA p16 |
| $C_C,\ C_E$ | coupling / emitter bypass capacitor | F | — | ·BA p13, p16 |
| $A_v$ | small-signal voltage gain $V_0/V_s$ | V/V | — | ·BA p8 |
| $R_L$ | load resistance | Ω | — | ·PA p5 |
| $r_c$ | ac collector resistance, $R_C \parallel R_L$ | Ω | — | ·PA p5 |
| $r_E$ (also printed $r_e$) | ac emitter resistance — here $= R_E$ | Ω | — | ·PA p5 |
| $\theta$ (printed $\omega t$) | conduction angle | degrees | 360°, 180°, … | ·PA p1 |
| $V_p,\ I_p$ | peak ac output voltage, current | V, A | — | ·PA p9 |
| $P_0$ | ac output power | W | — | ·PA p9 |
| $P_{DC}$ | dc power from the supply `[added]` | W | — | — |
| $\eta$ | conversion efficiency `[added]` | % | 25 % max, Class A | — |

## Clash table — the look-alikes that cost marks

| Looks like | Is | Not to be confused with |
|---|---|---|
| $r_e$ in the **power amplifier** handout | the external emitter resistor $R_E$ (ac) | the textbook **intrinsic** emitter resistance $r_e = V_T/I_E$ (≈ 13 Ω at 2 mA). Different quantity, different size |
| $r_o$ / $r_0$ | transistor output resistance | $R_o$ (amplifier output resistance) and $V_0$ / $v_0$ (output voltage). Zero and letter "o" are used interchangeably |
| $r_c$ (small) | $R_C \parallel R_L$ | $R_C$ (capital) — the collector resistor alone |
| $R_{in}$ | printed for **both** $R_{ib}$ (·BA p14) **and** $R_i$ (·BA p15) | Use $R_{ib}$ = into the base; $R_i$ = whole amplifier, including the bias resistors |
| $I_0$ (·BA p14) | a misprint for $I_b$ | the output current |
| $\beta$ vs $g_m$ | $\beta$ is current-to-current (no units); $g_m$ is voltage-to-current (A/V) | They are linked: $g_m r_\pi = \beta$ |
| $V_T$ vs $V_A$ | thermal voltage (26 mV) vs Early voltage (~100 V) | — |
| $I_S$ vs $R_s$ vs $I_s$ | saturation current; source resistance | the handout writes $I_s$ and $I_S$ for the same saturation current |
| $\omega t$ in the class table | the conduction angle $\theta$ | the running phase of the signal |

$\beta$ means the **current gain** throughout these two handouts. (In Analogue Electronics I, Lesson
7, it also meant the feedback fraction — not used here.)
