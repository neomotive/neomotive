# NP263HD Transfer Case Controller

## GM 15284156 Switch Characterization

**Bench notes · Preliminary · 25 October 2026**

## 1. Objective and scope

Characterize the passive electrical behavior of a GM 15284156
transfer-case selector switch for a planned standalone SMFlow controller
replacing the factory Transfer Case Control Module (TCCM). All recorded
measurements were made with the switch unpowered and disconnected.

## 2. Switch identification and observed mechanics

-   **Part marking observed:** GM / ACDelco 15284156.
-   **Connector:** User reports a 12-pin connector.
-   **Selector positions:** 2HI (2H), 4HI (4H), 4LO (4L), and Neutral
    (N).
-   **Detents:** 2HI, 4HI and 4LO have detents; Neutral is momentary.
-   Moving between positions produces a repeatable intermediate reading
    of approximately **9.05 kΩ between pins 11 and 12**.

## 3. Selector request circuit: pins 11--12

Measured resistance between pin 11 (gray, per the user's wire-color
identification) and pin 12 (light blue, per the user's wire-color
identification):

  Selector state                                   Measured resistance
  --------------------------------------------- ----------------------
  2HI (2H)                                                     1,506 Ω
  4HI (4H)                                                       658 Ω
  4LO (4L)                                                     2,330 Ω
  Neutral (N)                                                  1,015 Ω
  Intermediate while moving between positions     9,050 Ω (repeatable)

**Observation:** Each of the four named positions produced a distinct
resistance. The 9.05 kΩ intermediate value was reported as repeatable
and occurring between all positions. These are measured passive
resistances, not verified factory voltage thresholds or official
specifications.

## 4. Other resistance measurements

All tests below were performed with the switch unpowered. "Open" means
the meter indicated infinite resistance/no measurable DC path. Latest
corrected results take precedence.

  -----------------------------------------------------------------------
  Pin pair                Latest recorded result  Conditions / notes
  ----------------------- ----------------------- -----------------------
  11--6                   Open                    2HI, 4HI, 4LO and N

  12--6                   Open                    2HI, 4HI, 4LO and N

  6--3                    Open                    2HI, 4HI, 4LO and N

  6--7                    Open                    2HI, 4HI, 4LO and N

  6--9                    Open (latest            Position-independent
                          correction)             

  6--10                   Open (latest            Position-independent
                          correction)             

  3--9                    Open                    2HI, 4HI, 4LO and N

  3--10                   Open                    2HI, 4HI, 4LO and N

  7--9                    990 Ω (earlier reading) Reported
                                                  position-independent;
                                                  not reconfirmed after
                                                  corrections

  7--10                   991 Ω                   2HI, 4HI, 4LO and N

  9--10                   990 Ω                   2HI, 4HI, 4LO and N
  -----------------------------------------------------------------------

**Historical correction:** Pin 6--9 and pin 6--10 were initially
reported around 990--991 Ω, but the user later clarified that both are
open. The latest corrected values above take precedence.

## 5. Preliminary interpretation (not yet verified)

-   Pins 11--12 behave like a resistor-coded selector request circuit:
    resistance varies with selector position.
-   Pins 11--6 and 12--6 read open in all four named positions, so no DC
    path to pin 6 was measured under these unpowered test conditions.
-   The approximately 9.05 kΩ intermediate reading should be treated as
    an invalid/transition state during initial controller development,
    not as a fifth shift request.
-   The 7--10 and 9--10 readings near 990 Ω are repeatable and
    position-independent. Their function is not established.
-   Resistance-only measurements do not establish which pin is driven by
    the factory TCCM, the bias/reference voltage, current direction,
    indicator-lamp topology, or the intended interpretation of Neutral.

## 6. Provisional decoder concept

For software prototyping only, the four measured values can be used as
nominal labels. Do **not** use thresholds to control a real transfer
case until the powered circuit and input-bias topology have been
established.

  -----------------------------------------------------------------------
                             Measured code Provisional interpretation
  ---------------------------------------- ------------------------------
                             658 Ω nominal 4HI request candidate

                           1,015 Ω nominal Neutral request candidate;
                                           momentary switch position

                           1,506 Ω nominal 2HI request candidate

                           2,330 Ω nominal 4LO request candidate

                           9,050 Ω nominal Transition/invalid

                     Open circuit or short Fault/invalid
  -----------------------------------------------------------------------

## 7. Safety and next steps

-   Do not apply 5 V or 12 V to pins 11--12 or any other switch
    terminals until the factory circuit topology and pin functions are
    confirmed.
-   Do not connect switch pins directly to MCU GPIOs until electrical
    levels, current paths, and required protection are established.
-   Recheck the 7--9 measurement and repeat the latest 6--9 and 6--10
    tests for a clean, consistent dataset.
-   Identify the motor/encoder connector and obtain the correct
    year/application-specific service wiring diagram before powering the
    actuator.
-   For a standalone controller, implement request decoding separately
    from actual-position feedback; only declare a shift complete after
    verified encoder feedback.
-   Use current-limited bench power and a protected bidirectional motor
    driver for later motor tests; secure the transfer case and keep
    output shafts clear.

## 8. Measurement limitations

This document summarizes user-reported measurements and observed switch
mechanics. Pin functions beyond the identified wire colors and measured
pairwise resistance are hypotheses. The results are not a verified
factory schematic, official GM pinout, or authorization to energize the
switch.
