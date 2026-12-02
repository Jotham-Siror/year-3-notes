---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
file_role: formula-sheet
source: "BA (18 pp.) and PA (9 pp.)"
note: "Every equation in corrected form. Where the printed version differs, the flag ID is given."
tags: [formulas, equations, small-signal, common-emitter, class-a, load-line]
---

# Formula sheet — Analogue Electronics II

Every equation in **corrected** form, tagged to its page. `[added]` = not in the handouts.

## 01 — Basic BJT amplifiers

**Hybrid-π parameters**

| Tag | Equation | Source |
|---|---|---|
| `r-pi` | $r_\pi = \dfrac{V_T}{I_{BQ}} = \dfrac{\beta V_T}{I_{CQ}}$ | ·BA p5 |
| `g-m` | $g_m = \dfrac{I_{CQ}}{V_T}$ | ·BA p6 (named `[added]`) |
| `r-pi-g-m-beta` | $r_\pi\,g_m = \beta$ | ·BA p7 |
| — | $i_c = g_m v_\pi = \beta i_b$ | ·BA p6–p7 |
| `ic-early` | $I_C = I_S\exp\!\left(\dfrac{v_{BE}}{V_T}\right)\left(1 + \dfrac{V_{CE}}{V_A}\right)$ | ·BA p9 |
| `r-o` | $r_o = \dfrac{V_A}{I_{CQ}}$ | ·BA p9 (C3) |
| — | $R_{ib} = r_\pi$, $\quad R_{oc} = r_o$ | ·BA p11 |

**Common-emitter gains**

| Tag | Circuit | Equation | Source |
|---|---|---|---|
| `av-basic-ce` | $R_B$ in series with the base, no $r_o$ | $A_v = -g_m R_C\left(\dfrac{r_\pi}{r_\pi + R_B}\right)$ | ·BA p8 |
| `av-basic-ce-ro` | same, with $r_o$ | $A_v = -g_m (R_C \parallel r_o)\left(\dfrac{r_\pi}{r_\pi + R_B}\right)$ | ·BA p11 answer (V2) |
| `av-ce-divider` | divider bias, emitter grounded | $A_v = -g_m (r_o \parallel R_C)\left(\dfrac{R_1\parallel R_2\parallel r_\pi}{R_1\parallel R_2\parallel r_\pi + R_s}\right)$ | ·BA p13 (V3) |
| `r-ib-reflection` | emitter resistor | $R_{ib} = r_\pi + (1+\beta)R_E$ | ·BA p14 (C6) |
| `r-i-divider` | emitter resistor | $R_i = R_1 \parallel R_2 \parallel R_{ib}$ | ·BA p15 |
| `av-ce-re` | emitter resistor, $r_o$ neglected | $A_v = \dfrac{-\beta R_C}{r_\pi + (1+\beta)R_E}\left(\dfrac{R_i}{R_i + R_s}\right)$ | ·BA p15 |
| `av-ce-re-approx` | $R_i \gg R_s$, $(1+\beta)R_E \gg r_\pi$ | $A_v \approx -\dfrac{R_C}{R_E}$ | ·BA p15 |
| — | bypassed $R_{E2}$ | replace $R_E \to R_{E1}$ for ac; $R_E \to R_{E1} + R_{E2}$ for dc | ·BA p16 |

**Bias (dc) helpers used in the examples**

| Equation | Source |
|---|---|
| $I_{BQ} = \dfrac{V_{BB} - V_{BE(on)}}{R_B}$ | ·BA p11 `[added]` working |
| $R_{TH} = R_1 \parallel R_2$, $\quad V_{TH} = \dfrac{R_2}{R_1 + R_2}V_{CC}$, $\quad I_{BQ} = \dfrac{V_{TH} - V_{BE(on)}}{R_{TH} + (1+\beta)R_E}$ | `[added]` |
| $V^+ - V^- = I_C R_C + V_{CEQ} + I_E(R_{E1} + R_{E2})$ | ·BA p18 |

## 02 — Power amplifiers

| Tag | Equation | Source |
|---|---|---|
| — | Class A $\theta = 360°$; B $\theta = 180°$; AB $180° < \theta < 360°$; C $\theta \ll 180°$ | ·PA p1–p3 (V4, V5, C11) |
| `r-c-ac` | $r_c = R_C \parallel R_L$ | ·PA p5 |
| — | $v_{ce} + i_e r_E + i_c r_c = 0$ | ·PA p5 |
| — | $i_c = -\dfrac{v_{ce}}{r_c + r_E}$ | ·PA p5 (V6) |
| `ac-load-line` | $i_C = -\dfrac{v_{CE}}{r_c + r_E} + \left(I_{CQ} + \dfrac{V_{CEQ}}{r_c + r_E}\right)$ | ·PA p6 |
| `ac-load-line-slope` | slope $= -\dfrac{1}{r_c + r_E}$ | ·PA p6 |
| `ac-load-line-intercept` | $i_C$-axis: $I_{CQ} + \dfrac{V_{CEQ}}{r_c + r_E}$; $\quad v_{CE}$-axis: $V_{CEQ} + I_{CQ}(r_c + r_E)$ `[added]` | ·PA p6 |
| `class-a-limits` | $I_{C\min} = 0$, $I_{C\max} = 2I_{CQ}$; $\quad V_{CE\min} = 0$, $V_{CE\max} = 2V_{CEQ}$ | ·PA p8 |
| `p-out-ac` | $P_0 = V_{rms}I_{rms} = \dfrac{V_p I_p}{2}$ | ·PA p9 |
| — | $P_{0,\max} = \dfrac{V_{CEQ}I_{CQ}}{2}$, $\quad P_{DC} = V_{CC}I_{CQ}$ | `[added]` |
| `class-a-efficiency` | $\eta_{\max} = \dfrac{P_{0,\max}}{P_{DC}} = 25\ \%$ (load in the collector, $V_{CEQ} = V_{CC}/2$) | `[added]` |
