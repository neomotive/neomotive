# In-Dash Switch Characterization — GM 15284156

Goal: map every selector position to a measurable electrical signature so the
controller can reliably decode the driver's requested range.

## Setup

- Part: GM **15284156** in-dash transfer case selector
- Measurement method: 2-wire resistance (ohmmeter) across switch pins; no supply applied
- Key result: **range select is a pure resistance ladder between pin 11 (Gray,
  "5 V ref") and pin 12 (Light blue, "signal")**. It is floating — in every
  position pins 11 and 12 read infinite to ground (pin 6), so the ladder is a
  self-contained 2-terminal variable resistor. The divider's other leg must be
  supplied by our module.

## Pinout

| Pin | Wire color | Function (published / circuit) |
|-----|-----------|--------------------------------|
| 2	| White	| 12 V reference / Ignition 3 (Circuit 241)
| 3	| Brown	| Neutral indicator control (Circuit 1560)
| 4	| Purple/white	| LED dimming supply (Circuit 1382) — indicator anode rail
| 5	| Brown/white	| Instrument-panel lamp dimming (Circuit 230) — backlighting
| 6	| Black	| Ground (Circuit 1050)
| 7	| Light green/black	| 2HI indicator control (Circuit 1563)
| 9	| Tan/black	| 4HI indicator control (Circuit 1566)
| 10 | Purple/white	| 4LO indicator control (Circuit 1565)
| 11 | Gray	| 5 V reference (Circuit 596)
| 12 | Light blue	| Switch signal (Circuit 1693)

## Resistance measurement

| PinA | Pin B | Resistance | Switch Pos |
|---|---|---|---|
| 11   | 12    | 1506       | 2H         |
| 11   | 12    | 658        | 4H         |
| 11   | 12    | 2330       | 4L         |
| 11   | 12    | 1015       | N          |
| 11   | 12    | 9050       | intermediate |
| 11   | 6     | infinite   | 2H         |
| 11   | 6     | infinite   | 4H         |
| 11   | 6     | infinite   | 4L         |
| 11   | 6     | infinite   | N          |
| 12   | 6     | infinite   | 2H         |
| 12   | 6     | infinite   | 4H         |
| 12   | 6     | infinite   | 4L         |
| 12   | 6     | infinite   | N          |
| 6    | 3     | infinite   | 2H         |
| 6    | 3     | infinite   | 4H         |
| 6    | 3     | infinite   | 4L         |
| 6    | 3     | infinite   | N          |
| 6    | 7     | infinite   | 2H         |
| 6    | 7     | infinite   | 4H         |
| 6    | 7     | infinite   | 4L         |
| 6    | 7     | infinite   | N          |
| 6    | 9     | infinite   | 2H         |
| 6    | 9     | infinite   | 4H         |
| 6    | 9     | infinite   | 4L         |
| 6    | 9     | infinite   | N          |
| 6    | 10    | infinite   | 2H         |
| 6    | 10    | infinite   | 4H         |
| 6    | 10    | infinite   | 4L         |
| 6    | 10    | infinite   | N          |
| 10   | 9     | 990        | 2H         |
| 10   | 9     | 990        | 4H         |
| 10   | 9     | 990        | 4L         |
| 10   | 9     | 990        | N          |
| 3    | 9     | infinite   | 2H         |
| 3    | 9     | infinite   | 4H         |
| 3    | 9     | infinite   | 4L         |
| 3    | 9     | infinite   | N          |
| 7    | 9     | 990        | 2H         |
| 7    | 9     | 990        | 4H         |
| 7    | 9     | 990        | 4L         |
| 7    | 9     | 990        | N          |
| 3    | 10    | infinite   | 2H         |
| 3    | 10    | infinite   | 4H         |
| 3    | 10    | infinite   | 4L         |
| 3    | 10    | infinite   | N          |
| 7    | 10    | 990        | 2H         |
| 7    | 10    | 990        | 4H         |
| 7    | 10    | 990        | 4L         |
| 7    | 10    | 990        | N          |
| 9    | 10    | 990        | 2H         |
| 9    | 10    | 990        | 4H         |
| 9    | 10    | 990        | 4L         |
| 9    | 10    | 990        | N          |



## Position → signature table

