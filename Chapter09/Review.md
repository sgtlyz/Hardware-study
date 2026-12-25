# Worked review · A balance that resists a change of mind

Open this after you have written the predictions on Lab page 3. All observations below come from constructed examples. The model parameters illustrate possibilities. None were measured on a physical build.

## 1 · The cut

I would draw the strip and packets together to predict an initial tip. The pin acts through two force components and a resisting couple. Positive rotation raises the right end. The stack produces a positive moment. The single coin and a right-heavy blank produce negative moments. About a fixed O the pin force has zero arm. A couple survives a shift of origin.

For the torn tab I would draw the packet by itself. The tape must transmit the force that accelerates the packet and may also transmit a couple. Those interactions were internal to the first drawing. Even an excellent prediction of the initial direction gives me no adhesive strength.

Dividing the gravitational moment by one coin's weight gives 3r − x − K in mm. K is the clockwise moment of the blank and fixed tape divided by that same weight. For balance at B and H, 3r = x + K. Subtraction removes K if the blank and support are unchanged. The ideal radii differ by 25 mm. This experiment cannot recover the weight scale we divided out.

B30 and H55 both give z = 15 mm. For K = 30 and f = 3, the imbalance is −15 mm, below −3. Both predictions are down. I need rotational inertia and a model of resisting torque in motion to say how soon the line is crossed.

## 2 · A bracket from the demo

| Setting | Out / back | z (mm) | Consequence |
|---|---|---:|---|
| B30 | DDD / DDD | 15 | K > 15 + f |
| B35 | DSS / SSU | 30 | Unresolved |
| B40 | UUU / UUU | 45 | K < 45 − f |
| H55 | DDD / DDD | 15 | Repeats the lower bound |
| H60 | SSS / USS | 30 | Unresolved |
| H65 | UUU / UUU | 45 | Repeats the upper bound |

The feasible region has corners at (15,0), (45,0), (30,15) in (K,f) coordinates. Exclude the three vertices and the two sloping sides. Keep the interior of the base. At f = 3 we have 18 < K < 42 mm. Both 24 and 36 work. The additional clear rows in the full demo are weaker constraints.

The fixed marks work if the single coin always stays at B. At B40 both rules predict up. At H40 the marks predict up while the torque model gives 120 − 150 − 30 = −60 mm and predicts down. There is no H40 visit in the demo. H55 makes the same distinction, with a predicted −15 mm and two recorded down visits. A technician building a permanent display with one payload position might reasonably prefer the marks.

The unanimous filter loses information. At B35 a deterministic model cannot produce both D and U on identical releases. Keep those letters as a reason to inspect the rig. I would record the initial tilt and the contact mark on each repeat before treating erratic starts as random noise.

## 3 · The spare strip

B35 and H60 give z = 30 and point down. B45 and H70 give z = 60 and point up. Therefore 30 + f < K < 60 − f. At f = 3, both 39 and 52 lie inside (33,57) mm. B40 and H65 have z = 45. Their mixed visits do not supply a clean constraint.

Here is the prediction sheet I would sign before opening C. All entries use f = 3 mm. One clear direction against a candidate rejects that candidate under our release assumptions. Any S or mixed visit leaves the pooled setting unresolved.

| C radius (mm) | z (mm) | K = 39 | K = 52 |
|---:|---:|---|---|
| 20 through 45, step 5 | −52.5 through 22.5 | D | D |
| 50 | 37.5 | Hold | D |
| 55 | 52.5 | U | Hold |
| 60 through 80, step 5 | 67.5 through 127.5 | U | U |

At C50 the first residual is −1.5 mm, inside the hold region. The second is −14.5 mm, so I would try this setting first. A clean down would eliminate the first candidate. If holding is hard to distinguish from a slow drift, the complementary trial at C55 gives the other candidate a chance to fail on a clear up. A clean up at C50 would challenge both.

### Open the reserved rows

