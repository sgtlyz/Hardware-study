# Studio III review · A new pin for Mara's drawing board

**[Primary build · Predict where the gripper will land](../SO101/Reviews.md#review-3).** Submit this review for the SO-101 course. Use the worked case below to rehearse the argument or as the original independent exercise. [Previous motion bench route](../Workshop/Reviews.md#review-3).

Mara has borrowed a straightedge. It works along the outside of a window in her drawing. Now she needs to lift her pencil, move it into the middle of the window and draw the latch. The builder offers a counterweighted support. Another person will put it together next week.

Write a short recommendation for that person. They can keep the guide, try a particular layout on the table or spend their next hour measuring something. They cannot infer from a passing simulation that the support will feel right in Mara's hand.

**Allow 60–120 minutes after the lab.** Submit two pages and your dated prediction sheet. Attach calculations, sketches or a short script as needed. If you have already seen the reserved results, identify the exercise as a replay and specify the next observation you would keep private. The paper path carries full credit. No new parts or accounts are required.

## Page 1 · Reconstruct one prediction

Draw the beam at level. Mark the pin, dot, single coin and three-coin packet for B30 and H55. Put a short argument under the drawing for each of the following.

| Bring forward | Use it here |
|---|---|
| [09 · First motion](../Chapter09/Review.md) | Show why the resting branch ends for both layouts under the assumed 3 mm resistance limit. Give one fact a direction label alone cannot supply. |
| [10 · Energy and dynamics](../Chapter10/Review.md) | Compute the two inertias and predicted drops. Use angular impulse to test the two-millisecond reversal. Explain the limits of a comparison based only on endpoint energies. |
| [11 · Identification](../Chapter11/Review.md) | Hold the gravity moment fixed while changing inertia. Record the pair of settings and name an uncertainty that survives this comparison. |
| [12 · Prediction](../Chapter12/Review.md) | Mark which quantities are available at release. Place the camera frame and the target time on one time axis. Recompute the result after a 4 ms timing error. |
| [13 · Simulation](Lab.pdf) | Report one numerical error that changes a flag with the physical law held fixed. Then change one physical assumption while keeping numerical error small. |

If you kept a [SOLIDWORKS assembly](../Chapter07/SolidWorks.pdf), identify one clearance in a section view that might limit the swing. On paper mark the same possible contact. The paper beam and the full-size assembly have different mass distributions and joints. State which drawing each claim belongs to.

## Page 2 · Decide what survives reassembly

Give the [commission](Brief.md) to an assistant in a separate folder or work through it yourself. The reviewer controls selection and testing. Use the same station and packet radius for all three predictors. Keep mount identity for grouping the evidence.

1. Attach the three fixed equations, the three selection errors, your signed choice from lab page 3 and one result that could make you withdraw it. Score the original choice even if you now prefer a different model.
2. Compare B and H at fixed gravity arm on A. Next compare A and R at fixed layout. Use at least one actual pair of differences to challenge a proposed explanation. Keep the A control separate from the six-row R verdict.
3. Show the largest error and every wrong flag for the chosen equation. State the cost to the builder of missing an inspection and of requesting one needlessly. Would you keep this threshold if a missed call cost an afternoon and a check took two minutes? Say what additional evidence you need to set it.
4. Give the other side its best case. For example, a guide may spare the builder a calibration but make Mara reposition it at every interior edge. Name the observation that would make you switch. Give one instruction you would change in the builder's brief.
5. Reserve a new installation for any repair. Write down the change, the conditions you will hold fixed and the rule by which you will judge it **before** that installation is opened.

## Optional bench appendix · Find out what a camera can settle

Use the unpowered mounted beam on [build pages 5–6](../Chapter08/Build.pdf) only. If the upright rig, secured packets or timing reference are unavailable, use lab page 5. The pencil balance can show a direction but its pivot can move. No powered motion, body contact or human loading belongs in this exercise.

- Check the brace, covered fastener, taped packets and both stops. Remove the paper post. With the load supported, check that the dot 100 mm from the pin can travel past the 3.5 mm reference without rubbing or hitting a stop. Leave both stops in place. Stop the exercise if anything shifts or obstructs the travel.
- Give the mounting an ID. Mark the centre of each packet and record actual distances and uncertainty. Tape a scale next to the dot in its plane of motion. Fix a side view looking along the pivot axis. Include the level line and the release in the image. Check the recorded timestamps.
- Freeze the predictions first. Try three releases at each of B30 and H55, alternating the order across pairs. Return to level and stillness each time. Withdraw the support without pushing. Keep the unedited clips, including obstructed trials. A replaced pin or changed washer starts a new installation. A new radius on the same pin does not.
- Record the last supported frame and the first free frame. Add 80 ms to each time. Find visible frames at or outside both ends of that window. For monotone descent subtract the displacement uncertainty from the earlier drop and add it to the later one. Include scale and zero errors. If the dot is hidden, the pin moves, the release is disturbed, contact intervenes or monotonicity is doubtful, mark the bound unresolved.

| Setup / clip | Station / measured r | Release window (ms) | Bracketing frames | Drop range (mm) | Flag / reason unresolved |
|---|---|---|---|---|---|
| | | | | | |

For a range [l, u], a lower endpoint at least 1.90 mm settles a flag. An upper endpoint below 1.90 mm settles a clear reading. Otherwise keep the flag open. For prediction p, the smallest possible absolute error is max(0, l − p, p − u) and the largest is max(|l − p|, |u − p|). Compare **both** with 0.25 mm. An interval that overlaps the acceptable band may still include a failure.

For example, [1.82, 2.03] mm leaves the flag open. A prediction of 1.94 mm is within 0.12 mm of every allowed drop. The accuracy question and the inspection question have different answers. Keep this example and the synthetic CSVs apart from your observations. A pair of filmed settings can challenge a claim. It cannot stand in for all six reserved settings.

## A note to the designer of Chapter 14

Write two example records for the interface. One has a supported input and a predicted drop. The other concerns an unknown mount or a changed packet. Include the setup and model revision, geometry and units, release conditions, reference time, horizon, evidence source, applicable range, status and review action. Specify which change makes an earlier record stale. Make sure the receiving component cannot read an absent prediction as a zero.

The most authority I would grant this screen is to request inspection. Someone else must decide whether the straightedge still serves the drawing task.

## Marking guide · 20 points separate from the lab

| Evidence | Points |
|---|---:|
| Diagram, moment, inertia and reversal argument with units | 4 |
| Reproducible fits, common information and signed selection | 4 |
| Separate layout and mounting comparisons, worst error and flags | 4 |
| Numerical and physical challenges, an interval and a fresh test | 4 |
| A credible alternative for Mara, a change to the commission and two interface examples | 4 |

A documented failure with a decisive follow-up can earn all 20 points. Give no credit for calling a synthetic result an observation of a physical pin.
