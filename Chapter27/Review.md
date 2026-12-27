# Worked defense · keep the failed installation

Read after signing lab page 4 and trying [the thicker replacement](Trial.pdf). Every reading, duration and intervention in this example is **constructed**. The geometry is reproducible. No observation here comes from a physical build.

## A completed example of the commission

**Decision.** A teaching assistant needs to reset the fixture before class. I will recommend a route only if it preserves the projected clearance and a technician can replace the cord within 60 seconds, keeping the reference intact and leaving both hands available for the stroke. The 5 mm reserve makes a visible near miss on our paper grid worth investigating. Neither number is an equipment standard.

**Cost.** My planning inventory is one sheet, one scrap card, 18 cm of cord, removable tape, a ruler and a pencil. I set a zero purchase limit given that inventory. I allow 25 minutes for a first mock-up and 10 for a remount. Actual construction time and spending are unknown in this paper example. If the materials are unavailable I can commission the drawing and check the calculation now. I leave the hardware decision open.

**Builder reply, constructed for review.** “Pin the middle. The nearest the cord can come is 14.5 mm. The fixture is ready.”

**My objection.** The builder has evaluated a nominal shape. A point held in space can still let material through. I would ask the builder to identify the mark held by the clamp and show how a new installer can locate it.

### The calculation I can reproduce

Use millimetres. The greatest projected depth of a point below two level anchors is at most half the square root of the squared length minus the squared horizontal run. A straight V reaches that limit. For uneven anchors, replace both heights by the deepest permitted height before bounding any point below them. The distance to each anchor can only decrease in that replacement. The proof applies to every point below both anchors. Shallower points already satisfy the bound.

| Layout | Horizontal run and free length | Nominal clearance | Installation limits and resulting lower bound |
|---|---|---:|---|
| A | 120 and 130 | 2 mm | 119 and 131, H = 27, a = 1, w = 3. The lower bound rounds down to −2.89 mm. |
| B | 60 and 65 on each side | 14.5 mm | 59 and 66, H = 27, a = 1, w = 3. Each side has at least 9.70 mm under these limits. |
| C | 120 and 130, anchors 9 higher | 11 mm | 119 and 131, H = 36 relative to the raised row, a = 1, w = 3. At least 6.11 mm. |

Here H is a lower bound on actual edge depth. The anchor depth a and full width w are upper bounds. Round lengths, a and w upward and runs and H downward to avoid gaining fictional clearance. A negative lower bound alone leaves the design open. The nominal A construction gives a separate, concrete counterexample. With a 2 mm wide cord, a symmetric V and the card at zero, the gap can be 2 mm.

I would try C first if the upper strip is vacant and the anchor locations are negotiable. It removes a step from every reset. I would change to B if the connectors must stay where they are. In that case I would require a way to verify capture of the material mark. Both choices still need the service test.

### A disagreement that survives a passing reading

| Example entry | Source | What I would keep |
|---|---|---|
| A0, card centre −72 | Constructed V | Outside the interval occupied by the drawn cord. No measured gap. |
| A0, card centre 0 | Constructed reading | 2 ± 1 mm. Even the upper end falls below 5. |
| B0, card centre −30 | Constructed reading | 14 ± 1 mm. Compatible with the bound. |
| B1, after replacement | Constructed reading | 8 ± 1 mm on the left, below the 9.70 lower bound even at the upper end. |

For B1 the reading and the installation claim cannot both hold with the stated allowances. I would suspend the full-stroke claim, preserve the paper and inspect both corners of the card and the tape marks during reversal. A narrower service-access check can proceed with the card removed.

If the guide allows slip but the total free length stays below or equal to 131, the opposite span consumes at least 59. Either side can therefore use at most 72. The resulting model floor is 3.86 mm, about 3.87 mm rounded to nearest. In [the bench](Bench.html), select B, adverse dimensions and +6.5 mm. The left side has 72 and the right side 59. At a centre of −29.5 the drawn configuration actually misses the target. This is one kinematic possibility. A simulator cannot show which shape a real remount produced.

## The printed challenge

**Original slip.** The sleeve leaves 26 − 2 − 4/2 = 22 mm before allowing any bow. The normal test has U = 2(26 − 2 − 5) − 4 = 34. For 64 over 56, the radicand is 960. Since 34² = 1156, the slip covers both spans if the span limits are true. The gap bound is 22 − √960/2 ≈ 6.508 mm. The program reports a conservative 6.50.

**R.** The 124 total and a 56 minimum on the other side allow up to 68 on either side. The radicand becomes 1488. The conditional lower bound becomes 22 − √1488/2 ≈ 2.713 mm. The old guarantee has lost its premise. The return reading spans [3.5, 4.5]. It contradicts the old bound and fails the task. The new bound permits it. The outward interval [6.5, 7.5] cannot settle a claim about the return. The shift in the mark is evidence of slip. It does not quantify every contributor to the smaller gap.

**A revised limit.** For a 5 mm reserve, L² must be at most 56² + 34² = 4292. The largest admissible whole-mm upper limit is 65. Check the neighboring integer. 65² = 4225, while 66² = 4356. These limits apply to each span. A total alone would need to be at most 121 under the stated minimum runs to enforce a 65 upper limit by subtraction.

**S.** The clamp restores the 64 limit. The observed interval [7.5, 8.5] is compatible with the model and clears the threshold. A replacement took 83 seconds and damaged the grid. The service target fails twice. Inspect or replace the damaged reference before relying on another measurement.

| Installation | Geometry | Local observation | Service | Full handoff |
|---|---|---|---|---|
| R | Open under revised limits | Violated on return | Meets stated conditions | Hold |
| S | Covered while limits hold | Meets target at the observed minimum | Too slow and destructive | Hold |

**Decision to the technician.** I would allow a tabletop comparison of fastening methods on a fresh sacrificial sheet. I would withhold both installations from the next class. The assembler can try a removable clip that grips a marked material point. A second installer should replace it from the written instructions, under the same time and reference constraints. Keep both corner readings and film or mark the cord position during reversal. Check both sides under the new span limit and retain the original time and gap records.

I would reconsider if a new installation preserves all references, meets the time limit, retains the chosen maximum lengths and no measured interval disputes the bound. A review that prefers relocating the anchors is defensible if the missing space is checked and a fresh calculation is supplied. Do not combine the service time from R with the clearance evidence from S.

## After the trial

The published case is now familiar. Select another condition for the amended design, such as a sleeve near one anchor that makes the edge harder to read. If your intervention hides the edge, the right answer may be to change the method of observation. Save that change with the old sketch and your [final record](Handoff.md).
