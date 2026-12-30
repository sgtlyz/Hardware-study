# One sorting station in fourteen weeks

A red cube starts on A or B. A single SO-101 should leave it entirely inside the blue tray. Weeks later, someone will take the tray off, put it back and repeat your test. Build the evidence for that person as you go.

**Start with [week 1](#week-01).** The linked page ranges are the semester reading. Each number before the dot is a chapter. The chapter folders contain complete lectures and alternative projects. Close them when the week's decision is made.

Use one copy of [Handoff.md](Handoff.md). Add one result per week. A sketch, a row of numbers or a saved program can be the entire entry. The six reviews revisit these entries. Keep the assistant's prediction separate from your own test. A rejected idea can stay in the margin.

Plan **88 hours** across 14 weeks, including the scheduled bench work. Printing, waiting for access and rebuilding can take longer. If you run out of time, mark the missing observation and use the supplied replay. Resume at that check when the equipment is available. A replay earns analysis credit only. Physical work follows [Setup](Setup.md) and [the motor guide](../Workshop/Guide.pdf#page=3) in full. No AI operates hardware.

**On a busy week**, read the first linked passage and add a prediction to the open row. Leave the test pending. Next time, start there. Skip the longer cases without building up a reading backlog. If you study alone, give a recorded five-minute defense and mark independent replication as pending. Keep the same supervision requirements for physical tests.

Run commands from the extracted course root with Python 3.10 or later. You can start on paper. Use [the parts list](Parts.md) before any purchase.

| Week | Chapters | One decision | Hours |
|---|---|---|---:|
| [01](#week-01) | 00–02 | Pick a witness | 5 |
| [02](#week-02) | 03–04 | Catch a missed reversal | 6 |
| [03](#week-03) | 05–06 | Give the arm a job worth doing | 6 |
| [04](#week-04) | 07–08 | Make a tray that goes back in place | 8 |
| [05](#week-05) | 09–10 | Choose the point on the jaw | 6 |
| [06](#week-06) | 11–12 | Separate a bad zero from a late observation | 5 |
| [07](#week-07) | 13 | Decide whether the model earns a trial | 6 |
| [08](#week-08) | 14–15 | See what the smart servo hides | 6 |
| [09](#week-09) | 16–17 | Freeze a controller before the second speed | 6 |
| [10](#week-10) | 18–19 | Judge the stop as well as the speed | 8 |
| [11](#week-11) | 20–21 | Find the first sign of an empty grasp | 6 |
| [12](#week-12) | 22–23 | Draw the boundary of a valid pick | 5 |
| [13](#week-13) | 24–26 | Teach a reviewer when to hold | 7 |
| [14](#week-14) | 27 | Hand over the station | 8 |

## Week 01

**Pick a witness** · 5 h · [00 · 2–4](../Chapter00/Introduction.pdf#page=2) · [00 · 17–20](../Chapter00/Introduction.pdf#page=17) · [01 · 5–11](../Chapter01/Measurement.pdf#page=5) · [02 · 14–16](../Chapter02/CalibrationSlides.pdf#page=14)

Start with the [hinge brief](../Workshop/README.md#the-first-fifteen-minutes). Give your assistant the 90° stop and keep a second angle private. Sketch what the recorder changes. Use the [meter and divider](../Chapter01/Lab.pdf#page=2) with a reference reading. Without a meter, try the [paper case](../Chapter01/Lab.pdf#page=1) and leave the measurement open. Book equipment now if you want a physical result.

Run `python -B SO101/rehearsal.py` once. The arm comes home in both runs. Catch the difference the joint log misses. Apply the hinge lesson to the cube.

**Keep** a prediction and the independent observation you would trust over the display. Next week check the timing of that observation.

[Next week](#week-02)

## Week 02

**Catch a missed reversal** · 6 h · [03 · 3–7](../Chapter03/Signals.pdf#page=3) · [04 · 4–6](../Chapter04/Sampling.pdf#page=4) · [04 · 12](../Chapter04/Sampling.pdf#page=12)

Film a paper pointer. Read every other frame twice, starting once on the first frame and once on the second. Mark where the two accounts of direction disagree. Ask AI to suggest a smoother before showing it the missing reversal. Decide when your own camera evidence should be called inconclusive.

**Keep** one annotated trace with the divider result from week 1. This becomes the rule for judging an ambiguous delivery.

[Review 1](Reviews.md#review-1) · [Next week](#week-03)

## Week 03

**Give the arm a job worth doing** · 6 h · [05 · 2–6](../Chapter05/Needs.pdf#page=2) · [06 · 19](../Chapter06/Structure.pdf#page=19) · [06 · 34–37](../Chapter06/Structure.pdf#page=34)

Place a cube on each source mark in turn. Sketch a chute and an arm that must both serve the same blue tray. Let AI challenge the extra mechanism. Trace how the support carries the load and mark where hands, cables and the moving jaw need space. Agree on a visible finish line before you know how well the arm performs.

Check [parts and facilities](Parts.md) and [assembly prerequisites](Setup.md#hardware-gates). Arrange printing and supervision early. Start with the fit coupon if you have access.

**Keep** a station sketch with the tray datum, both sources and a reason to keep or reject the chute. Carry the sketch straight into CAD.

[Next week](#week-04)

## Week 04

**Make a tray that goes back in place** · 8 h · [07 · 22](../Chapter07/Materials.pdf#page=22) · [07 · 36–39](../Chapter07/Materials.pdf#page=36) · [08 · 36–38](../Chapter08/Choices.pdf#page=36)

Own one small mechanical design. Give AI the measured tray outline, desk limits and cable clearance. Ask for two removable locator concepts. Pick the locating faces yourself. Dimension the critical gap in SOLIDWORKS and try a card or printed section before committing to the assembly. The [CAD workshop](../Chapter07/SolidWorks.pdf) is there if you need a particular operation.

Follow [setup](Setup.md) and [sheet 2](Lab.pdf#page=2) for the single follower. With the rig isolated, remove and reseat the tray five times. Change one dimension if a poor fit warrants it. Keep the first result.

**Keep** your locator drawing, largest shift and setup identity. That shift becomes a real term in the jaw error estimate.

[Review 2](Reviews.md#review-2) · [Next week](#week-05)

## Week 05

**Choose the point on the jaw** · 6 h · [09 · 31–35](../Chapter09/Models.pdf#page=31) · [09 · 44–46](../Chapter09/Models.pdf#page=44) · [10 · 16](../Chapter10/Energy.pdf#page=16) · [10 · 44–46](../Chapter10/Energy.pdf#page=44)

Mark the intended contact point on your sketch. Work through one transform by hand. Run [the two-wrist calculation](#a-point-can-agree-while-a-jaw-misses) with the same offset. Estimate shoulder moment from measured or explicitly assumed masses and distances. Let the result influence where you place the farther pad.

**Keep** a marked jaw point and one load estimate. Measure from this point again next week.

[Next week](#week-06)

## Week 06

**Separate a bad zero from a late observation** · 5 h · [11 · 17](../Chapter11/Identification.pdf#page=17) · [11 · 44–47](../Chapter11/Identification.pdf#page=44) · [12 · 45–48](../Chapter12/Estimation.pdf#page=45)

Approach one reference from opposite directions in the model or an approved session. Ask AI to predict what a constant zero error would do to both readings. Now shift a timestamp in a copy. Keep the two effects separate. Reserve a third pose. Record a predicted interval there before seeing the observation.

**Keep** one prediction for the third pose with a time reference. Keep the observation covered until week 7.

[Next week](#week-07)

## Week 07

**Decide whether the model earns a trial** · 6 h · [13 · 16](../Chapter13/Simulation.pdf#page=16) · [13 · 42–45](../Chapter13/Simulation.pdf#page=42) · [13 · 49–51](../Chapter13/Simulation.pdf#page=49)

Run the two seeds on [sheet 3](Lab.pdf#page=3). Check the contact point against the week 5 calculation. Reveal the third pose and compare the miss with the locator shift and observation uncertainty. If the interval fails, name one explanation the residual cannot distinguish. For more practice, revisit the [two layouts](../Chapter13/Simulation.pdf#page=26) after making your decision.

**Keep** the signed prediction beside the miss and one limit on what matching a pose proves. That limit is why we open a separate feedback loop.

[Review 3](Reviews.md#review-3) · [Next week](#week-08)

## Week 08

**See what the smart servo hides** · 6 h · [14 · 16](../Chapter14/Interfaces.pdf#page=16) · [14 · 45–48](../Chapter14/Interfaces.pdf#page=45) · [15 · 46–49](../Chapter15/Computation.pdf#page=46)

Leave the follower disconnected. Use [guide pages 3–5](../Workshop/Guide.pdf#page=3) and the [motor review](../Workshop/Reviews.md#review-4) for all bench work. Draw the two power paths and trace the release with power absent. Ask an assistant to label a sample interval and check which command it actually covers. Follow the commissioning sequence only with the local supervisor.

**Keep** one annotated timing and wiring diagram, with the stop path and first unresolved check. Use its time convention for scoring.

[Next week](#week-09)

## Week 09

**Freeze a controller before the second speed** · 6 h · [16 · 47–50](../Chapter16/Communication.pdf#page=47) · [17 · 16](../Chapter17/Feedback.pdf#page=16) · [17 · 50–53](../Chapter17/Feedback.pdf#page=50)

Remove one report from a copy of the trace. Show which feedback has become stale. Run [the motor model](#the-same-controller-a-weaker-motor-model) before tuning. Compute a duty update by hand. For the supervised comparison follow the guide in order. Establish the fixed-duty bias, tune at 20 rpm and freeze the gains before the 35 rpm test.

**Keep** the dated settings and a prediction at 35 rpm in the same trace. Score every attempt with these settings.

[Next week](#week-10)

## Week 10

**Judge the stop as well as the speed** · 8 h · [18 · 49–52](../Chapter18/Actuation.pdf#page=49) · [19 · 2](../Chapter19/Agency.pdf#page=2) · [19 · 48–50](../Chapter19/Agency.pdf#page=48)

Complete the [V1 comparison](../Workshop/Reviews.md#review-4) using [sheet 4](Lab.pdf#page=4). Retain all 18 planned starts, including aborted attempts or a documented hold at an unmet gate. Compare the encoder with synchronized film. Decide which controller you would keep. Explain what the result tells you about an arm joint whose internal loop you cannot inspect.

**Keep** one comparison table, the release witness and a rule for rejecting a smooth but incomplete pick. Take that rule back to the arm.

[Review 4](Reviews.md#review-4) · [Next week](#week-11)

## Week 11

**Find the first sign of an empty grasp** · 6 h · [20 · 36–39](../Chapter20/Failure.pdf#page=36) · [21 · 14](../Chapter21/Reliability.pdf#page=14) · [21 · 36–39](../Chapter21/Reliability.pdf#page=36)

Return to the same tray. Move it through the reseating variation measured in week 4, with energy isolated. Read the [camera instructions](Setup.md#camera-and-result). Compare a good scene and a shifted scene against your week 2 witness rule. Run `python -B SO101/rehearsal.py --ask` and inspect the first rejected observation. Hold back a different lighting condition for the final offline review.

**Keep** a marked image and one competing explanation for the miss. Decide what the next operator must see before approving a route.

[Next week](#week-12)

## Week 12

**Draw the boundary of a valid pick** · 5 h · [22 · 21](../Chapter22/Verification.pdf#page=21) · [22 · 36–39](../Chapter22/Verification.pdf#page=36) · [23 · 36–39](../Chapter23/Responsibility.pdf#page=36)

Freeze the nine windows and compare the two station proposals. Follow [route recording](Setup.md#record-a-route-locally) and the [operator contract](Setup.md#integration-contract-for-the-operator) for the physical route. Check [sheet 5](Lab.pdf#page=5) against the tray datum. Rehearse the four refusal cases with motion output disconnected. Ask who can reopen the test after a stop.

**Keep** one acceptance rule with the scene, two route identities, stop owner and first refusal. It becomes the assistant's brief.

[Review 5](Reviews.md#review-5) · [Next week](#week-13)

## Week 13

**Teach a reviewer when to hold** · 7 h · [24 · 35–39](../Chapter24/Intent.pdf#page=35) · [25 · 4](../Chapter25/Tools.pdf#page=4) · [25 · 38–41](../Chapter25/Tools.pdf#page=38) · [26 · 33–39](../Chapter26/Workflow.pdf#page=33)

Turn the week 12 rule into a small AI-assisted change. In a working copy of [the skill](pick-review/SKILL.md) and [the local adapter](adapter.py), require the review to say which independent observation is still missing. Keep the input schema and read-only permissions intact. For a red tray patch require continuous video of the cube fully inside after withdrawal. A covered reference requires a new registered image.

Show the assistant only the first example. Ask it to add a `missing_evidence` field to the result of `assess(data)`. Keep the existing verdict, origin and `motion_authorized` flag. Try [one denied and one permitted call](#a-single-pixel-and-a-second-permission). Freeze the change before you run the second example yourself.

    python -B SO101/adapter.py --case placed --allow
    python -B SO101/adapter.py --case covered --allow

CHECK_VIDEO should request a continuous view through the two-second dwell. HOLD on the covered reference should ask for a new registered image. Both results must leave `motion_authorized` false. Save one correction to the assistant's first attempt.

**Keep** the revised review tool with its two tests. Another person should be able to run it without your chat history.

[Next week](#week-14)

## Week 14

**Hand over the station** · 8 h · [27 · 33](../Chapter27/Capstone.pdf#page=33) · [27 · 37–43](../Chapter27/Capstone.pdf#page=37)

Give the next operator the [builder section](Handoff.md#released-to-the-builder), the revised tool and only the weekly entries that reveal no held-out answers. Keep the reviewer sheet and new lighting sample private until the predictions are recorded. For the supervised ten-trial series, use the exact scoring and stop conditions in Review 6. Separately check the sealed lighting change on saved images only. A new condition can invalidate a previous camera decision even when the mechanics stayed fixed.

Close with [the five-minute defense](../Chapter27/StudioReview.md). Return to the hinge prediction. Name one way the act of measuring changed what you thought you were measuring.

**Keep** the handoff itself, with the first failure and the next change you would pay for. No separate report.

[Review 6](Reviews.md#review-6) · [Course map](../README.md)

## Three experiments before buying parts

Run these from the extracted course root with Python 3.10 or later. The [exercise program](drills.py) reads course files locally and uses the standard library. All the numerical data in these comparisons are model or replay values.

### A point can agree while a jaw misses

```sh
python SO101/drills.py arm
python SO101/drills.py arm --offset-mm 0 0 0
python SO101/drills.py arm --offset-mm -20 0 0
```

Draw a short line from each model origin to the same local mark. The default run compares two solutions near (280, 50, 120) mm. Their origins differ by about 0.410 mm. Their marks at local (20, 0, 0) mm differ by about 24.703 mm. The origin-only run makes the two reported distances equal. Predict the third run before inspecting the result.

The exercise composes the frames from the base, then compares each cross-product Jacobian column with a numerical derivative of the original tip-first computation. The two routines share the same URDF. A reversed sign in that common description can survive the check. Keep a separate bench witness.

### The same controller, a weaker motor model

```sh
python SO101/drills.py motor
python SO101/drills.py motor --gain 0.30
```

The program independently reconstructs the 51 rows of [the original replay](../Workshop/synthetic.csv). Compare the baseline final MAE of 1.582 rpm with 3.139 rpm for the weaker slope of 0.28. There are twelve scored intervals. The first begins at 1.52 s. Try the intermediate slope after predicting which side of 3 rpm it falls on.

The [C++ version](../Workshop/replay.cpp) runs the actual controller header on a host. The Python version is a small model for this one plan. For the physical comparison use [Workshop review 4](../Workshop/Reviews.md#review-4), including the separate release witness and fixed, P and PI trials.

### A single pixel and a second permission

```sh
python SO101/drills.py vision --red 135
python SO101/drills.py vision --red 136
python SO101/adapter.py --case placed --trace
python SO101/adapter.py --case placed --allow --trace
```

At 135 votes the candidate is withheld. At 136 the same synthetic window suggests B, until the corner is obscured. The last two commands use a different, fixed A record. Compare HELD with the one assessment that returns CHECK_VIDEO. No command here connects to a motor. A physical approval requires a local operator.

## Further reading

The [board studio](../MotorBoard/README.md) is an optional follow-up to the motor comparison. Start it if your wiring or repair experience suggests a design change. The [arm manual](Arm.pdf) and [sources](Sources.md) are available for reference.

<details>
<summary>Full robotics lecture ranges and extra paper exercises</summary>

Each pause comes before the two worked slides. The lab page is optional practice. Use the full ranges when a derivation or example needs a second look.

| Chapter and case | New slides | Lab page | Pause | Keep |
|---|---:|---:|---:|---|
| [06 · The fixture and the arm](../Chapter06/README.md) | [34–43](../Chapter06/Structure.pdf#page=34) | [5](../Chapter06/Lab.pdf#page=5) | 41 | Compare bearing reactions and the bending moment at B. |
| [07 · A fit you can measure](../Chapter07/README.md) | [32–41](../Chapter07/Materials.pdf#page=32) | [5](../Chapter07/Lab.pdf#page=5) | 39 | Keep the coupon drawing and two extreme fit configurations. |
| [08 · Choosing a transmission](../Chapter08/README.md) | [31–40](../Chapter08/Choices.pdf#page=31) | [5](../Chapter08/Lab.pdf#page=5) | 38 | Mark the feasible ratio interval on the motor curve. |
| [09 · Where the jaws land](../Chapter09/README.md) | [31–48](../Chapter09/Models.pdf#page=31) | [5](../Chapter09/Lab.pdf#page=5) | 46 | Predict tip motion by hand. Check a real URDF column. |
| [10 · What the shoulder feels](../Chapter10/README.md) | [32–48](../Chapter10/Energy.pdf#page=32) | [5](../Chapter10/Lab.pdf#page=5) | 46 | Separate the hold moment from the inertia of a reversal. |
| [11 · What the data can identify](../Chapter11/README.md) | [33–49](../Chapter11/Identification.pdf#page=33) | [6](../Chapter11/Lab.pdf#page=6) | 47 | Predict the third pose without seeing the two approach errors. |
| [12 · The age of a pose](../Chapter12/README.md) | [34–50](../Chapter12/Estimation.pdf#page=34) | [6](../Chapter12/Lab.pdf#page=6) | 48 | Correct at exposure time and carry uncertainty to the present. |
| [13 · From a model to the table](../Chapter13/README.md) | [34–51](../Chapter13/Simulation.pdf#page=34) | [6](../Chapter13/Lab.pdf#page=6) | 49 | Compare two virtual marks and a held-out station. |
| [14 · Two meanings of drive](../Chapter14/README.md) | [34–50](../Chapter14/Interfaces.pdf#page=34) | [6](../Chapter14/Lab.pdf#page=6) | 48 | Name each zero, direction and unit on both power maps. |
| [15 · Forty milliseconds of work](../Chapter15/README.md) | [35–51](../Chapter15/Computation.pdf#page=35) | [6](../Chapter15/Lab.pdf#page=6) | 49 | Locate a late sample, then change the permit at the same tick. |
| [16 · A joint report in transit](../Chapter16/README.md) | [36–52](../Chapter16/Communication.pdf#page=36) | [6](../Chapter16/Lab.pdf#page=6) | 50 | Distinguish a recent reply from a fresh measurement. |
| [17 · A path and a feedback law](../Chapter17/README.md) | [38–55](../Chapter17/Feedback.pdf#page=38) | [6](../Chapter17/Lab.pdf#page=6) | 53 | Recompute four logged duties and challenge the plant model. |
| [18 · From current to shaft motion](../Chapter18/README.md) | [38–54](../Chapter18/Actuation.pdf#page=38) | [6](../Chapter18/Lab.pdf#page=6) | 52 | Decide between two encoder conventions using a continuous witness. |
| [19 · Who can stop the loop](../Chapter19/README.md) | [36–52](../Chapter19/Agency.pdf#page=36) | [6](../Chapter19/Lab.pdf#page=6) | 50 | Keep all 18 starts and explain the fate of an aborted run. |
| [20 · An empty grasp](../Chapter20/README.md) | [36–41](../Chapter20/Failure.pdf#page=36) | [6](../Chapter20/Lab.pdf#page=6) | 39 | Identify the last supported event before a missing cube. |
| [21 · After the tray is remounted](../Chapter21/README.md) | [36–41](../Chapter21/Reliability.pdf#page=36) | [6](../Chapter21/Lab.pdf#page=6) | 39 | Separate remounting error from repeated landing scatter. |
| [22 · A witness for delivery](../Chapter22/README.md) | [36–41](../Chapter22/Verification.pdf#page=36) | [6](../Chapter22/Lab.pdf#page=6) | 39 | Check the whole footprint and the time after withdrawal. |
| [23 · After a stop](../Chapter23/README.md) | [36–41](../Chapter23/Responsibility.pdf#page=36) | [6](../Chapter23/Lab.pdf#page=6) | 39 | Review support, isolation and the authority for a fresh start. |
| [24 · A brief for one pick](../Chapter24/README.md) | [35–43](../Chapter24/Intent.pdf#page=35) | [6](../Chapter24/Lab.pdf#page=6) | 41 | Write an observable delivery claim that survives a substitute cube. |
| [25 · Nine windows in a photograph](../Chapter25/README.md) | [35–43](../Chapter25/Tools.pdf#page=35) | [6](../Chapter25/Lab.pdf#page=6) | 41 | Reconstruct the 136th vote and cover a corner. |
| [26 · Permission for one record](../Chapter26/README.md) | [33–41](../Chapter26/Workflow.pdf#page=33) | [6](../Chapter26/Lab.pdf#page=6) | 39 | Trace one permitted call between two withheld records. |
| [27 · The next operator](../Chapter27/README.md) | [37–45](../Chapter27/Capstone.pdf#page=37) | [7](../Chapter27/Lab.pdf#page=7) | 43 | Keep the wrong decision in a ten-trial series. |

</details>