| C radius (mm) | Out / back | Decision |
|---:|---|---|
| 45 | DDD / missing | Both predict down |
| 50 | DDD / DDD | Reject 39 |
| 55 | SSS / USS | Unresolved, keep the lone U visible |
| 60 | UUU / UUU | Both predict up |

C50 tightens the lower bound to K > 40.5 mm. C60 gives K < 64.5 mm, weaker than the training bound. The revised interval is (40.5,57) mm. Values 45 and 52 both survive. This does not establish a 3 mm friction threshold. In fact 39 would predict down at C50 if f were zero. The failed object was the pair (39,3).

An assistant that rewrites S as a measured stop would count C55 as confirmation of the second model. I would ask for the original strings and a replay with all ambiguous settings unscored. An assistant that reads C before proposing its candidates has spent the independent trial. I would retain that analysis as exploratory work and reserve another setup.

If the pivot has moved 2 mm left, a strip weighing as much as one coin has an extra apparent 10 mm of imbalance. One stationary photograph with a ruler can be worth more than another hundred direction labels at that support. I would also accept a proposal to challenge the packet ratio by weighing the taped packets independently, if a scale is already available.

## 4 · The time record

For B30 and H55, J equals 20,325 and 43,575 mm² respectively under the stated illustration. The common gravity term alone cannot justify a common net torque. Assume equal sliding resistance, no initial push, an effectively rigid beam, a stationary axis and little change in net torque before the mark.

Starting at rest, angle travelled is approximately half the initial acceleration magnitude times elapsed time squared. With equal nonzero net torque, the time ratio is √(43,575 / 20,325) = 1.4642. A predictor using only z gives 1. A precise 1.4642 is unwarranted on a different strip. In the limit of a very large fixed inertia, even the second predictor approaches 1.

| Synthetic run | Release frames | Crossing frames | Elapsed seconds at 60 fps |
|---|---|---|---|
| B30 | 0–1 | 6–7 | 0.0833 to 0.1167 |
| H55 | 0–1 | 9–10 | 0.1333 to 0.1667 |

The conservative ratio interval is [8/7, 10/5], about [1.143, 2]. It excludes 1 and includes 1.4642 under these timing assumptions. If B crossed between frames 7 and 8 instead, the lower ratio bound would fall to 1. I would keep both forecasts in play. A missing crossing or an obscured release is a reason to leave the comparison open.

### Recommendation for Mara

I would keep the counterweight for a task with long pauses at one mark. I would postpone the choice for sketching. During a correction Mara has to stop and restart the moving mass. I would next drive a dummy fixture through the same short reversal with two counterweight layouts at equal static balance and measure the torque needed to follow the motion. A repeatable excess beyond a limit agreed with the designer would make me reconsider the tail. A free drop cannot establish comfort or acceptable reversal effort.

### Handoff to Chapter 10

Keep the arm angle from level and angular velocity as the initial state, approximately (0 rad, 0 rad/s) for these releases. Save x and r, the packet ratio, support location, angle limits, raw time brackets, observation units, source and the two forecasts. Carry the interval for K conditional on f with its setup name. Keep J₀, sliding resistance, damping and the release impulse open. For energy in joules, convert mm to metres and mm² to m² and restore the mass scale. A new mounting needs a new record.

## Marking guide

| Lab page | Points | Evidence |
|---|---:|---|
| 1 | 8 | Two useful cuts (3), moment and cancellation arguments (3), two signs and a missing quantity (2) |
| 2 | 10 | Raw strings and evidence (3), strict region and two candidates (4), intervention and scope of the shortcut (3) |
| 3 | 12 | Training bounds (3), saved competing predictions (3), independent hand check and objection (2), honest verdict and revision (4) |
| 4 | 10 | Two forecasts and assumptions (3), interval or documented reason to withhold it (3), decision, reversal test and reproducible handoff (4) |

A labelled paper study can earn full credit. For a real log that rules out the whole model, show the contradiction, keep the failed rows and specify a new test. Never manufacture a second candidate or a missing time.
