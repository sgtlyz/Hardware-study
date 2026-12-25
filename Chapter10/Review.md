# Worked review · The pencil at the corner

Read after reserving a setting and writing a prediction. The numerical exercise uses invented records. Your own recording may support a different conclusion.

## 1 · What the camera saw

I start with the event labels because they limit what I can ask the equations to explain. For each hit the shortest possible duration runs from the latest release to the earliest crossing. Reverse those choices for the longest duration.

| Record | Frame evidence at 60 fps | Consequence |
|---|---|---|
| B30 | Release 0–1, crossing 6–7 | 5/60 to 7/60 s, or 83.33–116.67 ms |
| H55 | Release 0–1, crossing 9–10 | 8/60 to 10/60 s, or 133.33–166.67 ms |
| B35 | Clear through frame 16 | A downward crossing, if one occurs, takes more than 250 ms |
| B25 | Obstructed | No usable bound |

The clear record assumes I could detect a crossing throughout that interval. A quick excursion between sampled frames or an occlusion would weaken that statement. In a real clip I would look for the stop, camera motion and the first visible gap under the releasing finger.

P at B35 has d = 0 and can stay still. Q has d = −4 mm, beyond the negative static limit of −3 mm. It rises. The lower line alone makes both predictions compatible with the clear record. I would add a second line above level or retain the sign of the motion already visible in the clip.

## 2 · One torque, two inertias

At rest and level, gravity demands a resisting moment of magnitude mg|d|. For |d| ≤ f our joint model supplies it. During a free descent, friction points up and I times the angular acceleration is mg(d cos s − c). During an imposed return it points down. Add the drive torque to mg(d cos s + c) on that moving branch. A change of sign at zero speed requires a new check of the resting condition.

For P the two starting arms are both d = 0.015 m, greater than f = 0.003 m. At B30 the inertia per unit coin mass in mm² is 12000 + 75² + 3(30²) = 20325. Multiplication by 10⁻⁶ gives 0.020325 m². The initial downward acceleration just after breakaway is 9.81(0.015 − 0.002) / 0.020325 = 6.275 rad/s². With a = arcsin(0.035) ≈ 0.035007 rad, the hand estimate is √(2a/6.275) ≈ 0.1056 s.

| P at the line | B30 | H55 |
|---|---:|---:|
| d (m) | 0.015 | 0.015 |
| J (m²) | 0.020325 | 0.043575 |
| I (kg m²) | 0.0000508125 | 0.0001089375 |
| Initial acceleration (rad/s²) | 6.275 | 2.927 |
| Time from the cosine model (ms) | 105.64 | 154.67 |
| Arrival energy (µJ) | 11.159 | 11.159 |
| Angular speed (rad/s) | 0.663 | 0.453 |

Both forecasts are inside their respective brackets. Gravity supplies the same energy over the same angle. Dry friction takes the same amount from each. The arm with greater inertia must then be slower because its kinetic energy is Iv²/2. A viscous loss would depend on the speed history. So would a finger dragging on the arm.

For the virtual quarter turn, substitute π/2 into mg(d sin a − ca). The result is 290.83 µJ. Holding gravity torque constant instead gives mg(d − c)a = 500.81 µJ. The relative error is (500.81 − 290.83)/290.83 ≈ 72.2%. The corresponding time estimate is 0.7076 s against an integrated 0.7465 s, about 5.2% low. Time accumulates over the whole path. The largest torque error comes late, after the arm has already covered most of the angle. I would reject the shortcut for sizing an arrest even if the estimated duration were acceptable.

## 3 · Work over a complete cycle

I include the gravitational potential in the mechanical energy. The drive is the external work source. Losses are positive quantities removed from this mechanical account. For an absorbing catch, all numbers below are in µJ.

| Stage | ΔT | ΔU | Drive work | Loss |
|---|---:|---:|---:|---:|
| Free descent | +11.159 | −12.876 | 0 | 1.717 |
| Arrest | −11.159 | 0 | 0 | 11.159 |
| Lift | 0 | +12.876 | +14.593 | 1.717 |
| Entire cycle | 0 | 0 | +14.593 | 14.593 |

The last column includes heat, deformation or sound that the return mechanism cannot reclaim. Energy remains conserved for the larger system. The experiment has supplied no evidence about where the split between those channels lies.

