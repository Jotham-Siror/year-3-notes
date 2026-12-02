---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
section: "01 — Basic BJT Amplifiers"
source: "BA — 'BASIC BJT AMPLIERS.pdf', 18 pp."
pages: "1-18"
file_role: topic
subtopics:
  - "aims of the handout, analogue signals, linear amplifiers and superposition"
  - "dc (large-signal) and ac (small-signal) analysis; notation for total, dc, ac and phasor quantities"
  - "the BJT as a two-port network"
  - "input port: the diffusion resistance r_pi"
  - "output port: the transconductance g_m"
  - "the alternative form with the current gain beta; r_pi g_m = beta"
  - "voltage gain of the basic common-emitter circuit"
  - "the Early effect and the output resistance r_o"
  - "worked example: hybrid-pi parameters and gain (beta = 150)"
  - "input and output resistance of the transistor"
  - "common-emitter amplifier with voltage-divider bias"
  - "common-emitter amplifier with an emitter resistor; the resistance reflection rule"
  - "example: gain and input resistance of the Figure 8 circuit (unsolved in the handout)"
  - "emitter bypass capacitor: split emitter resistance"
  - "design example: a microphone amplifier to a gain of 33.3 (handout stops mid-way)"
key_equations: [r-pi, g-m, r-pi-g-m-beta, r-o, ic-early, av-basic-ce, av-basic-ce-ro, av-ce-divider, r-ib-reflection, r-i-divider, av-ce-re, av-ce-re-approx]
prerequisites: ["BJT dc biasing and the forward-active region (Analogue Electronics I, Semester 1)", "Thevenin equivalents, voltage division, parallel resistances"]
leads_to: ["ac load line and maximum symmetrical swing", "emitter follower and common-base amplifiers", "multistage amplifiers", "02-power-amplifiers"]
verification_flags: 11
tags: [bjt, small-signal, hybrid-pi, transconductance, diffusion-resistance, early-effect, output-resistance, common-emitter, emitter-resistor, resistance-reflection, bypass-capacitor, amplifier-design]
---

<!-- TAG LEGEND: [def] definition · [derivation] step-by-step working · [eq] key equation ·
  [ex] worked example with the lecturer's numbers · [exercise] unsolved problem in the source ·
  [fig] figure described from the rendered page · [added] NOT in the source, supplied here ·
  ·BA pN = page N of the handout · ⚠ VERIFY = flagged error, detail in _verification-log.md -->

# 01 — Basic BJT Amplifiers

Scope: the whole of the BA handout, 18 pages. It builds the small-signal (hybrid-$\pi$) model of the
BJT, uses it on the common-emitter (CE) amplifier in three forms — plain, with an emitter resistor,
and with a bypassed emitter resistor — and starts a design example that it does not finish.

**Figures.** Every figure is described here in words. The page images themselves are kept locally in
`_transcripts/images/basic-bjt-ampliers/` (untracked) — open the one named in each `[fig]` line.

---

## 1. What the handout sets out to do ·BA p1

`[def]` The handout opens with eight aims. Only the first two are covered in these 18 pages:

1. How a transistor amplifies a small time-varying signal; the small-signal models. **Covered.**
2. The three basic configurations; the CE amplifier. **CE covered; the other two are not.**
3. The ac load line and the maximum symmetrical swing; the emitter follower. **Not covered.**
4. The common-base amplifier. **Not covered.**
5. Comparing the three configurations. **Not covered.**
6. Multistage amplifiers. **Not covered.**
7. Signal power gain. **Not covered.**
8. A multistage design to a set output power. **Not covered** — the design that is started (§12) is single-stage.

Aims 3–8 are expected in later handouts. The ac load line does appear in 02 (power amplifiers).

## 2. Signals and linear amplifiers ·BA p1–p2

- `[def]` An **analogue signal** can take any value within its limits and can vary continuously with
  time. Circuits that process them are **analogue circuits**. ·BA p1
- `[def]` An **amplifier** makes a weak time-varying signal large enough to be useful. ·BA p1
- `[def]` A **linear amplifier** obeys superposition: the response to several independent inputs is
  the sum of the responses to each input alone. ·BA p1
- Because of superposition, the analysis splits in two:
  - **dc analysis** — ac source set to zero. Finds the Q-point. The handout calls this "large scale
    signal analysis"; the usual name is **large-signal analysis**. ⚠ VERIFY C1 ·BA p1
  - **ac analysis** — dc sources set to zero. Called **small-signal analysis**. ·BA p2
