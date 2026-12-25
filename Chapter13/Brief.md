# Commission · A prediction before the arm moves

I need to decide which layouts deserve another look before I spend time rebuilding the support. A missed inspection wastes a build. Too many unnecessary inspections would send me back to the straightedge. Show me where your advice depends on a guess about the joint.

The only data I am giving you are the four synthetic releases in [fit.csv](fit.csv). Work offline in this folder. Return a short calculation or a small program I can read. I will run the comparison myself. Leave my records unchanged.

## What I can tell you at release

The pin is fixed. The beam starts level and still, with no push. A single coin is at x = 75 mm for station B or 150 mm for H. Three identical coins share a centre r mm to the left. I give every predictor the same two fields, station and r in mm. File labels, identity, row order, mount, previous runs and motion after release are unavailable for prediction.

The beam contributes 30 mm to the signed gravity arm per coin weight and 12000 mm² to inertia per coin mass. Thus d = 30 + x − 3r and J = 12000 + x² + 3r². Use 6 ≤ d ≤ 21 mm. The assumed static resistance limit is 3 mm per coin weight. During downward sliding the assumed resistance is 2 mm. Gravity is 9810 mm/s². We have no measurement of resistance on the next mount.

I want the **vertical drop in mm of a dot 100 mm to the right, 80 ms after release**. Down is positive. A value of 1.90 mm or more means inspect. Decline unsupported inputs and explain why. Treat a hidden dot, contact, uncertain release or missing reference as unresolved in any proposed observation procedure.

## Please return three frozen predictions

1. Calculate P for a small rotation at constant acceleration. Show where time enters and check the units.
2. Fit L = a + bd by unweighted least squares. Fit G = γP through the origin on the same four rows. Report the fitted numbers with at least seven significant digits and retain full precision inside the calculation.
3. Give me a function or a worksheet taking station and radius to all three drops and flags. Demonstrate the B30 and H55 pair by hand. Name one change to the learned rule that none of my four training rows can detect.
4. Give me one check on the arithmetic, one physical assumption I could test with a side view, and one reason to decline an inspection decision even if a numerical prediction is available.

Freeze your equations now. I will select the smallest root mean square error on three new B settings, breaking an exact tie in order P, L, G. On a new mount I require no wrong flags and an absolute error at most 0.25 mm on every case. You may propose a revision after I return the record. Keep the original calculation available.

### Reviewer’s copy

For an independent commission, copy this page and the training CSV into a fresh workspace with no access to the rest of the course. You can also play both roles on paper. Date the returned formulas, use lab page 3 to select one, then open the trial. Do not give a builder the answer key or the evaluator's script while asking for an independent result.
