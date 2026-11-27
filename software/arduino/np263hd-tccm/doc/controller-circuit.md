# Controller Circuit — NP263HD TCCM

Target MCU: **Arduino Nano (ATmega328, 5 V)**. Single 5 V logic/sensor rail;
raw 12 V switched to the motor through relay contacts. All analog inputs read
0–5 V ratiometric to the 5 V rail — no dividers on the encoder.

Items marked **(provisional)** depend on measurements still open (indicator
drive polarity/current, optional current sense).

## Power

```
12V ──[ferrite]──[reverse-polarity protect]──┬── TVS ──┬── LM2596 IN ── 5V OUT ──[ferrite]── 5V rail
                                              │         │
                                             GND       GND
```

- **5 V supply:** LM2596-based buck board, with **input + output ferrite beads**
  and a **TVS** across the 12 V input (added by user).
- **TVS selection:** pick for automotive — standoff voltage above the 14.4 V
  charging rail (≈24 V class), so it rides normal voltage and only clamps
  transients/load-dump. A 16 V part would clamp during normal charging.
- **Reverse-polarity protection:** series Schottky or P-FET on the 12 V input
  (as on `../t-case-switch-converter`).
- The 5 V rail feeds: Nano, relay module (opto + coils), encoder 5 V reference,
  indicator logic. Add bulk capacitance near the relay coils; star-ground the
  motor-current return separately from logic ground.

## Pin map (Arduino Nano)

| Nano pin | Net | Direction | Notes |
|----------|-----|-----------|-------|
| A0  | Switch signal (sw pin 12) | analog in | 1 kΩ pull-down to GND; 5 V → sw pin 11 |
| A1  | Encoder signal (Yellow/B) | analog in | 5 V → Green/A, GND → Orange/C; **direct, no divider** |
| A2  | Motor current sense | analog in | **(provisional)** low-side shunt + filter |
| D2  | GS3000 neutral-safety | digital in | `INPUT_PULLUP`, **active-low** (grounded = P/N); see wetting-current note |
| D3  | Relay IN1 (direction A) | digital out | relay module **active-low** |
| D4  | Relay IN2 (direction B) | digital out | relay module **active-low** |
| D5  | 4LO indicator | digital out | **(provisional)** via driver — see Indicators |
| D6  | Neutral indicator | digital out | **(provisional)** |
| D7  | 2HI indicator | digital out | **(provisional)** |
| D8  | 4HI indicator | digital out | **(provisional)** |
| D13 | Status LED | digital out | onboard LED |

Analog pins A0–A2 used; A3–A5 spare. Digital D2–D8, D13 used; D9–D12 + D0/D1
(serial) spare.

## Motor driver — 2-relay H-bridge

Relay module is **active-low, opto-isolated** (confirmed). Two SPDT relays:

- Relay 1: COM → motor terminal 1 (Red/D), NO → +12 V, NC → GND
- Relay 2: COM → motor terminal 2 (Black/E), NO → +12 V, NC → GND

Truth table (D3/D4 drive IN1/IN2; LOW = relay energized):

| D3 | D4 | Relay 1 | Relay 2 | Motor terminals | Result |
|----|----|---------|---------|-----------------|--------|
| H  | H  | off | off | both → GND  | **brake / idle** (no coil current) |
| L  | H  | on  | off | T1=+12, T2=GND | drive direction A |
| H  | L  | off | on  | T1=GND, T2=+12 | drive direction B |
| L  | L  | on  | on  | both → +12  | brake |

- Idle state = **both HIGH** (relays de-energized, motor braked to GND, no coil
  current). Firmware must default outputs HIGH at boot before init.
- Which direction (A/B) raises encoder V(B) is **TBD on the bench** (polarity →
  direction, see motor doc). Firmware keeps a logical FWD/REV and maps it once
  known.
- No PWM (relays) → no soft-start; stall protection is by **timeout**.

### Opto-isolation note

Isolation is only real if the relay **coil** supply (JD-VCC) is separate from the
opto/logic supply (VCC) — i.e. remove the on-board VCC–JD-VCC jumper and feed
JD-VCC from its own source. On a single 5 V rail the jumper stays on and the
isolation is nominal; that's acceptable here, but keep coil switching noise off
the MCU with local bulk caps + the LM2596 output ferrite.

