# Review · Identification and Observability

Read this after the second installation. All records are constructed for this exercise. No hardware was instrumented.

## Page 1 · A second line

The old detector recorded a downward crossing. A stationary arm and an arm that rose past the top of the frame could both leave the same blank space in the log. I would draw the upper line first. Mara can use the sign of a displacement even if we still disagree about friction.

At B, d = K + 75 − 3r. Use lengths in mm. The pin holds through equality at |d| = 3 by convention. The positive direction takes the right end down.

| Proposal | d at r = 35 | At 35.5 | At 36 | Lower line | Upper line |
|---|---:|---:|---:|---|---|
| P | 0 | −1.5 | −3 | Clear | Clear |
| Q | −4 | −5.5 | −7 | Clear | Crossed |

P is just at its limit at 36 mm. A nudge, a tilted start or an error in the assumed limit matters there. A clear upper crossing challenges P. A clear view through the deadline with no crossing challenges Q. A lower crossing challenges both. If a finger hides the mark, label the observation unknown. A repeat of the same release can expose sensitivity to the start.

For Q on ascent the sliding resistance adds a positive moment. The magnitude of the upward acceleration near level is 9.81(|d| − c)/J in SI units, with c = 1 mm and J = 6000 + 75² + 3r² in mm² before conversion. The 100 mm mark reaches the line at an angle of magnitude asin(3.5/100) radians. Starting at rest gives t ≈ √(2 asin(0.035) J / (9.81 (|d| − c))). The predictions for the three radii are about 191, 156 and 136 ms. A 0.30 s view gives room to see the event under these assumptions. It cannot establish what a hidden mark did.

### What a timing experiment identifies

On the short, downward sliding branch, the torque term is proportional to K − c − z. Here z = 3r − x, with x the forward coin radius. Take (K,c) = (30,2) or (31,3) mm, the same J₀ and a release that starts both sliding down. Both yield 28 − z. In the full equation a common increment δ changes the numerator by δ(cos s − 1). The ambiguity is exact for the short-angle equation. A tiny signal left by the full equation could be buried by placement error. Ascent brings in K + c, provided the same friction law holds in both directions.

Changing inertia at fixed z helps with a different ambiguity. For B30 and H55, z = 15 mm. Use R = x² + 3r². The values are 0.008325 and 0.031575 m². If A is the initial angular acceleration then

$$
A_B(J_0+R_B)=A_H(J_0+R_H)=9.81(K-c-z).
$$

Solving with the illustrative accelerations 6.27454 and 2.92668 rad/s² gives J₀ ≈ 0.012 m² and K − c ≈ 0.028 m. These accelerations came from the model. The frame brackets do not have that precision. If the acceleration difference nearly vanishes, dividing by it makes the inferred inertia fragile.

A defensible alternative is to photograph the centre and repeat C45 if the upper line would fall behind a stop. Explain how well the photo must resolve the half-millimetre objection. A sharper view of a hidden upper line would still be useless.

## Page 2 · A decay with two clocks

A constant error of 0.12° fails the RMS rule while staying inside the peak limit. A single 0.20° miss in twelve otherwise exact samples passes the RMS rule and fails the peak limit. Both limits protect a different part of the promise.

For static gain, the two sums are Σxy = 13.23 and Σx² = 20. Thus g = 0.6615, dimensionless. At 100 ms the prediction is zero and the residual is +0.90°. No finite gain on the present zero input can account for that tail.

The first four increments are 0.96, 0.48, 0.24 and 0.12 degrees. At fixed x, subtract two successive updates. The input term cancels, so the increment ratio equals the retained fraction. With m = 0.50 the first row gives g = 0.96 / ((1 − 0.50) × 2) = 0.96. The first return to zero gives 0.50 × 1.80 = 0.90°.

