# Shift Motor Characterization — NP263HD

The NP263HD "encoder motor" is two devices in one housing:

1. A **permanent-magnet DC gearmotor** that rotates the shift cam (drive pins D/E).
2. A **position encoder** that reports cam position as a signal voltage (pins A/B/C).

Characterization = learn how to *drive* it (half 1) and how to *read where it is*
(half 2), then the timing/interlocks that tie a shift together (half 3).

## Connector — Encoder Motor (OEM 15326642, 5-Way GT 280)

| Pin | GM Wire | Circuit | Function | **This motor's wire** | Role in our design |
|-----|---------|---------|----------|----------------------|--------------------|
| A | L-GN/BK | 431  | 5-Volt Reference | **Green**  | we supply encoder ref |
| B | BN/WH  | 1555 | Encoder Signal   | **Yellow** | ADC input (position) |
| C | BK/WH  | 1554 | Low Reference    | **Orange** | encoder ground |
| D | BK     | 1552 | Motor Control A  | **Red**    | H-bridge output A |
| E | RD     | 1553 | Motor Control B  | **Black**  | H-bridge output B |

> The physical motor on hand uses different wire colors than the GM service
> manual (above). The "This motor's wire" column is authoritative for this unit.
> The A–E ↔ colour assignment is inferred from the resistance split (D/E = motor,
> A/B/C = encoder); which polarity drives which direction is still TBD.

## Bench setup

- **Current-limited bench PSU** (12 V). Set the limit LOW to start (~2 A) and
  raise deliberately — stall current can be well into the tens of amps.
- DMM for winding resistance and encoder voltages.
- Ideally a **scope + current shunt** (e.g. 0.05 Ω) or clamp probe on the motor
  lead to capture the shift current profile and shift duration.
- The unit is **gear-reduced and cannot be back-driven by hand** — the cam is
  moved only by powering D/E. Jog it in short pulses and watch V(B) step.
- Safety: the motor moves real mechanism against spring/detent load. Never hold
  it in stall; pulse stall tests briefly. Keep fingers clear of the shift lever.

> **Self-holding:** because the gear train can't be back-driven, the selected
> range holds with the motor **unpowered**. The controller energizes the motor
> only *during* a shift — no holding current — and a power loss or fault leaves
> the case in its last range.

---

## Half 1 — Motor drive (pins D / E)

Drive D/E with a current-limited supply. Reversing polarity reverses rotation.

Measured on a **new motor, factory-shipped position**:

| Parameter | Value | Notes |
|-----------|-------|-------|
| Winding resistance D–E (cold) | 24 Ω (suspect) | inconsistent with measured current — see note below |
| Polarity → direction: D(+) E(−) |  | which range it moves **toward** (TBD) |
| Polarity → direction: E(+) D(−) |  | opposite direction (TBD) |
| Inrush / peak @ ~12 V | **~1.8 A** | very brief, hard to read (constantly changing) — treat as the startup/stall peak |
| Running current during a shift @ ~12 V | **~750 mA** | steady once moving |
| Min voltage that still completes a shift |  | low-battery margin (try ~9 V) — TBD |
| Time: adjacent shift (e.g. N→2HI) | **~1 s** | → state-machine per-step timeout |
| Time: full travel (4LO→4HI) | **~3–4 s** | → longest expected shift / overall timeout |

> **Winding vs. current:** 24 Ω would cap current at ~0.5 A @ 12 V, yet the
> motor pulls ~1.8 A peak / ~750 mA running — so the real winding is ~6–7 Ω and
> the 24 Ω ohm reading is unreliable (brush position / meter range). **Size the
> driver from the current numbers, not the resistance.** Peak is ~1.8 A, but a
> true locked-rotor stall (driving into an end-stop) may exceed that — allow
> margin. An H-bridge rated ~3–4 A continuous (e.g. DRV8871-class) with a current
> limit / stall trip is comfortable.

Stop condition: does it drive to a hard mechanical stop, or must the controller
stop it when the encoder reaches the target? (Expected: encoder-closed-loop —
drive until target code, then brake/coast.)

## Half 2 — Position encoder (pins A / B / C)

Two passes:

**Pass A — ohm it out (motor unpowered, no 5 V applied).** Understand the
internal network: is B a wiper of a resistive element between A and C (pot-like),
or switched contacts? Record at each detent:

| Position | R(B–C) y–o | R(B–A) y–g | R(A–C) g–o | Notes |
|----------|------------|------------|------------|-------|
| factory-shipped | 1.46 k | 1.35 k | 1.39 k | all three ~equal → resistive network, near-symmetric here |
| 2HI      |        |        |        |       |
| 4HI      |        |        |        |       |
| Neutral  |        |        |        |       |
| 4LO      |        |        |        |       |

Finding so far: it is a **resistive network, not switched contacts**, and
R(B–A) ≈ R(B–C) at the shipped position, so with 5 V across A→C the wiper B
should read ≈ **2.5 V** (mid-scale) there. One static reading can't map position
— the per-detent rows and the Pass B sweep are what build the lookup.