Range is encoded as resistance on pins **11 ↔ 12** (ladder). Derived voltage
assumes the OEM-faithful divider below. All four detents are separated by
~0.3 V — very comfortable for a 12-bit ADC.

| Position | R (11↔12) | Derived V at ADC* | Notes |
|----------|-----------|-------------------|-------|
| 4HI            | 658 Ω  | 3.02 V | lowest valid R |
| Neutral        | 1015 Ω | 2.48 V | |
| 2HI            | 1506 Ω | 2.00 V | |
| 4LO            | 2330 Ω | 1.50 V | highest valid R |
| intermediate   | 9050 Ω | 0.50 V | between detents while rotating — **transitional, do not act** |
| open / harness fault | ∞ | 0.00 V | pin 12 pulled to GND |
| short to ref   | 0 Ω    | 5.00 V | fault |

\* Divider: **5 V reference on pin 11 → switch → pin 12 → 1.0 kΩ (1%) pull-down
to GND, ADC reads pin 12.** Mirrors the OEM topology (pin 11 fed, pin 12 sensed).
On the Nano the ADC reference is Vcc (5 V) = the same rail feeding pin 11, so the
reading is ratiometric and immune to rail drift, and the full 0–5 V range is used
with no divider. Trim thresholds on the bench and check across temperature.

### Decode windows (controller lookup)

Midpoints between adjacent readings, with the fault bands at the rails:

| ADC voltage | Decoded |
|-------------|---------|
| < 0.25 V      | OPEN / fault |
| 0.25 – 1.00 V | INTERMEDIATE (hold — do not commit a shift) |
| 1.00 – 1.75 V | 4LO |
| 1.75 – 2.24 V | 2HI |
| 2.24 – 2.75 V | Neutral |
| 2.75 – 4.01 V | 4HI |
| > 4.01 V      | SHORT / fault |

Decode rule for the state machine: require the reading to sit in one valid
detent window for a debounce period (e.g. 100–200 ms) before treating it as a
new request; INTERMEDIATE/OPEN/SHORT never trigger a shift.

## Indicator / backlight lines

These are driven **by the module**, not sensed — they are position-independent
(the ~990 Ω readings were identical in all four switch positions).

### Illumination Topology & Bench Verification (Confirmed)

- **Indicator Supply (Anode Rail — Pin 4):**
  - **Pin 4 (Purple/white, Circuit 1382 "LED Dimming Supply")** is the positive supply
    rail for the range indicator LEDs. In the factory GM vehicle harness, this is fed
    with battery voltage (B+ / ~12–14 V, or PWM-dimmed B+) by the Body Control Module (BCM).
  - **Pin 2 (White, Circuit 241 "Ignition 3 Voltage")** is an ignition run reference,
    *not* the indicator LED supply rail.
- **Indicator Control (Cathode Sinking — Pins 3, 7, 9, 10):**
  - The indicator LEDs are wired **common-anode** to Pin 4 with internal ballast resistors
    (~470–500 Ω per branch, which accounts for the ~990 Ω measured mutually between Pins 7, 9, and 10).
  - The controller illuminates an indicator by **pulling the control pin to Ground (low-side sink)**.
    - Pin 7 (Light green/black): 2HI indicator
    - Pin 9 (Tan/black): 4HI indicator
    - Pin 10 (Purple/white): 4LO indicator
    - Pin 3 (Brown): Neutral indicator
- **Bench-Confirmed Operation:**
  - Connect **Pin 6 (Black)** to **Ground**.
  - Supply **Pin 4 (Purple/white)** with **+12 V / Battery Voltage**.
  - Pulling **Pin 7 direct to Ground** successfully illuminates the **2HI indicator**.
  - Direct grounding of control pins is safe because each branch has internal current-limiting resistance inside the switch assembly.
  - Sinking can be driven cleanly by a low-side driver like a ULN2003A Darlington array or N-channel MOSFETs.
- **Night Backlighting (Legend Illumination — Pin 5):**
  - **Pin 5 (Brown/white, Circuit 230 "Instrument Panel Lamps Dimming")** powers the
    switch label/legend backlighting for night visibility and returns directly through
    **Pin 6 (Ground)**.

## Open questions

- Confirm detent resistances are stable across temperature (quick cold/hot check).
- Decide whether the replacement module honors the IP dimming inputs (pins 4/5) or ties Pin 4 to switched +12 V.
