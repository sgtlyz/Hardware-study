# One review · Leave room for the second face

I would keep two metal-like teaching stock M options. The 3 mm link at a 13 mm gap weighs less and has more space on both sides. The 6 mm link at a 12.5 mm gap buys stiffness. I would try the thinner one first on a dummy fixture. If the mounting hole deforms or the hand point shifts too far under a real sideways load, I would reopen the choice.

The following are predictions. Write actual SOLIDWORKS results in a copy of [BuildRecord.md](BuildRecord.md).

## 1 · Keep the moment

At level C the forces sum to (0, −3) N. The anchor contributes 150(−6) − 200(0) = −900 N mm about O. The replacement at O needs that clockwise couple. A designer choosing a fastener at A needs the separate 6 N pull even when the frame as a whole sees only 3 N down.

At vertical C the sum is (−1.950, −4.000) N. The anchor moment is 150(−1.235) − 200(−3.705) = +555.75 N mm using the rounded components. The stop acts between two pieces of the moving arm. Draw a loop around both pieces and it vanishes from the external load list. G has no anchor and delivers (0, 0) N when level and (0, −4) N when vertical. These are the massless cases from [Chapter 06](../Chapter06/Review.md).

## 2 · Reproduce a missed collision

The anchor lies 250 mm from O at α = arctan(4/3). Relative to the link, its longitudinal and transverse coordinates are 250 cos(θ − α) and 250 sin(α − θ). The strip and circular post overlap in projection when the absolute transverse coordinate is below 15 + 8 = 23 mm.

The limits are α ± arcsin(23/250), about **47.8514° and 58.4088°**. Equality gives tangency. Throughout that interval the longitudinal centre lies between 248.94 and 250 mm. Even the outer radius cannot reach the 300 mm bore, the nearest one, or the 310 mm end. A quick check at 47°, 48°, 53.1301°, 58° and 59° should give three overlapping poses bracketed by two clear ones at g = 2 mm.

At alignment the post occupies the entire circular contact footprint within the blank. The overlap depth is the intersection length of [0, 10] and [g, g + 6].

| Gap | Link depth | Predicted overlap volume | Interpretation |
|---|---|---:|---|
| 2 mm | 2–8 mm | 1,206.37 mm³ | The entire thickness intersects the post. |
| 10 mm | 10–16 mm | 0 | Faces touch. |
| 12 mm | 12–18 mm | 0 | There is 2 mm of nominal clearance. |

If a CAD check reports zero at 2 mm, inspect the selected bodies and the orientation of the distance mate. Check that H lies near (180, 240) mm relative to O. If the tip points into a different quadrant, change the angle reference. If the post sits behind the frame, reverse its mate. Leave the geometry intact until you understand the discrepancy.

## 3 · Make a place for both faces

For post clearance, move the link inward, shorten the spacer and lengthen the post. For outer extent use the opposite direction, a longer spacer and a thicker link. The two extrema need not occur on the same build.

| Gap and thickness | Lowest gap (mm) | Outer extent (mm) | Decision |
|---|---:|---:|---|
| 12 and 6 | 0.7 | 19.2 | Below 1 mm at the post |
| 13 and 6 | 1.7 | 20.2 | Beyond the proposed cover |
| 13 and 3 | 1.7 | 17.2 | Keep for further checks |
| 12.5 and 6 | 1.2 | 19.7 | Keep for further checks |

The constraints are g − 11.3 ≥ 1 and g + t + 1.2 ≤ 20, all in mm. For T6 this leaves **12.3 ≤ g ≤ 12.8**. Reducing thickness at a fixed near face changes the cover check alone. A mid-plane mate would change both surfaces. The 0.6 mm running allowance is a proposal that needs measurement with real bearings and loads.

## 4 · Bending and the assumption that came back

With x measured from the clamp and v positive with the load, integrate EI v″ = F(L − x) twice. The clamp gives v′(0) = 0 and v(0) = 0. Hence EI v′ = F(Lx − x²/2) and EI v = F(Lx²/2 − x³/6). At the end, δ = FL³/(3EI). The outer fibre at the root has nominal stress FL(t/2)/I.

Use b = 30 mm, L = 120 mm, F = 4 N. With t in mm and E in MPa the answers reduce to δ = 921600/(Et³) mm and σ = 96/t² MPa. For a check, halving thickness multiplies displacement by eight and stress by four.

