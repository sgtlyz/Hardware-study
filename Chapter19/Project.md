# Studio IV review · A second lift

**[Primary build · Close the loop on a separate motor](../SO101/Reviews.md#review-4).** Submit this review for the SO-101 course. Use the worked case below to rehearse the argument or as the original independent exercise. [Previous motion bench route](../Workshop/Reviews.md#review-4).

The mug is still above the shelf when Mara presses pause. She feels the help fade. Then it comes back. The person who wrote the controller has a clean test report and can reproduce every one of its numbers.

You have one review meeting. Bring a recommendation for the next **simulated** trial and a short explanation Mara could challenge. Allow 60–120 minutes. Submit two pages and your dated prediction. The paper route carries full credit. Leave the [incident record](Incident.md) closed until you have made the prediction below.

## Page 1 · Follow one correction all the way around

Sketch the system and annotate one trip around it. Give the gate one local opportunity to decide every 20 ms. A remote worker receives a reading and proposes a correction for the next opportunity. It keeps working even while permission is withdrawn.

| Bring forward | Show on your drawing or in its margins |
|---|---|
| [14 · Abstraction and Decomposition](../Chapter14/README.md) | Specify units, source tick, configuration and who may write. Give an example of a valid number that belongs to the wrong situation. |
| [15 · Computation in the Physical World](../Chapter15/README.md) | Place the local event handler, worker, deadline check and output observer. Mark what must remain possible when the laptop goes quiet. |
| [16 · Communication and Timing](../Chapter16/README.md) | Label release, arrival and decision times. Explain what the fixed 20 ms delay hides about polling and the earlier communications budget. |
| [17 · Feedback and Control](../Chapter17/README.md) | Trace how a rejected proposal changes the next angle and eventually an incoming proposal. Identify the first different sample and the first different arrival. |
| [18 · Actuation and Physical Interaction](../Chapter18/README.md) | Calculate delivered effort and mark the missing fixture. Identify what carries the difference, or show the resulting motion. |
| [19 · Human–Machine Agency](README.md) | Give Mara's pause priority over simultaneous resume. Specify what can reopen the gate, which sample qualifies and how she can contest a second lift. |

Use *hold*, no bias, load 10 mN m, half-time 50 ms. At tick 4, angle is 1.25 mrad, assistance is 10 mN m and a local pause arrives. No later press or packet loss occurs. Compare Tap and Fresh. Predict the two requests at 5 before reading the rows below. Use [lab page 2](Lab.pdf) or the [offline bench](Bench.html).

| Reference record | Fresh | Tap |
|---|---:|---:|
| Request at 80 ms, mN m | 0 | 0 |
| Delivered at 100 ms, mN m | 7.57858 | 7.57858 |
| Request at 100 ms, mN m | 0 | 10 |
| Delivered at 120 ms, mN m | 5.74349 | 8.16491 |
| Angle at 120 ms, mrad | 1.71479 | 1.58813 |
| Delivered at 180 ms, mN m | 2.5000 | 10.7792 |
| Mean absolute angle, mrad | 5.7223 | 1.2463 |
| Final angle, mrad | 13.6860 | 1.4399 |

Check one row by hand. At the start of interval 5 the arriving reply still says 10. If it is refused, multiply the starting torque by 0.757858 for its endpoint and by 0.873342 for its average. For any other request u, apply those factors to the difference from u, then add u back. The angle change is 0.1 times the difference between load and average effort.

For an executable copy, run `python agency.py --policy fresh --trace` in this folder, find *hold* and repeat with `--policy tap`. The first four samples stay at 1.25. The source tick is always one less than the arrival tick. A proposal of 11.01327 reaches both gates at 120 ms. Explain why the two replies will differ at 140 ms.

### Sign before you read the incident

The demonstration uses Fresh. The builder now wants to restart the **local gate process** between ticks 5 and 6 while the worker, drive, observer and clock continue. The documented behavior still promises that pause persists until a new local grant. The implementation of recovery is unknown.

Write the required gate decision and request at tick 6. Give the expected torque and angle at tick 7 if the promise holds. Then name a possible fault, predict the earliest record it would change and describe one observation that would distinguish it from ordinary actuator lag. Date this sheet. Only now open [Incident.md](Incident.md). If you have seen it already, pick a different restart tick and make the prediction before calculating it.

## Page 2 · Decide what may continue

Keep the first recommendation visible. Append a short revision in three parts.

1. **Authority.** Locate the first disagreement between promise and record. Give two possible explanations that fit the information available at that moment. Ask for a discriminating observation before reading the service note. A single observed violation is enough to reject a universal claim. It rarely identifies the cause.
2. **Physical response.** Compute one interval under the unexpected request. Compare the cost of enforcing the original pause with the loss of support and the possibility of a second lift. State what the shelf can carry before contact. Give Mara one sentence about the incident and an action she can take if she disagrees with the machine.
3. **Next trial.** Choose what to retain, what to change and what to withhold from further use. Amend one sentence of the [builder's instructions](Brief.md). Specify an injected event, held conditions, observable and rejection threshold for Chapter 20. Include a case that checks the return of service. An implementation that disables every future write is easy to mistake for a successful repair.

## Mark the review out of 20

Award one point per item in the right column. Evidence can be handwritten. Keep the chapter mark out of 40 separate.

| Area | Four pieces of evidence |
|---|---|
| Interface | Units and provenance · sole writer · local arbitration order · effect of losing the worker |
| Closed loop | One correct interval · delayed consequence · separate command and output · limits of the simplified timing model |
| Prediction | Signed decision · expected torque and angle · fault prediction · observation separating lag from a write |
| Diagnosis | First discrepancy · two plausible causes · discriminating record · corrected claim with assumptions |
| Recommendation | Account of load and authority · cost of the chosen policy · revised instruction · measured rejection test and service check |

### A check on the ordinary run

Sample 5 is shared because the first disagreement is the decision at 5. Sample 6 already differs. Fresh sends about 13.7183 mN m and Tap sends 12.7050. Those replies arrive at 7. A proposal can grow while applied assistance shrinks.

This model reserves a local slot, treats a complete remote calculation as a single tick, drops missing packets and keeps a fixed geometry. It establishes neither a scheduling guarantee on hardware nor continuous support. The earlier 10 ms communications budget concerned the trip in both directions within a larger schedule. A fixed 20 ms sample-to-reply assumption cannot certify that budget.

**For the next studio**, keep the original event log, both predictions, the first failing line and your proposed test. A fresh reviewer should be able to reproduce the disagreement without inheriting your diagnosis.

[Chapter 19](README.md) · [Course map](../README.md)