**Pass B — energized voltage.** Apply **5 V across A (+) → C (−)** (current
limited) and read **V(B) relative to C** at each detent. This is exactly how the
controller will read it (ADC on B). Rotate slowly through the whole range and
also note the between-detent behavior.

Measured with the motor **installed in the transfer case**, 5 V reference.
Listed in cam-rotation order (voltage is monotonic with position):

| Position | V(B) @ 5 V ref | ADC count (10-bit @5 V)† | Notes |
|----------|----------------|--------------------------|-------|
| 4LO      | 1.034 V | 212 | low end of travel |
| Neutral  | 1.846 V | 378 | between 4LO and 2HI |
| 2HI      | 2.660 V | 545 | |
| 4HI      | 3.510 V | 719 | high end — within the 5 V ADC |

Repeatability returning to a position: **~0.10 V** (at 5 V ref, ≈ 20 counts) —
far smaller than the ~0.81 V spacing between positions, so margin is large.

\* Encoder ref (Green/A) is powered from the **5 V rail** and B is read on the
0–5 V ADC — the 5 V-ref values above are used **directly, no divider** (4HI
3.51 V is within 5 V). The encoder is a resistive divider, so it's ratiometric:
with the ADC reference = Vcc (5 V) = the same rail feeding the encoder, the
reading is immune to rail drift.
† Count = 1024 × V(B) ÷ 5 V (ATmega328 is 10-bit).

### Decode windows (controller lookup)

Borders are midpoints between adjacent positions. "Arrived" = reading within
**±0.20 V (at 5 V ref)** of a nominal for the settle time — 2× the observed
repeatability.

| V(B) @ 5 V ref | Decoded |
|----------------|---------|
| < 0.6 V        | below travel / fault |
| 0.6 – 1.44 V   | 4LO |
| 1.44 – 2.25 V  | Neutral |
| 2.25 – 3.09 V  | 2HI |
| 3.09 – 4.2 V   | 4HI |
| > 4.2 V        | above travel / fault |

Unlike the in-dash switch, intermediate voltages here are **legitimate during a
shift** — the servo drives *through* them toward the target window. Only treat a
reading as a settled position after it holds inside a window for the settle time.

Key questions this answers:
- Is each range a **distinct, well-separated** voltage (like the switch)? →
  simple lookup + windows.
- Does the voltage move **monotonically** with cam rotation? → gives both
  position *and* direction of travel from one signal (know if we're approaching
  or overshooting the target).

## Half 3 — Shift sequencing & interlocks

| Item | Finding | Notes |
|------|---------|-------|
| Hi↔Lo passes through Neutral? | **Yes, inherently** | cam order is 4LO–N–2HI–4HI, so any shift to/from 4LO sweeps the encoder through N's voltage |
| **4LO neutral-safety interlock** | **Required (R1)** | block 4LO unless GS3000 reports park/neutral (grounded input, active-low). See README R1 |
| Direction decision | **sign of (target V − current V)** | monotonic encoder → simple 1-D servo |
| Per-step timeout | ~1 s nominal → set ~2 s | adjacent shift measured ~1 s |
| Full-travel timeout | ~3–4 s nominal → set ~6 s | 4LO→4HI measured ~3–4 s |
| Settle/dwell after reaching target |  | hold in window before declaring "in gear" — TBD |
| Stall → retry behavior |  | detect = current high + encoder not moving; retries then fault — TBD |

## Controller (ATmega328 / Nano) implications — running tally

- Motor driver: **2-relay H-bridge module (5 V coils)**. Contacts carry ~1.8 A
  peak / ~0.75 A run — trivial for any relay module. **No PWM** (relays), so no
  soft-start and stall protection is by **timeout**, optionally backed by a
  current-sense ADC.
- Encoder: 1 ADC pin on B, read directly (no divider); module supplies 5 V ref
  on A and ground on C.
- So far: 1 ADC switch + 1 ADC encoder + optional 1 ADC current sense + 2 GPIO
  relay drives + 4 indicator drives + **1 digital input for the GS3000
  neutral-safety** (pull-up, active-low). Comfortable on the Nano (6 analog,
  ~12 usable digital).
- **No holding current** — gear train is self-locking, so the relays are idle
  except during a shift, and loss of power leaves the case in its last range.

## Open questions

- ~~Resistive pot vs. switched-contact encoder~~ → **resolved: resistive,
  continuous, monotonic analog signal.**
- ~~Does the encoder need exactly 5 V ref?~~ → **plan to run it at 3.3 V
  (ratiometric) to keep 4HI under the ADC ceiling; confirm V(B) tracks at 3.3 V.**
- ~~Winding current~~ → **resolved: ~1.8 A peak, ~750 mA running** (24 Ω reading
  disregarded). Still nice-to-have: true locked-rotor stall via an end-stop.
- ~~Shift timing~~ → **resolved: ~1 s adjacent, ~3–4 s full travel.**
- Still open: **min operating voltage** (low-battery margin).
- Still open: **settle time** after reaching target, and **stall-retry** count
  before faulting (needs a stall test).
- Still open: any **standstill/speed** interlock for the 2↔4 shift (4LO is
  covered by the GS3000 neutral-safety interlock, R1).