- `[fig]` Figure 1 ·BA p2: a block "Electronic Circuit" with two inputs (the dc supply $V_{DC}$ and
  the signal $V_I$) and one output $V_0$.
- `[fig]` Figure 2 ·BA p2: an audio chain — input signal → small-signal amplifier → power amplifier
  (fed from a dc power supply) → loudspeaker.

## 3. Notation ·BA p3

`[fig]` ·BA p3: the basic CE circuit — $V_{BB}$ in series with $V_s$ and $R_B$ drives the base; $R_C$
from $V_{CC}$ to the collector; output $v_0$ at the collector. Beside it, a textbook figure
(Fig. 10.33) of CE output characteristics with the dc and ac load lines.

| Written as | Meaning |
|---|---|
| $i_B,\ v_{BE}$ (lower-case, capital subscript) | total instantaneous value = dc + ac |
| $I_B,\ V_{BE}$ (capital, capital subscript) | dc value |
| $i_b,\ v_{be}$ (lower-case, lower-case subscript) | ac (signal) instantaneous value |
| $I_b,\ V_{be}$ (capital, lower-case subscript) | phasor value |

The printed table labels the third row only "instantaneous values" and writes the phasor as $V_b$.
⚠ VERIFY C2

## 4. The hybrid-$\pi$ model ·BA p3–p7

`[def]` The BJT is treated as a **two-port network**: input port base–emitter, output port
collector–emitter. ·BA p3 `[fig]` ·BA p4: a transistor symbol with $i_b$, $v_{be}$ on the B–E port and
$i_c$, $v_{ce}$ on the C–E port.

### 4.1 Symbols for this section

| Symbol | Meaning | Units | Typical |
|---|---|---|---|
| $r_\pi$ | diffusion (base–emitter input) resistance | $\Omega$ | a few k$\Omega$ |
| $g_m$ | transconductance | A/V (mA/V) | tens of mA/V |
| $\beta$ | ac common-emitter current gain | — | 50–300 |
| $V_T$ | thermal voltage | V | 0.026 V at room temperature |
| $I_S$ | saturation (scale) current | A | $10^{-15}$–$10^{-12}$ A |
| $I_{BQ},\ I_{CQ}$ | dc base and collector current at the Q-point | A | µA, mA |
| $v_\pi$ | small-signal base–emitter voltage (same as $v_{be}$) | V | mV |

### 4.2 Input port — the diffusion resistance $r_\pi$ ·BA p4–p5

`[fig]` ·BA p4: the $i_B$–$v_{BE}$ curve (for $V_{CE} = 1$ V and 2 V) with a small swing about the
Q-point. The slope there is $\Delta I_B/\Delta V_{BE}$; the input resistance is 1/slope.

Plain English: for small signals, the curve is a straight line at the Q-point. Its slope is a
conductance; the inverse is $r_\pi$.

$$v_{be} = r_\pi\, i_b$$

`[derivation]` Differentiate $i_B = \dfrac{I_S}{\beta}\exp\!\left(\dfrac{v_{BE}}{V_T}\right)$ at the Q-point:

$$\frac{1}{r_\pi} = \left.\frac{\partial i_B}{\partial v_{BE}}\right|_{Q} = \frac{1}{V_T}\cdot\frac{I_S}{\beta}\exp\!\left(\frac{v_{BE}}{V_T}\right) = \frac{I_{BQ}}{V_T}$$

`[eq: r-pi]`

$$\boxed{\;r_\pi = \frac{V_T}{I_{BQ}} = \frac{\beta V_T}{I_{CQ}}\;}$$

- $r_\pi$ is called the **diffusion resistance**. It depends on the Q-point. ·BA p5

### 4.3 Output port — the transconductance $g_m$ ·BA p5–p6

Assume first that $i_C$ does not depend on $v_{CE}$. Then $i_C$ depends only on $v_{BE}$:

$$i_c = \left.\frac{\partial i_C}{\partial v_{BE}}\right|_{Q} v_{be}, \qquad i_C = I_S\exp\!\left(\frac{v_{BE}}{V_T}\right)$$

$$\left.\frac{\partial i_C}{\partial v_{BE}}\right|_{Q} = \frac{1}{V_T}\, I_S\exp\!\left(\frac{v_{BE}}{V_T}\right) = \frac{I_{CQ}}{V_T}$$

`[added]` The handout never names this quantity in words. It is the **transconductance** $g_m$, and
Figure 3 uses it straight away:

`[eq: g-m]`