## Analog front-ends

- **Switch (A0):** OEM-faithful divider — 5 V → sw pin 11 → ladder → sw pin 12 →
  **1 kΩ (1%) pull-down → GND**, ADC on pin 12. Decode windows in
  `switch-characterization.md`.
- **Encoder (A1):** 5 V → Green/A, GND → Orange/C, ADC reads Yellow/B directly.
  Windows in `motor-characterization.md`.
- Both are ratiometric to the 5 V rail (ADC ref = Vcc), so rail drift cancels.

### Why dividers, not a constant-current source

A constant-current source is for measuring *absolute resistance linearly* (RTDs,
strain gauges). We only need to tell apart a few widely-spaced discrete states
(≈0.5 V between switch positions, ≈0.8 V between encoder positions, vs ~0.1 V
repeatability), via a lookup table — so absolute accuracy/linearity don't matter.
Dividers are also **ratiometric** (sensor ref and ADC ref share the 5 V rail, so
drift cancels); a current source would inject its own drift and break that. And a
divider gives clean fault detection (open → 0 V, short → 5 V, both outside every
window), where a current source just rails at its compliance limit.

The encoder needs **no added divider** — it is already a 3-terminal pot (5 V on A,
GND on C, wiper on B); we read B directly.

**Only real constraint = ADC source impedance** (ATmega wants ≤ ~10 kΩ). Worst
cases: switch node Rsw∥1 kΩ ≈ 700 Ω; encoder at B ≈ 1 kΩ (Thévenin). Adding the
1 kΩ series protection keeps both ≈ 2 kΩ — well within spec, so **no buffer
op-amp needed**. If series R is added, allow a short ADC settle (small pin cap or
discard a sample or two).

## Input protection (harness-facing lines)

Switch signal, encoder signal, and neutral-safety enter from the vehicle harness
— protect each ADC/GPIO pin:

- Series resistor (~1 kΩ) into the pin.
- Clamp to rails (Schottky to 5 V and GND, or a low-clamp TVS/zener).
- Small RC low-pass (series R + ~10–100 nF to GND) to filter switching noise;
  keep the corner fast enough not to blur the ~1 s shift (a few ms is plenty).

### Neutral-safety input — wetting current

Automotive discrete switch inputs supply a few mA of **wetting current** to keep
mechanical contacts clean (break through oxidation). The ATmega `INPUT_PULLUP`
(~20–50 kΩ, ~0.1–0.25 mA) works but is weak for a relay contact. For OEM-grade
reliability add an external pull-up to 5 V sized for **~1–5 mA** through the
closed relay (e.g. 1–2.2 kΩ), plus the standard series R + clamp + RC filter.
Debounce in firmware.

## Automotive-practice note

This front-end mirrors standard OEM practice: resistance-ladder switches and
potentiometric position sensors (TPS/APP-class, which the encoder is) are read as
**ratiometric 5 V-referenced dividers with a lookup table**, with open/short
pushed outside the valid window as fault bands. Constant-current sources are
reserved in automotive for precision/2-wire temperature and VR sensing — not for
ladder switches or position pots.

## Indicators (provisional)

The in-dash switch carries range-indicator lamps on its pins 3/7/9/10. Drive
scheme (source vs. low-side sink) and current are **pending the diode-test** in
`switch-characterization.md`. Plan for a **low-side driver** (ULN2003 or
logic-level MOSFETs) sized to the measured lamp current, with D5–D8 driving it.

## BOM (first pass)

| Qty | Item | Notes |
|-----|------|-------|
| 1 | Arduino Nano (ATmega328) | 5 V MCU |
| 1 | LM2596 buck board | + input/output ferrites, TVS (user-added) |
| 1 | 2-relay module | active-low, opto-isolated, SPDT contacts ≥ ~3 A |
| 1 | Reverse-polarity device | series Schottky or P-FET |
| 1 | 1 kΩ 1% | switch sense pull-down |
| — | Protection R/C + clamps | per harness line (×3) |
| 1 | Low-side driver (ULN2003 / MOSFETs) | indicators (provisional) |
| — | Shunt + filter | current sense (provisional) |
