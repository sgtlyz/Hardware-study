# Two boards, one speed claim

Keep the first rig intact. A second board can return a smoother speed trace simply because its encoder cable changed. Before the swap, agree on one result that would make you put V1 back on the bench.

| Rig | What stays on the bench | What changes |
|---|---|---|
| V1 | USB-powered ESP32 Feather V2, Pololu 5113 and 4762 cable, external current-limited supply, master disconnect, two-pole HOLD, START and guard | Keep the Adafruit 3297 breakout and its original wiring as the reference. |
| V2 | Reuse the same controller, motor, controls and test equipment, one rig at a time. | A removable harness links the Feather to the custom driver PCB. The board carries a DRV8833PWR, local capacitors, pull resistors and a 0.20 Ω A-channel shunt with test points. |

The SO-101 keeps its own bus and power supply. Leave the arm, tilt sensor and batteries disconnected. The four-wire service board on [guide page 6](../Workshop/Guide.pdf#page=6) carries encoder signals only. Never run motor power through it.

## Start a record before the swap

Use [one record per revision](../Workshop/Record.md). Keep the complete V1 [Review 4](../Workshop/Reviews.md#review-4) series, including the failed starts, scope captures and original shaft film. Save a wiring photograph that someone else can use to reconstruct V1. Retain the [disabled firmware](../Workshop/Drive/Drive.ino) and the exact settings used in each supervised run.

**V2 starts on HOLD.** [Guide pages 3–5](../Workshop/Guide.pdf#page=3) specify the V1 hardware. Carry their isolation, guarding and stop rules forward. A V1 pass cannot authorize power on V2. A qualified bench supervisor must review the actual board, write the V2 test limits and approve each powered stage locally. With missing evidence, record the open item and continue on paper with the example below.

| Record before testing | Entry |
|---|---|
| Board serial, PCB revision, assembled variant, harness revision and photos of both faces | |
| Firmware version, build settings, V1 reference record and proposed single change | |
| Supply and instruments, ground reference, measurement uncertainty and stop limits | |
| Operator, supervisor, person who isolates power and person who can authorize a new attempt | |
| Private prediction, observation that would disprove it and simpler fallback | |

## Inspect the unpowered assembly

Disconnect USB, motor supply and motor. Verify discharge before handling. Keep the Feather unplugged while tracing the harness. Mark each item **verified**, **mismatch** or **unknown** and attach the measurement or marked photograph. A mismatch or unknown blocks the next stage.

- [ ] Match the board to the actual fabrication files, assembled part list and [placement review](Release/README.md). Check pin one under magnification. [DRV8833PWR](https://www.ti.com/product/DRV8833/part-details/DRV8833PWR) uses the 16-pin PW TSSOP without an exposed thermal pad. The similarly named PWPR requires a different review.
- [ ] Inspect solder bridges, opens, shunt marking and polarity. Trace VM bypass to ground, VCP capacitor to VM and VINT bypass to ground against [TI sections 5 and 10](https://www.ti.com/lit/ds/symlink/drv8833.pdf). Verify local return paths and the unused bridge connections. A continuity beep cannot establish 0.20 Ω. Record the fitted resistor tolerance and how its value was established.
- [ ] Check for unintended connections between VM, USB, 3V3 and ground. Trace the intended common reference and the motor return back to the driver supply. Motor current must stay off the Feather, breadboard and USB return. Compare both mating faces and solder sides with the [Feather pinout](https://learn.adafruit.com/adafruit-esp32-feather-v2/pinouts) and the guide's pin ledger.
- [ ] Trace [the motor cable](https://www.pololu.com/product/5113) by pin number. Pins 1–4 are ground, B, A and encoder supply respectively. Encoder outputs pull up to their supply, so verify the 3V3 connection. Pins 5 and 6 are M2 and M1. The black M2 wire is a bridge output.
- [ ] Trace the external DC master in the VM feed. With controls released, both normally open HOLD poles must be open. One interrupts GPIO32 to nSLEEP with a 10 kΩ pull-down at the driver. The second reports HOLD to GPIO19 by switching it to ground. Verify the AIN1 pull-down, grounded AIN2 and open-drain nFAULT pull-up to 3V3. START alone must have no path to enable the bridge.
- [ ] Check the [physical fit](Fit/fit.md), connector retention, cable sweep, accessible disconnect and guard. Confirm that neither the harness nor a probe can touch the shaft.

Use this table to challenge a drawing of [the R0 circuit](Driver/Driver.kicad_sch). Verify connector numbering from the actual mating faces before relying on it. Record the measured endpoints in the last column.

| R0 witness | Prediction with power absent | Actual |
|---|---|---|
| J2 motor output | Pin 1 reaches red M1, pin 2 reaches black M2. | |
| J5 encoder harness | Pins 1, 2, 3, 4 reach motor cable pins 1, 4, 2, 3 in that order. Trace B to GPIO33 and A to GPIO27. | |
| J4 external contacts, harness unplugged | HOLD closes 1–2 and 3–4 together. START closes 5–4 only. There is no connection between the two HOLD poles. | |
| TP3 and TP4 | TP3 reaches the driver side of HOLD and the R1 pull-down. TP4 reaches AIN1 and the R3 pull-down. | |
| TP5 | The pull-up goes to 3V3 through R2. | |

## Record each supervised decision

Use a fresh row for each attempt. Keep the motor disconnected through the first three rows. Isolate VM before any reset, upload or serial reconnection. Before moving leads or probes, isolate both supplies, verify discharge and wait for rest. Scope ground clips belong only on the agreed circuit ground. Neither motor terminal is ground.

| Stage | Evidence required for review | Record ID, decision and reviewer |
|---|---|---|
| Logic only, VM isolated | With `ENABLE_BENCH = false`, record DISABLED and observe AIN1 and nSLEEP through reset. Investigate any unexpected level or backfeed. | |
| Driver supply, output disabled | Under the approved V2 plan, record polarity, rail behavior, idle current, nFAULT and master-off decay. The V1 provisional 4.5 V and 0.15 A settings supply no V2 qualification. | |
| No-motor control rehearsal | Only on a separately approved test build, capture local HOLD and START ordering, nSLEEP before PWM, the no-edge stop and a separate early release. Witness the fall at the driver pin independently of the software log. | |
| Guarded pulse | After a fresh decision and full isolation, verify the bolted motor, clear cover and unloaded shaft. Retain film of direction, counts, supply behavior, release and coast. | |
| Fixed duty, then feedback | Establish feasible biases on this revision. Keep the calibration attempts separate from the scored series below. Leave unreachable targets open. | |

On unexpected motion, failure to turn, a trip, limiting, noise or heating, release HOLD and isolate VM. Preserve the first failure. The shaft may coast. Never induce a jam, short or live disconnection. Rehearse injected faults in [host replay](../Workshop/replay.cpp) only. The chip can recover automatically from some faults, including overcurrent. A fault indication and a software stop cannot substitute for physical isolation. Never restore power with HOLD pressed. After an abnormal stop open the DC master before touching HOLD again. If the controller hangs with enable asserted, pressing HOLD again can restore drive without a new START. There is no hardware restart interlock.

### Read the shunt in context

Keep a time-aligned PWM trace with the differential voltage across the sense pads (TP1 relative to TP2 on R0), using the supervisor's approved probe method. Identify an interval when the motor current actually traverses the shunt. For example, 18 mV across 0.20 Ω would indicate 90 mA in that path at that instant. Record the offset, possible copper drop between R4 and the pads, and resistance uncertainty. Leave the claim open if the signal is below the instrument's resolution.

The nominal chopping threshold is 0.20 V / 0.20 Ω = 1 A. That exceeds the [motor's extrapolated 0.36 A stall current at 6 V](https://www.pololu.com/product/5113/specs). The sense comparator has a blanking interval, and recirculation can bypass the shunt. Neither the threshold nor the supply display establishes winding RMS current or motor protection. Compare [TI's current paths](https://www.ti.com/lit/ds/symlink/drv8833.pdf) with the [original breakout](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts).

## Make the comparison twice

For **each** board retain 18 planned starts under Review 4. Randomize three repeats per mode at each speed and keep the order. Tune at 20 rpm only. Freeze gains before testing 35 rpm. Within each target use the same bias across fixed duty, P and PI. Record every start, including aborts. Cool and inspect between attempts. A revision starts a fresh series.

| Board and rpm | Fixed duty, three IDs | P, three IDs | PI, three IDs | Aborts or missing evidence |
|---|---|---|---|---|
| V1 · 20 | | | | |
| V1 · 35 | | | | |
| V2 · 20 | | | | |
| V2 · 35 | | | | |

For each full run use [the scorer](../Workshop/review.py) and independently check one interval. Keep final mean absolute error over intervals **starting** at or after 1.5 s, peak absolute error, duty-limit count and shaft turns. The teaching target is at most 3 rpm final MAE with no early trip. Compare cumulative ticks divided by 1204.44 with film up to the logged cutoff. Exclude subsequent coast. Withhold the speed claim if they disagree beyond your declared uncertainty.

Both boards need their own evidence. Compare matched settings only where separately qualified. If the harness, bias or gains changed, report a comparison of the two complete setups and identify the extra change.

## Worked observation · hypothetical data only

At 35 rpm a reviewer sees one P run from each rig. The board and the length of the encoder harness changed together. The predeclared allowance for the difference between film and encoder is 0.02 turn.

| Rig | Final MAE | Encoder ticks | Inferred turns | Film turns |
|---|---:|---:|---:|---:|
| V1 | 2.6 rpm | 1300 | 1.079 | 1.08 |
| V2 | 1.4 rpm | 1325 | 1.100 | 1.02 |

V2 appears to track better, but its witnesses differ by 0.080 turn. Withhold the speed claim. First inspect the synchronized cutoff on the original film. A late encoder cutoff and extra transitions on the longer cable could each explain the discrepancy. Have a reviewer reserve a second time-aligned trace. Predict whether a corrected cutoff would erase the disagreement before opening it. If the mismatch survives, review the harness and edge captures before considering another trial.

## Hand off the decision

Deliver the two revision records, annotated drawings, as-built bill and cost, raw traces, film, scored table, all stops and the condition that would reverse your verdict. Label replay, bench and independent evidence separately. Ask a second person to trace the released HOLD path on the isolated assembly and reproduce one speed calculation from the raw log. Record their first disagreement and who owns it. Leave every unperformed physical check open.