| Stock and t | Nominal δ (mm) | δ at t − 0.2 (mm) | Nominal root stress (MPa) | Nominal mass (g) |
|---|---:|---:|---:|---:|
| M, 6 | 0.061 | 0.067 | 2.67 | 153.08 |
| P, 6 | 1.707 | 1.889 | 2.67 | 68.03 |
| M, 2 | 1.646 | 2.257 | 24.00 | 51.03 |
| P, 8 | 0.720 | 0.777 | 1.50 | 90.71 |
| M, 3 | 0.488 | 0.600 | 10.67 | 76.54 |

The 8 mm P wins against the 2 mm M on strip displacement. Even at the lowest acceptable g = 12.3 mm it reaches 21.5 mm at the outer face, beyond the cover. A different test or package could reopen that option. No strength criterion was supplied. A nominal stress cannot establish a fatigue life or a safe load.

Subtract three circular areas from the 320 × 30 mm blank. T3 has volume 28,347.611 mm³. Multiplying 28.347611 cm³ by 2.70 g/cm³ gives 76.54 g. Its centre of mass lies halfway along the 300 mm reach. At level the extra holding force is 0.07654 × 9.81 × 150/300 ≈ 0.375 N. The first estimate of 1 N becomes about 1.38 N even before adding the slider and fittings.

## 5 · The scale cannot see an edge

Both patterns average 40 N over 2,000 mm², or 20 kPa. The uniform centre lies at 25 mm. On the other pad the first 400 mm² carry 20 N, or 50 kPa, and the remaining 1,600 mm² average 12.5 kPa. Their resultants act at 5 and 30 mm. The combined centre is 17.5 mm. The 7.5 mm shift changes the moment by 300 N mm.

For a harder pair, put 20 N uniformly on each of the two outer 10 mm strips and leave the middle unloaded. Compare that with the uniform pad. Both have their resultant at 25 mm and the same total force. A spatial pressure measurement on the dummy block could distinguish them. A sensor still averages over its own footprint and may miss a smaller peak. Normal pressure does not give tangential traction or Mara's experience.

## 6 · A reviewer's cases

I would reject the shortcut on page 3. It skips intermediate poses, changes a requirement without approval and keeps a weight estimate that its own geometry undermines. My private check would place T6 at g = 12.9 mm. The outer face reaches 20.1 mm even if the nominal model clears.

| Case | Nominal pose | Minimum gap | Outer extent | Worst tip | Decision |
|---|---|---:|---:|---:|---|
| just | separate | 1.00 | 19.50 | 0.067 | KEEP at equality |
| flush | touch | −1.30 | 14.20 | 0.600 | REVISE gap |
| thicker | separate | 1.20 | 21.20 | 0.948 | REVISE package |
| moved | separate | 1.70 | 17.20 | 1.144 | REVISE strip |
| short | separate | 1.20 | 19.70 | 0.797 | KEEP for this fixture |

All three numeric columns are mm. The moved case has nominal deflection 0.930 mm. At 2.8 mm thickness the same load gives 1.144 mm. For short, the clamp has moved closer to the end. The reduced span is doing the work. I would keep the original 120 mm test unless the fixture designer can justify the change.

For Chapter 08 I would send both M options with a note to measure sideways excursion at the actual load point, confirm clearance at the new bearing and decide with Mara whether a cover would obstruct the page turn. The alternative of moving the cup remains available at her own desk.

## Marking guide · 40 points

| Task | Points | Evidence |
|---|---:|---|
| 1 | 6 | Resultant and couple (3), load directions and internal contact (3) |
| 2 | 8 | Interval and finite geometry (4), overlap volume (2), touch and gap distinguished (2) |
| 3 | 6 | Both bounds (3), feasible interval (2), correct reference face (1) |
| 4 | 8 | Clamp and derivation (3), ranking and package conflict (3), mass correction (2) |
| 5 | 5 | Pressure maps (2), moment (1), counterexample and measurement limit (2) |
| 6 | 7 | Commission and retained authority (2), private test (1), cases and changed fixture (2), two revisions and handoff (2) |

The paper path can earn all 40 points. Record completion of the separate CAD workshop only after building, editing and reopening the native files.