$$\boxed{\;g_m = \frac{I_{CQ}}{V_T}\;}$$

`[fig]` Figure 3 ·BA p6: $r_\pi$ between B and E; a dependent current source $g_m v_{be}$ from C to E.

### 4.4 Alternative form — current gain $\beta$ ·BA p6–p7

$$\Delta i_c = \left.\frac{\partial i_C}{\partial i_B}\right|_{Q}\Delta i_b, \qquad \frac{\partial i_C}{\partial i_B} = \beta$$

$$\boxed{\;i_c = \beta\, i_b\;}$$

- $\beta$ here is the **incremental (ac) common-emitter gain**. ·BA p7
- `[fig]` Figure 4 ·BA p7: same as Figure 3 but the source is $\beta i_b$.

`[eq: r-pi-g-m-beta]` Multiply the two results ·BA p7:

$$r_\pi g_m = \left(\frac{\beta V_T}{I_{CQ}}\right)\left(\frac{I_{CQ}}{V_T}\right) = \beta$$

So the two models are the same thing: $g_m v_\pi = g_m r_\pi i_b = \beta i_b$.

The handout adds that $\beta$ "does not vary with collector current". That is wrong: $\beta$ does
change with $I_C$; the analysis simply **assumes** it constant. ⚠ VERIFY V1 ·BA p7

### 4.5 Voltage gain of the basic CE circuit ·BA p8

`[fig]` ·BA p8: $V_s$ → $R_B$ → base; $r_\pi$ B–E; $g_m v_\pi$ C–E; $R_C$ across the output.

1. The source current flows through $R_C$ and makes a negative output:

$$V_0 = V_{ce} = -(g_m V_\pi)R_C$$

2. Voltage divider on the input side:

$$V_\pi = \frac{r_\pi}{r_\pi + R_B}V_s$$

3. Combine:

`[eq: av-basic-ce]`

$$\boxed{\;A_v = \frac{V_0}{V_s} = -g_m R_C\left(\frac{r_\pi}{r_\pi + R_B}\right)\;}$$

- $R_B$ = base resistor (Ω); $R_C$ = collector resistor (Ω); $V_s$ = source voltage (V).

## 5. The Early effect and $r_o$ ·BA p9–p10

`[def]` **Early effect**: the collector current rises slightly with $v_{CE}$. ·BA p9

`[eq: ic-early]`

$$I_C = I_S\exp\!\left(\frac{v_{BE}}{V_T}\right)\left(1 + \frac{V_{CE}}{V_A}\right)$$

- $V_A$ = **Early voltage**, positive, V (tens to hundreds of volts).

The output resistance is $r_o = \partial v_{CE}/\partial i_C$ at the Q-point:

$$\frac{1}{r_o} = \left.\frac{\partial i_C}{\partial v_{CE}}\right|_{Q} = \frac{1}{V_A}I_S\exp\!\left(\frac{v_{BE}}{V_T}\right) = \frac{I_{CQ}}{V_A}$$

(The printed middle step differentiates with respect to $i_C$; it should be $v_{CE}$. The result is
right. ⚠ VERIFY C3 ·BA p9)

`[eq: r-o]`

$$\boxed{\;r_o = \frac{V_A}{I_{CQ}}\;}$$

- $r_o$ sits **in parallel** with the dependent source (a Norton resistance). ·BA p9
- `[fig]` Figures 5 and 6 ·BA p10: Figures 3 and 4 with $r_o$ added from C to E; $R_{ib}$ marked
  looking into the base, $R_{oc}$ looking into the collector.

Note: the handout writes this resistance as $r_0$ (zero) and $r_o$ (letter o) in
different places. Same thing.

## 6. `[ex]` Hybrid-$\pi$ parameters and gain ·BA p11

**Given** (circuit of ·BA p3): $\beta = 150$, $V_{BE(on)} = 0.7$ V, $V_A = 150$ V, $V_{CC} = 5$ V,
$V_{BB} = 1.025$ V, $R_B = 100$ kΩ, $R_C = 6$ kΩ.
**Find** $g_m$, $r_\pi$, $r_o$, and the small-signal voltage gain.
**Printed answers:** $g_m = 18.7$ mA/V, $r_\pi = 8$ kΩ, $r_o = 308$ kΩ, $A_v = 8.17$.

`[added]` Full working ($V_T = 0.026$ V — not stated, but it is the value the printed answers use):

$$I_{BQ} = \frac{V_{BB} - V_{BE(on)}}{R_B} = \frac{1.025 - 0.7}{100\text{ k}\Omega} = 3.25\ \mu\text{A}$$

