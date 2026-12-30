# From the breakout to a custom motor board

**Optional extension.** The [semester route](../SO101/Study.md#week-10) finishes the motor experiment with V1. Return here if the repair problem is worth another design cycle.

A new lab partner changes a motor cable. Is the wiring obvious enough to get the shaft moving again without a second person correcting it? Time the work, count the mistakes and save the original rig. You now have a reason to design a board and a fair way to decide whether it helped.

[Eight accounts from the workshop](Practice.md) · [Three printable worksheets](Lab.pdf) · [KiCad project](Driver/Driver.kicad_pro) · [Circuit drawing](Driver/Circuit.pdf) · [Budget](../SO101/Parts.md)

**V1** is the [original guarded motor experiment](../Workshop/Guide.pdf#page=3) with the Adafruit 3297 breakout. **V2** keeps the same motor, encoder and external controller. The supplied [R0 board](Driver/README.md) is the first editable proposal for V2. It replaces the breakout with a DRV8833PWR, local circuitry, five keyed connectors and accessible probe pads. Keep both rigs electrically separate from the SO-101 follower.

R0 is an unbuilt teaching design on **HOLD**. Everyone can review it. A decision to keep V1 is defensible. If you want to claim that V2 worked, you need an actual board, a local supervisor and physical results.

## A first session without buying anything

Read the [second and fourth workshop records](Practice.md). Print the [sheets](Lab.pdf). Give an assistant the following job before showing it the hidden view or an expected answer.

> A novice should be able to replace the motor cable without disturbing the encoder or bypassing the release. Keep the existing controller, protected test area and external disconnect. Propose the smallest change that might help. Give me a reason to reject it, the dimensions you lack and one observation I can reserve for a second reviewer. Work from local copies only.

Record the answer. Now reveal the underside photograph or section. Circle a claim the new evidence changed. Give a second assistant the [review instructions](board-review/SKILL.md) and the frozen records without the first verdict. A second opinion is useful when it has an independent source.

## Three visits to the same bench

| When | Task | Keep |
|---|---|---|
| [07 · slides 42–44](../Chapter07/Materials.pdf#page=42) · 2–4 h | [The cable arrives last](Lab.pdf#page=1). Build the [two configurations](Fit/fit.md) in SOLIDWORKS or edit the [OpenSCAD model](Fit/fit.scad). | Two contacts, one marginal fit, section views and the actual measurement you still need. The dummy dimensions do not describe R0. |
| [18 · slides 55–64](../Chapter18/Actuation.pdf#page=55) · 6–10 h | [A smoother trace on the new board](Lab.pdf#page=2). Work through the [schematic and layout](Driver/README.md), make a revision and predict a [comparison](Bench.md). | A before/after layout, numbered harness, failed and corrected checks, V1 observations and a V2 hold or test plan for [Review 4](../SO101/Reviews.md#review-4). |
| [26 · slides 42–45](../Chapter26/Workflow.pdf#page=42) · 4–8 h | [The mark on the underside](Lab.pdf#page=3). Break the [practice assembly](Release/README.md), review a proposed supplier package, then decide whether to fabricate. | Reproducible change, quote or allowance, owner decision, status of each physical step and a handoff for [Review 6](../SO101/Reviews.md#review-6). |

Plan 12–22 study hours. Add lead times and supervised time for any actual build. Review costs nothing with the supplied files and free tools. [The purchase plan](../SO101/Parts.md) keeps fabrication in a separate group.

## Run the checks

From the course root, use Python 3.10 or newer. The first three commands need only the standard library. The second deliberately returns exit code 1. The third deliberately passes two files that share the same error. The last needs KiCad 10 with its standard libraries and command-line tools.

```sh
python -B MotorBoard/check.py
python -B MotorBoard/Release/audit.py --demo mirror
python -B MotorBoard/Release/audit.py --shared
python -B MotorBoard/check.py --cad
```

The default check compares the supplied schematic and board pad assignments with a separate pin table. It exercises seven fit cases and sixteen placement faults. The CAD run adds electrical and board design checks, connectivity and an exported netlist. It also checks a temporary raw bill, placement file, eight plot layers and drill export. No vendor upload or connection to a device is involved. For a changed layout use the design rules for your chosen process and inspect your own plots.

Try a correction in a **copy**. On our first pass a ground via near U1 crowded the VM trace. A test-point reference also overlapped another pad. The edited board moves the return via, separates the labels and shortens the VM run to C1. Open the U1 area in KiCad. Move the via on pin 13 towards pin 12 until a rule fails. Undo the move and check again. A clean report cannot tell you whether the selected part, release behavior or signal quality is right.

## What goes to 嘉立创 / JLCPCB

The proposed split follows the [Robotont example](Practice.md). We own the requirements, schematic, parts, layout review and testing. The factory can make bare boards and assemble the surface parts. A supervised local bench can fit the through-hole headers and build the harness. A different split needs a new quote. A separate [layout service](https://www.jlc.com/portal/server_guide_65082.html) expects a confirmed schematic and design constraints. It does not validate the circuit for you.

1. **Freeze a candidate.** Record the revision, supply assumptions, enclosure drawing, cable map, BOM and firmware. Check each part's ordering code, lifecycle, package drawing and availability. The [selection ledger](Driver/Parts.csv) still has unresolved choices. A real quote and a qualified design review must precede a release.
2. **Inspect the board.** Set the chosen manufacturer's rules. Refill zones and rerun the checks. Plot both copper layers, masks, silkscreens, top paste and Edge.Cuts. Export drills with the same origin. Reopen the plots in an independent viewer. Check scale, mounting holes, pin one, slot and cutout interpretation, copper edge clearance and plausible annular rings. Verify the four holes are interpreted as nonplated cutouts. Review the actual receiving service's file rules.
3. **Prepare assembly separately.** Follow the [JLC SMT guide](https://www.jlc.com/portal/server_guide_4018.html) for the Gerber, BOM and coordinate-file route. Map supplier codes to the actual parts. Reconcile 20 design references with ten machine placements, five headers to hand-fit and five copper pads. Check a front view and the pickup orientation for U1. Confirm the origin, units, face and rotation convention with the supplier. Never submit the exercise CSVs.
4. **Stop before disclosure.** Keep the review local unless the project owner separately permits sending that revision for a quote. If permitted later, mark every pin-one or polarity indicator in the supplier preview. Review changes to parts, quantity, shipping destination, total price and lead time. A quotation is a separate decision from payment. Record a hold for any unresolved item.
5. **On return.** Record the lot and substitutions. Inspect the physical board and both harness faces. Follow [the staged bench review](Bench.md) from the beginning. V1 remains available if V2 fails. Never give an assistant access to the powered rig.

## A short decision memo

Attach the revision pair, the first rejected output, an independently checked observation, and what it cost to find the error. Record service time and speed separately. End with the evidence that would make you keep the other design. Label each row as proposed, checked on files, manufactured, observed or independently repeated. Leave the missing rows open.

[Course](../README.md) · [Course sources](../Readings.md) · [Combined cost sheet](../SO101/Parts.csv)
