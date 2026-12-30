# Motor Lab R0 · circuit review

A repairable breakout rig works as the reference design. On a duplicate of this project, try to make it harder to confuse the supply plug and a motor lead, easier to probe the sense path, or quicker to replace the harness. Save one rejected revision with the reason it failed.

**HOLD · unbuilt design.** The drawing assumes an external USB-powered Adafruit Feather V2, a separate current-limited bench source and a switched, guarded motor rig. No standalone use, batteries, attachment to people or connection to an SO-101. A hardware review must precede fabrication. Use [the staged bench record](../Bench.md) if a qualified supervisor later clears the physical build.

[Project](Driver.kicad_pro) · [Schematic](Driver.kicad_sch) · [Readable drawing](Circuit.pdf) · [Layout](Driver.kicad_pcb) · [Parts for one board](Parts.csv)

![R0 bare board rendering with the two pairs of power and motor pads separated across the board](Top.png)

KiCad 10 bare-board render, front view. The copper under the mask is faint. Inspect both copper layers in the editor. The two-layer outline measures 64 × 48 mm with nominal 1.6 mm thickness and four 3.2 mm cutouts centered 4 mm from the edges. Treat mounting hardware, edge clearances, solder tails, cable bends and housing fit as open questions. Replicate the review with the real geometry, not the 60 × 40 mm fit coupon.

## Read the cable from both ends

Number each row by pad number. Locating the square pad on this board helps, but looking into the mating plug can reverse the apparent order. Trace every final cable with both supplies removed. Keep a photograph of each face. Numbers in the second column increase from pin 1.

| Interface | Board pins in order | Other end |
|---|---|---|
| J1 · XH 2.50 | VM, GND | Current-limited source through an external rated DC master on the feed. Verify polarity. R0 has no reverse-polarity protection. |
| J2 · PH 2.00 | M1, M2 | Pololu 4762 pin 6 red and pin 5 black. Both are driven. Never attach a grounded clip to either one. |
| J3 · XH 2.50 | ENC_A, ENC_B, 3V3, FAULT_N, GND, ENABLE, HELD, START, PWM | Feather GPIO27, GPIO33, regulated 3V3, GPIO21, common ground, GPIO32, GPIO19, GPIO14, GPIO26 respectively. Do not route motor current through this cable. |
| J4 · XH 2.50 | SLEEP_N, ENABLE, HELD, GND, START | One normally open HOLD pole joins 1–2. The other joins 3–4. A separate normally open START button joins 5–4. Verify the input pulls in the exact firmware revision. |
| J5 · XH 2.50 | GND, 3V3, ENC_B, ENC_A | Pololu 4762 pins 1, 4, 2, 3. Use the manufacturer's motor-side drawing to check A and B. The earlier service harness uses a different signal order. |

J1 and J2 deliberately differ in family and pitch. Obtain the actual keyed mates, contacts, lead gauges, suitable tools or pre-crimped leads before freezing the headers. The motor's six-way cable needs a split at its free end. Preserve strain relief and insulation. The [Feather pinout](https://learn.adafruit.com/adafruit-esp32-feather-v2/pinouts), [motor drawing](https://www.pololu.com/product/5113) and [V1 source](../../Workshop/Drive/Drive.ino) are separate checks on this table.

## Four decisions to challenge

1. **Package.** U1 is [DRV8833PWR](https://www.ti.com/product/DRV8833/part-details/DRV8833PWR), PW TSSOP-16, with no exposed pad. Do not substitute PWPR on this land pattern. Only bridge A drives a motor. AIN2 and both B inputs tie low. B outputs stay open. R5 returns BISEN to ground. Review PWM drive/coast behavior in the [TI truth table](https://www.ti.com/lit/ds/symlink/drv8833.pdf). Compare with the [V1 breakout](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts).
2. **First power.** Keep the bench firmware disabled. R1 pulls nSLEEP down on the driver side of HOLD. R3 holds AIN1 low. R2 pulls open-drain nFAULT to 3V3. Releasing HOLD can take away drive with code stuck high, but the circuit has no latched restart inhibit. Closing it again can restore drive. After an abnormal stop isolate VM at the master and leave the system off for investigation. Check the fault line and both supply sequences for backfeed.
3. **Current paths.** Trace the local path around C1, U1, the winding and R4. C2 goes from VCP to VM. C3 goes from VINT to ground. VINT supplies no external device. Its schematic power flag models an internal source. C4 is tentative bulk storage. Choose exact capacitors from bias and temperature curves. Check at least 10 µF effective local VM bypass for this design, review cable energy separately and validate rail excursions. Verify both shunts' power and pulse ratings. The nominal 1 A trip point exceeds the motor's published extrapolated stall current. It cannot protect the motor on its own.
4. **Test access.** Mark TP1 and TP2 across the A sense path, then TP3 sleep, TP4 PWM and TP5 fault. Check probe access with every mate present. The pair at R4 is not a calibrated four-terminal sensor. Inspect the relatively long PWM route from J3 and its return. Predict which edge measurement at U1 would make you reroute. Add a physical probe access drawing before any release.

## Review a revision in KiCad

Open a copy of the project in KiCad 10 with the matching official symbol and footprint libraries. Keep the original R0 available. Resolve the stock number for every component, check pad-to-pin order and keep the land pattern beside the package drawing. [Parts.csv](Parts.csv) is a selection ledger. It contains ten surface placements, five hand-fitted headers and five bare copper test points. It deliberately omits supplier stock codes and cable purchases. Never submit it as an assembly BOM.

As a first edit, move the controller connector or the PWM test pad on a working copy. Predict the change in signal length and plug access. Refill the plane, inspect its return paths and run the checks. A short trace that buries a probe point can be a worse design. Put the before and after views side by side at the same scale. For a changed interface, version the pin contract separately and have another person derive it from the hardware.

From the root of the supplied course run `python -B MotorBoard/check.py --cad`. The script checks the supplied flat R0 project and makes a temporary copy for the [KiCad CLI](https://docs.kicad.org/10.0/en/cli/cli.html). Its lightweight file reader is specific to this study. Use KiCad's full parser for an edited project. Keep unfamiliar file formats on hold. The original passed KiCad 10.0.8 ERC, DRC with zone refill, unconnected-pad and schematic-parity checks, and an independent 20-reference, 61-pin comparison. No load, temperature, EMC, mechanical, factory or motion tests have been run.

## Reopen your plots

To inspect a retained copy, work in a separate local review directory containing copies of the three KiCad project files. Start with an empty plots folder. These commands reproduce the study exports tested with KiCad 10.0.8. Keep the files local and separate from any supplier submission.

```sh
kicad-cli pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts -o plots/ Driver.kicad_pcb
kicad-cli pcb export drill -o plots/ Driver.kicad_pcb
kicad-cli sch export bom -o raw.csv Driver.kicad_sch
kicad-cli pcb export pos --format csv --units mm --side front --smd-only -o front.csv Driver.kicad_pcb
```

Open the plots and drill file together in GerbView. Verify the 64 mm outline width and identify all four mounting cutouts on the outline layer. The raw front placement for U1 is (130, −84) mm in the exported coordinate system. The top left of this board is (100, −60) mm in that same system. U1 therefore sits 30 mm from the left and 24 mm down. Mark it on the plot. Changing the origin on only one file can put a correct component off the board.

The symbols and footprints embedded in the course project come from the official KiCad libraries under [CC BY-SA 4.0 with the design exception](https://www.kicad.org/libraries/license/). [Back to the studio](../README.md)