$$I_{CQ} = \beta I_{BQ} = 150 \times 3.25\ \mu\text{A} = 0.4875\text{ mA}$$

$$V_{CEQ} = V_{CC} - I_{CQ}R_C = 5 - 0.4875 \times 6 = 2.075\text{ V} \quad\text{(forward-active)}$$

$$g_m = \frac{I_{CQ}}{V_T} = \frac{0.4875}{0.026} = 18.75\text{ mA/V}$$

$$r_\pi = \frac{\beta V_T}{I_{CQ}} = \frac{150 \times 0.026}{0.4875} = 8.00\text{ k}\Omega$$

$$r_o = \frac{V_A}{I_{CQ}} = \frac{150}{0.4875} = 307.7\text{ k}\Omega$$

The printed gain uses $r_o$ in parallel with $R_C$:

$$R_C \parallel r_o = \frac{6 \times 307.7}{6 + 307.7} = 5.885\text{ k}\Omega$$

$$A_v = -g_m (R_C \parallel r_o)\left(\frac{r_\pi}{r_\pi + R_B}\right) = -18.75 \times 5.885 \times \frac{8}{108} = -8.17$$

- **The gain is negative** — the CE stage inverts. The printed answer drops the sign. ⚠ VERIFY V2
- **Trap:** the formula on ·BA p8 has no $r_o$. Using it gives $-18.75 \times 6 \times 8/108 = -8.33$.
  Since $V_A$ is given, include $r_o$: **$-8.17$**.
- The printed $g_m$ unit reads "18.7 m mA/V" — the extra "m" is a slip. ⚠ VERIFY C4

## 7. Input and output resistance of the transistor ·BA p11

- `[def]` Looking into the base: $R_{ib} = r_\pi$.
- `[def]` Looking into the collector: set independent sources to zero, so $V_\pi = 0$, so
  $g_m V_\pi = 0$ — an open circuit. What is left is $R_{oc} = r_o$.
- These two set how the transistor loads the circuits around it.

## 8. CE amplifier with voltage-divider bias ·BA p11–p13

`[fig]` Figure 7 ·BA p12: $R_1$ from $V_{CC}$ to the base, $R_2$ from base to ground, $R_C$ in the
collector, emitter grounded; source $v_s$ with $R_s$ coupled to the base through a capacitor.
`[fig]` ·BA p12 small-signal circuit: $V_s$, $R_s$, then $R_1 \parallel R_2$, $r_\pi$, $g_m V_\pi$,
$r_o$, $R_C$ all in parallel to ground.

$$V_0 = -g_m V_\pi\,(r_o \parallel R_C)$$

$$V_\pi = \frac{R_1 \parallel R_2 \parallel r_\pi}{R_1 \parallel R_2 \parallel r_\pi + R_s}V_s$$

`[eq: av-ce-divider]`

$$\boxed{\;A_v = -g_m (r_o \parallel R_C)\left(\frac{R_1 \parallel R_2 \parallel r_\pi}{R_1 \parallel R_2 \parallel r_\pi + R_s}\right)\;}$$

The printed version carries an extra $V_\pi$ inside the first bracket, which would give the gain
units of volts. ⚠ VERIFY V3 ·BA p13

**Why this circuit is not practical** ·BA p13: the bias rests on the drop across $R_2$ alone. A small
change in a resistor or in the transistor can push it into cut-off or saturation. Adding $R_E$
fixes this.

## 9. CE amplifier with an emitter resistor ·BA p13–p15

`[fig]` Figure 8 ·BA p13: $V_{CC} = 10$ V, $R_1 = 56$ kΩ, $R_2 = 12.2$ kΩ, $R_C = 2$ kΩ,
$R_E = 0.4$ kΩ (not bypassed), $R_s = 0.5$ kΩ, coupling capacitor $C_C$.
`[fig]` ·BA p14 small-signal circuit: $R_1 \parallel R_2 = 10$ kΩ; $r_\pi$ and $R_E$ in the base–emitter
path; source $\beta I_b$; $R_C = 2$ kΩ. (The figure prints $R_s = 0.5\ \Omega$; Figure 8 says 0.5 kΩ.
⚠ VERIFY C7)

- The emitter is not grounded, but it is **still called a common-emitter** circuit. ·BA p13
- $R_E$ makes the gain depend less on $\beta$ — the same benefit it gives the dc bias. ·BA p13
- Here $V_A = \infty$, so $r_o$ is dropped. ·BA p14