| Clock | Retained fraction | Implied constant |
|---|---|---|
| Display interval | a = exp(−Δ/τL) | 20 ms / ln 2 ≈ 28.85 ms |
| Acquisition window | h = exp(−Tₐ/τH) | 8 μs / ln 2 ≈ 11.54 μs |

Both start at zero. On a self row the same previous prediction and input give the same next prediction. By induction the two records coincide for every single-channel input at these timings. Even an elaborate sweep cannot separate them here. The experiment identifies a discrete decay factor. It leaves the clock open.

Double just Δ and the lag retains 0.25 while the history model still retains 0.50. Doubling just Tₐ gives the opposite result. Double both and the self traces coincide again. These are conditional forecasts. A real converter may reset between reads or change its acquisition schedule.

For a noisy fit at fixed m, simulate at gains zero and one. Call the first trace B and the difference A. The recursion is affine in g, so the least-squares gain is ΣA(y − B)/ΣA². With a zero denominator, that experiment contains no information about gain. The script searches the stated grid of fractions and retains the minimum sum of squares. The grid spacing is a numerical choice.

## Page 3 · The fourth reading

At 60 and 80 ms the static model predicts 1.323° twice. The lag keeps approaching 1.92° and gives 1.68°, 1.80°. The history model adds half the preload to 0.96° and gives 2.46°, −0.54°. The recorder reports 2.47°, −0.55°. The input was held fixed throughout. An alarm triggered by a change of displayed sign would fire. Even an accurate position crossing would leave the question of a velocity reversal open.

| ms | Prior | Lag residual (°) | History residual (°) |
|---:|---:|---:|---:|
| 20 | self | 0 | 0 |
| 40 | self | 0 | 0 |
| 60 | +3 | +0.79000 | +0.01 |
| 80 | −3 | −2.35000 | −0.01 |
| 100 | +3 | +0.60000 | 0 |
| 120 | −3 | −2.42000 | +0.01 |
| 140 | +3 | +0.54500 | −0.01 |
| 160 | −3 | −1.97250 | 0 |
| 180 | +3 | +1.26375 | 0 |
| 200 | −3 | −1.128125 | +0.01 |
| 220 | self | −0.5790625 | −0.01 |
| 240 | self | −0.28453125 | 0 |

From 60 to 200 ms every positive preload leaves the lag prediction too low. Each negative one leaves it too high. At 220 and 240 ms the history model carries −2.46° through two halvings. Using −2.45° from the observed display would silently change the predictor. See slides 21–22 for both plots.

| Prior, four rows each | Static mean (°) | Lag mean (°) | History mean (°) |
|---|---:|---:|---:|
| self | −0.52525 | −0.21590 | −0.00250 |
| +3 | +1.40925 | +0.79969 | 0 |
| −3 | −1.58825 | −1.96766 | +0.00250 |

The groups are small and ordered. A software error alternating with row parity could masquerade as preload. Hold x fixed and randomize the preload sequence, including repeated signs. Log the order independently. A parity error should still alternate after two equal preloads. A dependence on the starting voltage should follow the voltage. Then vary the acquisition window to probe the mechanism.

| Candidate | Fit RMSE (°) | Selection RMSE (°) | Selection peak (°) |
|---|---:|---:|---:|
| Static | 0.49922 | 1.31727 | 1.87300 |
| Lag | 0 | 1.28572 | 2.42000 |
| History | 0 | 0.00707 | 0.01000 |

## Page 4 · Reserved result

I would sign the history equation with dimensionless g = 0.96 and h = 0.50, zero initial state, 20 ms holds and 8 μs acquisitions. I will withdraw the claim that this calibration transfers to B if either RMSE exceeds 0.10° or peak error exceeds 0.15°. I would still want an independent check of the physical angle after a pass.

**Installation B fails both limits.** With all twelve predictions frozen the RMSE is **0.16985°** and the peak is **0.29520°** at 80 and 160 ms. At 80 ms the recorded value is −0.8352° against a prediction of 0.48 × 2 − 1.5 = −0.54°, so e = −0.2952°. At 160 ms the signs reverse. A single constant offset would have trouble producing both misses.

