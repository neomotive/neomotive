# Schematic — NP263HD TCCM Controller

MCU: **Arduino Nano (ATmega328, 5 V)**. Automotive input (reverse-polarity +
load-dump protected), single 5 V rail, raw protected 12 V switched to the motor
through the relay H-bridge. All analog inputs are ratiometric to 5 V.

Reference designators are used in the BOM at the end. **(provisional)** blocks
depend on the pending indicator diode-test / optional current sense.

Nets: `+12V` (raw), `VBAT` (protected 12 V bus), `+5V`, `AGND` (analog/logic
ground), `PGND` (motor/power ground). AGND and PGND meet at **one** star point at
the regulator ground.

## Schematic Diagram

- **Vector Graphic:** [schematic.svg](schematic.svg)
- **Printable Document:** [schematic.pdf](schematic.pdf)
- **High-Resolution Preview:** [schematic.png](schematic.png)

[![NP263HD TCCM Electrical Schematic](schematic.svg)](schematic.svg)

---

## 1. Power input + protection + 5 V supply

```
 +12V (IGN/BATT)
   │        External inline fuse ~5 A (at harness)
   ▼
 [FB1]  ferrite bead (EMI)
   │
   ├───────────────► Q1  P-FET reverse-polarity "ideal diode"
   │                 Q1: SOURCE=+12V side, DRAIN=VBAT
   │                 R1 100k  gate→source   (turn-off / bleed)
   │                 D1  15 V zener gate↔source  (gate clamp)
   ▼
 VBAT  (protected 12 V bus)
   │
   ├── TVS1  SMCJ26A (uni, ~24 V standoff) ──► PGND     load-dump clamp
   ├── C1 100 µF / 50 V electrolytic ──► PGND            bulk
   ├── C2 100 nF ──► PGND                                hf bypass
   │
   ├────────────────────────────► to relay NO contacts (motor +12)
   │
   ▼
 LM2596 buck module  (user board)
   IN:  [FB2] + C3 10 µF                 OUT: [FB3] + C4 100 µF + C5 100 nF
   │
   ▼
 +5V rail
   └── C_bulk 100 µF near relay coils (coil-switching reservoir)
```

Notes:
- **TVS1 standoff must sit above the charging rail (~14.4 V) and any expected
  jump-start.** SMCJ26A (24 V standoff, ~42 V clamp) is a starting point; raise
  the standoff if 24 V jump-start tolerance is required, or rely on a central
  load-dump suppressor if the vehicle has one.
- Q1 P-FET: Vds ≥ 40 V, Rds(on) low, Id ≥ 5 A (carries motor + logic). D1 protects
  the gate from the clamped load-dump voltage.

## 2. MCU (Arduino Nano)

```
 +5V ──┬── Nano "5V" pin
       ├── C6 10 µF  ──► AGND      bulk near board
       └── C7 100 nF ──► AGND      decoupling

 AREF ── C8 100 nF ──► AGND        (default AVcc reference; do NOT drive AREF)
 RESET ── R2 10k → +5V ; C9 100 nF → AGND   (Nano has these; add if bare '328)
```

Using the **default AVcc (= 5 V) ADC reference** keeps all readings ratiometric.

## 3. Switch front-end → A0

```
 +5V ───────────────────────────► SW pin 11 (Gray, 5 V ref)

 SW pin 12 (Lt-blue) ── N_SW ──[R4 1k]── A0
         N_SW:  R3 1k ──► AGND          divider bottom leg (also sets open = 0 V)
         A0:    C10 100 nF ──► AGND     anti-alias / S&H (fc ≈ 1.6 kHz)
                D2 BAT54S  (A0↔+5V, A0↔AGND)   harness clamp
```

Divider: 5 V → ladder → N_SW → R3(1k) → AGND. R4+C10 filter + clamp protect A0
against harness shorts (short-to-12 V → ~6 mA into D2, within limits).

## 4. Encoder front-end → A1

```
 +5V ──[R5 100Ω]──► Green/A (encoder 5 V ref)   ; C11 100 nF (A↔C at connector)
 Orange/C ──────────► AGND  (sensor ground)

 Yellow/B ── N_ENC ──[R7 1k]── A1
        N_ENC:  R6 100k ──► AGND     weak pull-down = open-circuit detect
        A1:     C12 100 nF ──► AGND  filter / S&H
                D3 BAT54S  clamp (A1↔+5V, A1↔AGND)
```

Encoder is a self-contained pot — read B directly, no divider. R6 (100 k) only
biases a broken/open signal toward the fault band; its ~1 % load on the ~1 k pot
is negligible.

## 5. Neutral-safety input (GS3000) → D2