Output:

$$V_0 = -(\beta I_b)R_C$$

(printed as $\beta I_0$ — ⚠ VERIFY C5)

### 9.1 Input resistance — the reflection rule ·BA p14

Loop round the input:

$$V_{in} = I_b r_\pi + (I_b + \beta I_b)R_E$$

`[eq: r-ib-reflection]`

$$\boxed{\;R_{ib} = \frac{V_{in}}{I_b} = r_\pi + (1 + \beta)R_E\;}$$

- `[def]` **Resistance reflection rule:** a resistance in the emitter looks $(1+\beta)$ times larger
  when seen from the base.
- The handout labels this $R_{in}$ on the page, but calls it $R_{ib}$ in the text and then uses
  $R_{in}$ for the next quantity. ⚠ VERIFY C6

`[eq: r-i-divider]` Input resistance of the whole amplifier ·BA p15:

$$R_i = R_1 \parallel R_2 \parallel R_{ib}$$

### 9.2 Voltage gain ·BA p15

$$V_{in} = \frac{R_i}{R_i + R_s}V_s, \qquad I_b = \frac{V_{in}}{R_{ib}}$$

$$A_v = \frac{V_0}{V_s} = \frac{-(\beta I_b)R_C}{V_s} = -\beta R_C\,\frac{V_{in}}{R_{ib}}\cdot\frac{1}{V_s}$$

(the printed middle line loses the minus sign — ⚠ VERIFY C8)

`[eq: av-ce-re]`

$$\boxed{\;A_v = \frac{-\beta R_C}{r_\pi + (1+\beta)R_E}\left(\frac{R_i}{R_i + R_s}\right)\;}$$

`[eq: av-ce-re-approx]` If $R_i \gg R_s$ and $(1+\beta)R_E \gg r_\pi$:

$$\boxed{\;A_v \approx \frac{-\beta R_C}{(1+\beta)R_E} \approx -\frac{R_C}{R_E}\;}$$

- The gain now hardly depends on $\beta$. The designer controls it with two resistors. ·BA p15
- The price: **a smaller gain**. ·BA p15

### 9.3 `[exercise]` Figure 8 — gain and input resistance ·BA p15–p16

**Set:** find the small-signal voltage gain and input resistance of Figure 8, with $\beta = 100$,
$V_{BE(on)} = 0.7$ V, $V_A = \infty$. The handout opens a bracket and stops — no working, no answer.

`[added]` Solution ($V_T = 0.026$ V):

1. Thevenin of the bias divider:

$$R_{TH} = R_1 \parallel R_2 = \frac{56 \times 12.2}{68.2} = 10.02\text{ k}\Omega$$

$$V_{TH} = \frac{R_2}{R_1 + R_2}V_{CC} = \frac{12.2}{68.2}\times 10 = 1.789\text{ V}$$

2. Base current:

$$I_{BQ} = \frac{V_{TH} - V_{BE(on)}}{R_{TH} + (1+\beta)R_E} = \frac{1.789 - 0.7}{10.02 + 101 \times 0.4} = \frac{1.089}{50.42} = 21.6\ \mu\text{A}$$

3. Collector current and check:

$$I_{CQ} = \beta I_{BQ} = 2.16\text{ mA}$$

$$V_{CEQ} = V_{CC} - I_{CQ}R_C - I_{EQ}R_E = 10 - 2.16 \times 2 - 2.18 \times 0.4 = 4.81\text{ V} \quad\text{(forward-active)}$$

4. Small-signal parameter:

$$r_\pi = \frac{\beta V_T}{I_{CQ}} = \frac{100 \times 0.026}{2.16} = 1.20\text{ k}\Omega$$

5. Resistance into the base:

$$R_{ib} = r_\pi + (1+\beta)R_E = 1.20 + 101 \times 0.4 = 41.6\text{ k}\Omega$$

6. Amplifier input resistance:

$$R_i = R_{TH} \parallel R_{ib} = \frac{10.02 \times 41.6}{10.02 + 41.6} = 8.07\text{ k}\Omega$$

7. Gain:

$$A_v = \frac{-100 \times 2}{41.6}\left(\frac{8.07}{8.07 + 0.5}\right) = -4.81 \times 0.942 = -4.53$$

**Answer:** $A_v = -4.53$, $R_i = 8.07$ kΩ. The approximation $-R_C/R_E$ gives $-5.0$ — about 10 %
high, because $R_i \gg R_s$ only roughly holds and $r_\pi$ is not negligible.

