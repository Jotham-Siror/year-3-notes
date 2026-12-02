---
kb: "Analogue Electronics II — BEE 3205"
course_code: "BEE 3205"
lecturer: "withheld"
section: "02 — Power Amplifiers and the Class A Amplifier"
source: "PA — 'Power Amplifier-Class A.pdf', 9 pp."
pages: "1-9"
file_role: topic
subtopics:
  - "small-signal versus power amplifiers; the two concerns: maximum ac power and conversion efficiency"
  - "what a power transistor needs"
  - "classification by conduction angle: Class A, B, AB, C (D named only)"
  - "Class C and the tank circuit"
  - "why power amplifiers are analysed graphically"
  - "the RC-coupled Class A amplifier: dc and ac load lines"
  - "derivation of the ac load line: slope and intercepts"
  - "maximum symmetrical swing: the simplifications"
  - "maximum output ac power (handout stops here; efficiency not derived)"
key_equations: [r-c-ac, ac-load-line, ac-load-line-slope, ac-load-line-intercept, class-a-limits, p-out-ac, class-a-efficiency]
prerequisites: ["01-basic-bjt-amplifiers (Q-point, CE amplifier)", "dc load line and CE output characteristics (Analogue Electronics I, Semester 1)"]
leads_to: ["Class B push-pull analysis and efficiency", "Class AB biasing", "transformer-coupled Class A"]
verification_flags: 6
tags: [power-amplifier, class-a, class-b, class-ab, class-c, conduction-angle, push-pull, tank-circuit, dc-load-line, ac-load-line, maximum-swing, output-power, efficiency]
---

<!-- TAG LEGEND: [def] definition · [derivation] step-by-step working · [eq] key equation ·
  [ex] worked example with the lecturer's numbers · [exercise] unsolved problem in the source ·
  [fig] figure described from the rendered page · [added] NOT in the source, supplied here ·
  ·PA pN = page N of the handout · ⚠ VERIFY = flagged error, detail in _verification-log.md -->

# 02 — Power Amplifiers and the Class A Amplifier

Scope: the whole of the PA handout, 9 pages. The file is titled "Class A" but the first four pages
classify all the amplifier classes. Pages 5–9 analyse the RC-coupled Class A amplifier with load
lines. **The handout ends at the output-power formula** — the efficiency its heading promises is
never derived. There are **no worked examples and no exercises** in this handout.

**Figures.** Described in words here. Page images are kept locally in
`_transcripts/images/power-amplifier-class-a/` (untracked).

---

## 1. Why power amplifiers ·PA p1

- Small-signal amplifiers: voltage and current swings are **small** next to the transistor's limits.
  They give distortion-free voltage gain and are used for signal processing.
- Every system must finally **deliver power** to a load — a motor, a loudspeaker. The last one or two
  stages do this: the **power amplifiers**.
- `[def]` The handout's working definition: a power amplifier delivers $P > \tfrac{1}{2}$ W.

**The two concerns** ·PA p1:

1. What is the **maximum ac power** delivered to the load?
2. What is the **maximum conversion efficiency**?

**What a power transistor needs** ·PA p1:

- large surface area, to handle large power;
- small resistances, to allow large currents;
- cooling — metal cases, mounted at the back of equipment for natural cooling.

## 2. Classification ·PA p1–p4

`[def]` Classes are set by **how much of the input cycle the output current flows for** — the
**conduction angle** $\theta$. ·PA p1

The handout writes the conduction angle as "$\omega t$". $\omega t$ is the running phase of the
signal, not the angle conducted. Read "$\omega t = 360°$" as "$\theta = 360°$". ⚠ VERIFY C11

| Class | Q-point | Conduction angle | Output current |
|---|---|---|---|
| **A** | mid active region | $\theta = 360°$ — the whole cycle | full sine about $I_{CQ}$ |
| **B** | at cut-off, $I_{CQ} = 0$ | $\theta = 180°$ | half-wave |
| **AB** | just above cut-off, $I_{CQ} \neq 0$ (small) | $180° < \theta < 360°$ | sine clipped for less than half the cycle |
| **C** | below cut-off | $\theta \ll 180°$ | short pulses |
| **D** | — | named in the list only | not described |

### 2.1 Class A ·PA p1–p2

