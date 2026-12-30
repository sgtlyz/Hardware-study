# Six physical reviews

Use the current [station record](Handoff.md) at weeks 2, 4, 7, 10, 12 and 14. Point to observations you already have. A useful failure can earn analysis credit. Mark each claim as paper, software replay, bench or independently repeated. Record equipment, operator, date, raw evidence, first reply, a disagreement and the next test. A hold is appropriate whenever the equipment or supervision gate is open.

## Review 1

Follow [lab page 1](Lab.pdf) and the [Chapter 01 divider](../Chapter01/Lab.pdf#page=2). Use one undisclosed loading resistor. Record meter input impedance, predicted and measured midpoint and actual supply. Film a paper pointer reversing and downsample it with two phases. Keep the interval where the inferred direction differs. Write a one-line reason why a servo's position alone cannot certify delivery. No arm purchase needed yet.

## Review 2

Deliver a single follower with six labeled motors, calibration tied to the same ID and port mapping, a photograph of the clamped base, a protected rest and either a dimensional correction or measured clearance that justifies keeping the fit. Include an editable locator sketch and assembly in SOLIDWORKS, actual dimensions, cost receipt and five tray reseatings. Record the largest shift. Show a passive alternative, such as a chute, and why the second pickup location changes your decision. Resolve interference and wire tension before permitting motion.

## Review 3

Run the two seeds on [lab page 3](Lab.pdf). Compute the same point with one transform chain by hand or an independent simulator. Keep uncertainty in the jaw reference separate from calibration. Record a shoulder moment with dimensions, compare opposite approach directions and test a withheld third pose. Use the original Chapter 13 predictor as a competing estimate if desired. A position-only solution, a screenshot and a collision-free physical approach support different claims.

## Review 4

Complete **all of [the original motor review](../Workshop/Reviews.md#review-4)**. The [driver firmware](../Workshop/Drive/Drive.ino), [control loop](../Workshop/Drive/Control.h), [C++ replay](../Workshop/replay.cpp) and [analysis](../Workshop/review.py) stay on the independent motor rig. Demonstrate the release path before motion. Submit the 18-attempt table or a documented stop at a failed commissioning gate. Explain why PWM limits, gains and current assumptions cannot be copied to a bus servo. A follower trajectory cannot substitute for this review.

## Review 5

Choose a fixed crop, ruler reference and two routes. Submit a marked-up frame of all nine windows and retain images from a fresh installation. Compare at least one successful detection with an empty scene, two red objects, an exposed tray marker and one obscured green patch. Inject bus delays, dropped permits and clipped commands only in software. Rehearse power loss and restart roles on the isolated rig. Keep shoulder support, pinch points and the cable sweep in the inspection. Identify a hazard beyond the view of the classifier.

## Review 6

Use [the trial ledger](Handoff.md) and the [Chapter 27 defense](../Chapter27/StudioReview.md). Keep the same 40-point evidence rubric. Score full task performance separately.

- A reviewer shuffles six permitted placements, three per pad, and four no-move challenges. Isolate before placement. Run all no-move challenges with the motion output disconnected. Compare the proposed decision with the sealed expected answer before any possible authorization.
- Count a delivery only when the correct cube leaves the chosen pad, comes to rest completely inside the tray and stays there for two seconds after withdrawal. Preserve a continuous witness. A refusal on a valid scene counts as a missed delivery.
- Aim for at least five deliveries in six, at least two per pad, all four deliberate holds and no unplanned motion. One unexpected movement ends the session. Missing records leave the claim open. Repeat a revision as a new series.
- Give the next person the BOM, locator CAD, arm and calibration IDs, scene registration, route revision, withheld decision, logs and your revised [AI procedure](pick-review/SKILL.md) after scoring. Only an independent repeat earns the transfer check. A solo repeat after a break still counts as bench work.

**Worked review.** A first series gives A 3/3, B 2/3 and 4/4 holds. In B's second attempt the jaw positions were correct and a red patch appeared in the tray, but the film shows the cube resting on the rim. Keep the miss. With no other disqualifier the series meets the teaching threshold. A technician who needs six certain deliveries can still reject it. Change one locator dimension and repeat the whole series before claiming an improvement.

**Transfer check.** Run the week 13 change to [the review tool](adapter.py) on the saved, unfamiliar lighting condition with no motion output. Withhold the scene until the operator has stated a prediction. Record what the new tool asked to see and whether it was sufficient. Keep this observation separate from the ten-trial score. Use the existing delegation and test rows of the [rubric](../Chapter27/StudioReview.md).

If you chose the [board studio](../MotorBoard/README.md), include your fabrication decision alongside the V1 record. A physical V2 comparison is optional. It cannot replace V1.

[Return to the build](README.md)