The lift needs 14.5927 µJ at the shaft regardless of who provides it. Returning half the arrival energy supplies 5.5793 µJ from storage, leaving 9.0135 µJ of fresh work. Perfect recovery leaves 3.4342 µJ for sliding in both directions. A colleague who obtains zero has probably integrated the friction torque without reversing its sign, or forgotten to empty the store. A drive can also consume energy while holding a stationary angle. This calculation gives no estimate of that cost.

### The prescribed reversal

The speed magnitudes match, so each layout has zero change in kinetic energy. B30 starts and finishes at 9.146 µJ. H55 starts and finishes at 19.609 µJ. The angular velocity change is −1.2 rad/s in 0.20 s. Integrating net torque gives the change of angular momentum. The mean net torque is therefore −6I, or −0.305 mN·m for B30 and −0.654 mN·m for H55.

I would take B30 into the next reversal test. At matched balance, the compact layout needs less mean net torque to reverse on that schedule. I would measure the time history of torque at the fixture interface during a prescribed reversal, including peaks and the instant at which sliding restarts. Comfort still needs separate evidence. For a shaft that must ride through brief torque disturbances, I might choose H55 instead. I would compare speed ripple under the same disturbance impulse.

## 4 · The test I would spend

I would reserve C45 under the nominal geometry. The prediction on H50 differs by only about one eighth of a frame. At C45 the nominal difference is nearly four frames. A candidate fails if its predicted crossing lies outside the measured time interval, conditional on the stated geometry, initial state and observation model.

| Setting | P time | Q time | Gap at 60 fps | Smaller margin d − f |
|---|---:|---:|---:|---:|
| H50 | 103.47 ms | 101.38 ms | 0.13 frame | 23 mm |
| C45 | 199.70 ms | 265.72 ms | 3.96 frames | 0.5 mm |

The Q crossing on C45 depends on a small breakaway margin. That is an objection I would want from the builder before I commit.

### Reserved record

C45 crosses between frames 12 and 13, with release in 0–1. The allowed interval is 183.33–216.67 ms. P is inside. Q fails at the printed centre. H50 gives 83.33–116.67 ms, admitting both. An assistant who reports that P has now been identified has skipped a test of the experimental assumptions.

### Measured centre or printed tick

Allow placement error only on this C visit. Use Q and recompute the moment and the inertia each time.

| Actual r (mm) | d (mm) | J (mm²) | Predicted outcome |
|---:|---:|---:|---|
| 44.5 | 5.0 | 24597 | Down, about 209.50 ms |
| 45.0 | 3.5 | 24731.25 | Down, about 265.72 ms |
| 45.5 | 2.0 | 24867 | Hold |

At 44.5 mm the Q prediction fits. The record challenges Q **with the packet exactly at 45 mm**. It cannot eliminate Q under this placement uncertainty. P also depends on the placement. At the same three settings its approximate times are 176.6, 199.7 and 234.7 ms. If a calibrated photograph established 44.5 mm, the preferred model for this observation would change.

H50 presents the opposite problem. A half millimetre shift still leaves at least 21.5 mm of breakaway margin in Q, but the nominal separation was already too small. I would first repeat C45 with a ruler visible next to a clearly marked centre and pin. If I cannot resolve that placement, I would try B35 with an upper line and record the sign as well. That proposal still requires checking the centre.

### Note for Chapter 11

Keep P = (30, 3, 2, 12000) and Q = (26, 3, 1, 6000) in the order K, f, c, J₀, in mm and mm². Keep the raw brackets and source, release state near (0 rad, 0 rad/s), fixed-axis assumption, input torque zero on descent, nominal and actual centres, and the placement objection. Keep the return work calculation separate from observed motion. Use a fresh installation to test a revision. A reused C45 record can explain the revision but cannot independently validate it.

## Marking guide

| Page | Points | What earns credit |
|---|---:|---|
| 1 | 8 | Event brackets (4), distinction between clear and obscured (2), source and setup record (2) |
| 2 | 10 | Torque signs and resting branch (3), units and timing (3), energy and speed (2), wide-angle critique (2) |
| 3 | 10 | Three stages and cycle (4), storage boundary (2), reversal calculation (2), decision tied to a task (2) |
| 4 | 12 | Rival models and committed prediction (3), rejection rule and independent check (3), placement calculation (4), new observable and handoff (2) |

A complete paper study earns full credit. On a real rig, a documented obstruction and a defensible repeat plan can be more useful than a time assigned to an unseen crossing.