On a numeric preload row the sensitivity to h is p − gx. Its magnitude is 4.92° on each large miss. A change of 0.06 in retained fraction would account for 0.2952°. An error in preload scaling is also plausible. Try a fresh calibration with x = 0 and both preloads, then independent nonzero x with p = 0. A change in h alters both slopes if g stays fixed. A change in preload scaling alone leaves the p = 0 slope alone. Test a resulting repair on another untouched installation.

**How the exercise was made.** The generator keeps g = 0.96 and changes h from 0.50 on A to 0.56 on B. It feeds the exact internal value back on self rows. For display only, add the following perturbations in hundredths of a degree, then round to four decimal places. Fit has no perturbations. This explanation comes from knowing the generator. The residual plot alone could not establish it.

- Selection uses 0, 0, 1, −1, 0, 1, −1, 0, 0, 1, −1, 0.
- B uses 0, 1, −1, 0, 1, 0, −1, 0, 1, −1, 0, 0.

For the proposed inverse, y = 0.48x + 0.50p. Both (2, 0) and (0, 1.92) in degrees give 0.96°. With exact p, g and h the inverse amplifies a 0.15° display error to 0.15/0.48 = 0.3125°. The forward acceptance limits never promised a usable reconstruction.

## Page 5 · A note for Chapter 12

Two exact angle readings under constant velocity give rows [1, 0] and [1, Δ]. Their determinant is Δ. For Δ ≠ 0 recover s₀ = y₀ and v₀ = (y₁ − y₀)/Δ. With unknown constant offset the rows become [1, kΔ, 1]. The change [1, 0, −1]ᵀ is invisible at every k. An independently verified level pose would fix a constant offset. A constant offset cancels in the velocity calculation. Drift would need its own bound.

The secant is an average velocity. At elapsed time t the speed of change of angle can differ from the initial velocity by at most At. Integrating and dividing by Δ gives AΔ/2. Opposite endpoint errors contribute 2ε/Δ. At 20 ms this totals 10 + 1 = 11°/s. An estimate of +4°/s admits [−7, +15]°/s. I would withhold direction. Shortening the interval makes the reading-error term worse.

| Proposed worst-case contribution | Angle |
|---|---:|
| Reference | 0.06° |
| Mount alignment | 0.04° |
| Reconstruction at sample | 0.05° |
| Age of displayed value | 0.10° |
| Total | 0.25° |

With other inverse terms exact, a 0.05° reconstruction allowance leaves 0.48 × 0.05 = 0.024° for display error. Keep the terms separate when testing. An end-to-end residual may already contain some of them.

> I can recover changes of angle while the zero stays fixed. Absolute angle needs a level reference. Withhold a direction whenever the velocity interval includes zero. At 20°/s the held value can be at most 5 ms old. With up to 1 ms for delivery, a 4 ms maximum gap requires at least 250 Hz for uniform sampling without drops. Recheck the channel history at that schedule. The 50 Hz records supported diagnosis. The calibration from A failed on B, and none of the new allowances has been demonstrated.

## Marking guide

| Page | Points | Evidence |
|---|---:|---|
| 1 | 8 | Placement intervals and boundary (3), two event interpretations (3), equivalent descent parameters (2) |
| 2 | 8 | Two acceptance limits (2), gains and time constants with units (4), reason for equivalence (2) |
| 3 | 8 | Forecasts before reveal (2), two residual views (4), rival explanation and distinguishing test (2) |
| 4 | 8 | Signed choice (2), untouched score and manual check (3), new experiment (1), inverse ambiguity and bound (2) |
| 5 | 8 | Observable pair and invisible shift (3), velocity bound (2), age budget and handoff (3) |

A student who declines to certify the recorder can earn full credit. Keep the numerical selection and transfer test in the record even if the best engineering decision is to use the optical lines for now.
