# NP263HD TCCM (Transfer Case Control Module) Replacement

A replacement Transfer Case Control Module for the **New Process NP263HD**
electric-shift transfer case. It reads the in-dash selector switch, drives the
transfer case shift (encoder) motor to the commanded range, and confirms
position via the motor's encoder feedback.

- **In-dash switch:** GM **15284156** selector
- **Transfer case:** New Process **NP263HD** (electric shift)
- **Neutral safety:** Dakota Digital **GS3000** sending unit — grounds a relay in
  park/neutral; gates the 4LO shift (see Requirements)
- **Dev tool:** [SMFlow](https://github.com/state-machine-flow/SMFlow-Public) —
  node/wire graph compiled ahead-of-time to C++
- **First target:** desktop (`simulator` target) before moving to hardware
- **Hardware target:** **ATmega328 / Arduino Nano** (`atmega328-nano`). Every
  peripheral is 5 V (the 2-relay H-bridge module and the encoder 5 V reference),
  so a native-5 V MCU runs the board on a **single 5 V rail** (plus raw 12 V
  switched to the motor). The 5 V ADC also reads the switch ladder and the
  encoder (max 3.51 V) **directly — no dividers.**

> Related: [`../t-case-switch-converter`](../t-case-switch-converter) converts a
> switch signal for an *existing* OEM controller. This project *replaces* the
> controller entirely and drives the shift motor directly.

## Status

Early bring-up. Order of work:

1. **Characterize the in-dash switch** (GM 15284156) — map each range position
   to its electrical signature. See [`doc/switch-characterization.md`](doc/switch-characterization.md).
2. **Characterize the shift/control motor** — drive direction, current draw,
   encoder output per range. See [`doc/motor-characterization.md`](doc/motor-characterization.md).
3. **Build the controller on the desktop** using the SMFlow `simulator` target,
   validating the shift state machine against simulated switch + motor IO.
4. Port to a hardware target once the logic is proven.

## Requirements

- **R1 — 4LO neutral-safety interlock.** The module must **not** engage 4LO
  unless a park/neutral condition is detected. Park/neutral is reported by a
  Dakota Digital **GS3000** sending unit, which **grounds a relay** in park or
  neutral. The module reads this as a digital input (active-low: grounded =
  park/neutral). If 4LO is requested while the condition is absent, the shift is
  blocked (held pending), not performed; it proceeds once park/neutral is seen.
  Other ranges (2HI, 4HI, N) are unaffected by this interlock.

## Hardware architecture

- **MCU:** Arduino Nano (ATmega328, 5 V). (Uno is the same chip if preferred.)
- **Power:** 12 V in → **LM2596 buck → 5 V**, with input/output ferrite beads and
  a TVS for transient protection, plus reverse-polarity protection. The 5 V rail
  feeds the MCU, the relay module coils/logic, the encoder 5 V reference, and
  indicator logic. Raw 12 V is switched to the motor through the relay **contacts**.
- **Motor driver:** 2-relay module (**active-low, opto-isolated**) wired as an
  H-bridge — two SPDT relays, COM → motor terminal, NO → +12 V, NC → GND.
  Energize one relay per direction; both de-energized ties both motor leads to
  GND (brake/off). **Relays can't PWM**, so the motor runs full 12 V — fine,
  shifts are brief and the gear train self-holds. Stall protection is by
  **timeout** (plus optional current sense), not current limiting.
- Pin map, relay truth table, power, and protection detail:
  [`doc/controller-circuit.md`](doc/controller-circuit.md).
- Full schematic (subsystem diagrams + BOM):
  [`doc/schematic.md`](doc/schematic.md).
- **Analog in (0–5 V, ratiometric to the 5 V rail, no dividers):** switch ladder,
  encoder signal. Optional: motor current sense.
- **Digital in:** GS3000 neutral-safety (active-low).
- **Digital out:** 2 relay drives + 4 range-indicator lamps.

## Layout

| Path | Contents |
|------|----------|
| `doc/`    | Characterization notes and reference material |
| `smflow/` | SMFlow project / graph |
| `src/`    | Generated C++ and any hand-written support code |

## Ranges

The NP263HD provides the standard range positions; exact set to be confirmed
during switch characterization:

- 2HI (2WD high)
- 4HI (4WD high)
- 4LO (4WD low)
- Neutral

Shift sequencing (e.g. speed/neutral interlocks for the 2-4 and hi-lo shifts)
is captured during motor characterization and encoded in the state machine.