```
 +5V ──[R8 2.2k]── N_NS ──(GS3000 relay contact)── AGND   (closed in P/N)
        N_NS ──[R9 1k]── Nano D2
        N_NS:  C13 100 nF ──► AGND     debounce/filter
        D2 pin: D4 BAT54S clamp
```

R8 provides ~2.3 mA **wetting current** through the relay contact (OEM practice).
Active-low: grounded = park/neutral. Firmware debounces.

## 6. Motor driver — 2-relay H-bridge + motor suppression

```
 Nano D3 ──► module IN1   (active-low, opto)
 Nano D4 ──► module IN2
 Module VCC=+5V, JD-VCC=+5V (jumper on), GND=AGND
 (module has opto input Rs + coil flyback diodes on-board)

 Relay 1:  COM → Motor "Red/D"   NO → VBAT   NC → PGND
 Relay 2:  COM → Motor "Black/E" NO → VBAT   NC → PGND
   idle = both relays off → both motor leads to PGND = dynamic brake

 Motor EMI / contact protection (at motor terminals):
   C14 100 nF film/X7R   across Red↔Black
   C15, C16 100 nF each  Red→case, Black→case   (if case ground available)
   TVS2 SMBJ18CA (bidirectional) across Red↔Black   back-EMF clamp
   [FB4],[FB5] ferrite beads on each motor lead
```

The brake-to-ground idle state also dissipates inductive kick when relays open,
so no separate contact snubber is mandatory; C14/TVS2 suppress brush noise and
switching spikes.

## 7. Indicators → D5–D8  **(provisional)**

```
 Nano D5..D8 ──► ULN2003A IN1..IN4   (D5=4LO, D6=N, D7=2HI, D8=4HI)
 ULN2003 OUT1..4 ── low-side ──► indicator lamp ──► (+12 or +5, per diode-test)
 ULN2003 COMx ──► lamp supply (internal flyback for inductive loads)
```

Drive polarity (source vs. low-side sink), lamp supply, and current are fixed by
the pending diode-test on switch pins 3/7/9/10. ULN2003 shown as a low-side sink
placeholder (500 mA/ch, built-in clamp).

## 8. Motor current sense → A2  **(provisional, optional)**

```
 Hall sensor (ACS712-05B / ACS723) in series in the VBAT→relay-NO motor feed
 VIOUT ──[R10 1k]── A2 ; C17 100 nF ──► AGND
```

Hall sensor preferred over a shunt (the relay bridge reverses the current path).
Backs up the timeout-based stall detection.

## 9. Grounding / layout

- **Star ground:** PGND (relay NC commons, motor return, C14/TVS2, C1) returns to
  the regulator ground star point separately from AGND (MCU, sensor grounds,
  clamps, filters). Join only at that one point.
- Keep encoder/switch sensor grounds on AGND; route Orange/C back to AGND, not PGND.
- Keep motor leads and relay traces away from the analog front-ends.

## BOM

| Ref | Value / Part | Notes |
|-----|--------------|-------|
| U1 | Arduino Nano (ATmega328) | 5 V MCU |
| U2 | LM2596 buck module | user board; + external filtering |
| U3 | 2-relay module | active-low, opto, SPDT ≥ ~5 A contacts |
| U4 | ULN2003A | indicator low-side driver **(provisional)** |
| U5 | ACS712-05B / ACS723 | current sense **(provisional)** |
| Q1 | P-FET, Vds≥40 V, Id≥5 A | reverse-polarity ideal-diode |
| D1 | 15 V zener | Q1 gate clamp |
| TVS1 | SMCJ26A (uni) | 12 V bus load-dump clamp |
| TVS2 | SMBJ18CA (bidir) | motor back-EMF clamp |
| D2–D4 | BAT54S (dual Schottky) | ADC/GPIO harness clamps |
| FB1–FB5 | ferrite beads | input, reg in/out, motor leads |
| C1 | 100 µF / 50 V | VBAT bulk |
| C3 | 10 µF | reg input |
| C4 | 100 µF | reg output bulk |
| C6 | 10 µF | MCU bulk |
| C_bulk | 100 µF | near relay coils |
| C2,C5,C7,C8,C10,C11,C12,C13,C17 | 100 nF | bypass / filter |
| C14,C15,C16 | 100 nF film/X7R | motor EMI |
| R1 | 100k | Q1 gate bleed |
| R2 | 10k | reset pull-up (bare '328) |
| R3 | 1k 1% | switch divider pull-down |
| R4,R7,R9,R10 | 1k | analog/GPIO series protection |
| R5 | 100Ω | encoder ref series |
| R6 | 100k | encoder open-detect pull-down |
| R8 | 2.2k | neutral-safety wetting pull-up |

External: inline fuse (~5 A) at the harness.