## 10. Emitter bypass capacitor ·BA p16

- A large $R_E$ may be needed for the dc design but cuts the ac gain too far. ·BA p16
- `[def]` Split it into $R_{E1}$ and $R_{E2}$ and put a **bypass capacitor** $C_E$ across $R_{E2}$.
  $C_E$ is a short circuit for ac.
- Both resistors count for **dc**; only $R_{E1}$ counts for **ac**.
- So: ac gain stability comes from $R_{E1}$; most of the dc stability comes from $R_{E2}$.
- `[fig]` Figure 9 ·BA p16: $V^+ = +5$ V through $R_C$ to the collector; base to ground through
  $R_B = 100$ kΩ; source $V_s$ with $R_s = 0.5$ kΩ through $C_C$; emitter → $R_{E1}$ → $R_{E2}$ →
  $-5$ V, with $C_E$ across $R_{E2}$.

In the gain formula of §9.2, $R_E$ becomes $R_{E1}$ and $R_1 \parallel R_2$ becomes $R_B$:

$$A_v = \frac{-\beta R_C}{r_\pi + (1+\beta)R_{E1}}\left(\frac{R_i}{R_i + R_s}\right), \qquad R_i = R_B \parallel \left[r_\pi + (1+\beta)R_{E1}\right]$$

`[added]` — the substitution is not written out in the handout.

## 11. `[ex]` Design: a microphone amplifier ·BA p17–p18

**Specification:** the Figure 9 circuit must take a 12 mV sinusoid from a microphone (output
resistance 0.5 kΩ) to 0.4 V.
**Choices:** nominal $\beta = 100$ (range $75 \le \beta \le 125$), $V_{BE(on)} = 0.7$ V, $V_A = \infty$;
exact resistor values assumed available for the first pass.

1. Gain needed:

$$|A_v| = \frac{0.4\text{ V}}{12\text{ mV}} = 33.3$$

2. Approximate gain $|A_v| \approx R_C/R_{E1}$ is optimistic, so aim higher:

$$\frac{R_C}{R_{E1}} = 40 \quad\Rightarrow\quad R_C = 40R_{E1}$$

3. Base–emitter loop, choosing $I_{EQ} = 0.20$ mA:

$$5 = I_B R_B + V_{BE(on)} + I_E(R_{E1} + R_{E2})$$

$$5 = \frac{0.20}{101}(100) + 0.70 + 0.20(R_{E1} + R_{E2})$$

$$R_{E1} + R_{E2} = 20.5\text{ k}\Omega$$

4. Collector–emitter loop, with $I_E \approx I_C$ and $V_{CEQ} = 4$ V:

$$5 + 5 = I_C R_C + V_{CEQ} + I_E(R_{E1} + R_{E2})$$

$$10 = 0.2R_C + 4 + 0.2(20.5)$$

$$R_C = 9.5\text{ k}\Omega$$

5. Then:

$$R_{E1} = \frac{R_C}{40} = \frac{9.5}{40} = 0.238\text{ k}\Omega$$

**Trade-offs** ·BA p18: pick standard values $R_{E1} = 240\ \Omega$, $R_{E2} = 20$ kΩ, $R_C = 10$ kΩ, and
check the effect of $\beta$. **The handout stops mid-sentence here** — it never gives the $\beta$
values or the results.

`[added]` The check, at the three values the specification names ($V_T = 0.026$ V, gain formula of §10):

| $\beta$ | $I_{CQ}$ (mA) | $V_{CEQ}$ (V) | $r_\pi$ (kΩ) | $R_i$ (kΩ) | $A_v$ | output for 12 mV |
|---|---|---|---|---|---|---|
| 75 | 0.197 | 3.99 | 9.91 | 22.0 | $-26.1$ | 0.31 V |
| 100 | 0.200 | 3.90 | 12.97 | 27.1 | $-26.4$ | 0.32 V |
| 125 | 0.203 | 3.83 | 16.03 | 31.6 | $-26.6$ | 0.32 V |

- The gain barely moves across the whole $\beta$ range — that is what $R_{E1}$ buys.
- **But it misses the target.** $|A_v| \approx 26$, not 33.3, because $r_\pi$ (10–16 kΩ) is not small
  next to $(1+\beta)R_{E1}$ (18–30 kΩ). Setting $R_C/R_{E1} = 40$ was not optimistic enough. A second
  pass would lower $R_{E1}$.
- This continuation is ours. Confirm with the lecturer how the handout's own version ends.