- Collector current flows for the **whole cycle**.
- `[fig]` ·PA p2: input sine $\pm V_p$; output current a full sine riding on $I_{CQ}$ (the "dc biasing
  point").
- `[fig]` ·PA p2: a divider-biased CE stage ($R_1$, $R_2$, $R_L$ in the collector, $R_E$ with
  bypass $C_E$, input capacitor $C_1$) with the output sine centred on the bias level.
- **Small-signal amplifiers work in Class A.**

### 2.2 Class B ·PA p2–p3

- Q-point at cut-off: $I_{CQ} = 0$. The base–emitter junction is forward-biased only on the positive
  half-cycle; on the negative half the transistor does not conduct.
- To use it, **two transistors** are connected in a **push-pull** configuration: one handles the
  upper half-cycle, the other the lower.
- The handout prints the conduction angle as $\omega t = 0$. It is **180°** — half the cycle, as its
  own figure shows. ⚠ VERIFY V4
- `[fig]` ·PA p3: input sine; output current half-wave pulses from zero.

### 2.3 Class AB ·PA p3

- Conducts for **more than 180°** (and less than 360°); $I_{CQ} \neq 0$.
- `[fig]` ·PA p3: output current a sine about a small $I_{CQ}$, flat at zero for part of each
  negative half-cycle.
- The handout also lists two more bullets under AB — "the transistor is not put in the active region
  for most parts of the input signal" and "the output contains sharp pulses only". **Both belong to
  Class C** (they are repeated there word for word) and are false for AB, as the AB figure shows.
  ⚠ VERIFY V5

### 2.4 Class C ·PA p3–p4

- Conducts for **much less than 180°**.
- The transistor is outside the active region for most of the cycle; the output is **sharp pulses**.
- The pulses drive a **tank circuit** (high $Q$, low loss) that rings at the input frequency, so the
  output is a sine again.
- The handout gives the efficiency as **around 95 %**.
- `[fig]` ·PA p4: (a) collector-current pulses of width $t_{on}$ in each period $T$; (b) ideal Class C
  waveforms — $v_{in}$, $i_c$ pulses, and the collector voltage dipping to $V_{CE(sat)}$.

### 2.5 Why the analysis is graphical ·PA p4

- Small-signal amplifiers are analysed in the **linear** region.
- Power amplifiers use **both** the linear and the non-linear parts of the $i_C$–$v_{BE}$ curve, so
  they are analysed **graphically**, with load lines.
- `[fig]` ·PA p4: $i_C$ against $v_{BE}$ — zero up to about 0.5 V, rising steeply by 0.7 V.

## 3. The RC-coupled Class A amplifier ·PA p5–p7

`[fig]` Figure 1 ·PA p5: $V_{CC}$ feeds the collector through $R_C$ and the base through $R_B$;
$R_E$ in the emitter, **not bypassed**; source $V_s$ coupled through a capacitor $C$; load $R_L$
coupled from the collector through a second capacitor $C$.

**Two load lines** ·PA p5:

- **dc:** capacitors are open circuits. The collector sees $R_C + R_E$.
- **ac:** dc sources grounded, capacitors shorted. The collector sees $R_C \parallel R_L$ (plus $R_E$).
- Different resistances, so **two different load lines**.

### 3.1 Symbols for this section

| Symbol | Meaning | Units |
|---|---|---|
| $r_c$ | ac resistance in the collector, $R_C \parallel R_L$ | Ω |
| $r_E$ (also printed $r_e$) | ac resistance in the emitter — here just $R_E$ | Ω |
| $i_C,\ v_{CE}$ | total collector current and collector–emitter voltage | A, V |
| $i_c,\ v_{ce}$ | their ac parts | A, V |
| $I_{CQ},\ V_{CEQ}$ | Q-point values | A, V |

⚠ **Look-alike:** $r_e$ in this handout means the external emitter resistance $R_E$, **not** the
transistor's internal emitter resistance $V_T/I_E$ that many textbooks call $r_e$. ⚠ VERIFY C9

### 3.2 `[derivation]` The ac load line ·PA p5–p6

`[fig]` ·PA p5 ac equivalent: $V_{in}$ and $r_B$ at the base; $r_E$ in the emitter; $r_c$ in the
collector.

`[eq: r-c-ac]`

$$r_c = R_C \parallel R_L$$

1. KVL round the collector loop, ac only:

$$v_{ce} + i_e r_E + i_c r_c = 0 \qquad (1)$$

2. With $i_e \approx i_c$:

$$i_c = -\frac{v_{ce}}{r_c + r_E} \qquad (2)$$

(printed with a double minus, $-\dfrac{-v_{ce}}{r_c + r_e}$ — ⚠ VERIFY V6)

3. Total = dc + ac:

$$i_C = i_c + I_{CQ} \quad\Rightarrow\quad i_c = i_C - I_{CQ} \qquad (3)$$

$$v_{ce} = v_{CE} - V_{CEQ} \qquad (4)$$

(printed $V_{CQ}$ — ⚠ VERIFY C10)

4. Put (2) and (4) into (3):

$$i_C - I_{CQ} = -\frac{v_{CE}}{r_c + r_E} + \frac{V_{CEQ}}{r_c + r_E}$$

`[eq: ac-load-line]`

$$\boxed{\;i_C = -\frac{v_{CE}}{r_c + r_E} + \left(I_{CQ} + \frac{V_{CEQ}}{r_c + r_E}\right)\;} \qquad (5)$$

5. Compare with $y = mx + c$:

`[eq: ac-load-line-slope]`

$$\text{slope} = -\frac{1}{r_c + r_E}$$

`[eq: ac-load-line-intercept]`

$$\text{vertical intercept} = I_{CQ} + \frac{V_{CEQ}}{r_c + r_E}$$

`[added]` Horizontal intercept (set $i_C = 0$ in (5)) — shown on the figure but not written out:

$$v_{CE} = V_{CEQ} + I_{CQ}(r_c + r_E)$$

6. If $r_c \gg r_E$ ·PA p6: intercepts become $I_{CQ} + V_{CEQ}/r_c$ (marked "AC saturation") and
   $V_{CEQ} + I_{CQ} r_c$ (marked "AC cutoff").

- `[fig]` ·PA p6: the ac load line alone, with those two intercepts.
- `[fig]` ·PA p7: a textbook plot of CE output characteristics with the **dc** load line from
  $V_{CC}/R_C$ down to $V_{CC}$; saturation and cut-off regions shaded; points P, Q, R on the line.
- The ac line passes through the **same Q-point** as the dc line, but is steeper (it sees less
  resistance). ·PA p7

## 4. Maximum output power ·PA p8–p9

`[fig]` ·PA p8: output characteristics with a load line from $V_{CC}/R_L$ to $V_{CC}$ and the
Q-point marked at $(V_{CEQ}, I_{CQ})$. This figure is for a circuit with $R_L$ directly in the
collector (like the ·PA p2 circuit), not for Figure 1.

**Simplifications** — the ideal case, Q-point in the middle of the load line ·PA p8:

`[eq: class-a-limits]`

$$I_{C\,\min} = 0, \qquad I_{C\,\max} = 2I_{CQ} = I_{C\,\text{sat}}$$

$$V_{CE\,\min} = 0, \qquad V_{CE\,\max} = 2V_{CEQ}$$

`[fig]` ·PA p9: the load line from the saturation point ($2I_{CQ}$) to the cut-off point, with a
sine of current swinging about $I_{CQ}$ (left) and a sine of voltage of peak $V_p$ about $V_{CEQ}$
(below).

`[eq: p-out-ac]` Output ac power ·PA p9:

$$P_0 = V_{rms}I_{rms} = \frac{V_p}{\sqrt{2}}\cdot\frac{I_p}{\sqrt{2}} = \frac{V_p I_p}{2}$$

- $V_p$, $I_p$ = peak ac output voltage and current (V, A).

**The handout ends here.**

### 4.1 `[added]` Completing the result — maximum efficiency

Not in the handout. This is the standard completion of the step it stops at, for the circuit of its
·PA p8 figure (load $R_L$ directly in the collector, no emitter resistor). Check with the lecturer
before relying on it.

1. With the simplifications, the largest swing is $I_p = I_{CQ}$ and $V_p = V_{CEQ}$:

$$P_{0,\max} = \frac{V_{CEQ}\,I_{CQ}}{2}$$

2. Power drawn from the supply (bias-network current neglected):

$$P_{DC} = V_{CC}\,I_{CQ}$$

3. Q-point in the middle of the load line means $V_{CEQ} = V_{CC}/2$:

$$P_{0,\max} = \frac{V_{CC}\,I_{CQ}}{4}$$

4. Efficiency:

`[eq: class-a-efficiency]`

$$\eta_{\max} = \frac{P_{0,\max}}{P_{DC}} = \frac{V_{CC}I_{CQ}/4}{V_{CC}I_{CQ}} = 25\ \%$$

- $\eta$ = conversion efficiency, ac power to the load ÷ dc power from the supply.
- For the RC-coupled Figure 1 the figure is **lower** than 25 %: the ac load line is steeper than the
  dc one, and power is also lost in $R_C$ and $R_E$.
