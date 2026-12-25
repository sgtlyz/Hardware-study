# Review · Estimation and Prediction

Read after signing the comparison and scoring the second stroke. The records are deliberately constructed. They show what can happen under particular assumptions. They tell us little about how often it happens.

## Page 1 · Which reading was available?

| Decision q (ms) | Newest stamp (ms) | Age (ms) | Target (ms) | Hold forecast (°) |
|---:|---:|---:|---:|---:|
| 13 | 8 | 5 | 20 | −0.270 |
| 17 | 16 | 1 | 24 | −0.160 |
| 25 | 24 | 1 | 32 | −0.035 |

The 12 ms reading spends three milliseconds in transit. At 13 ms it is still unavailable. A program that accepts it early gives the pencil credit for information that had yet to arrive.

Change that reading from −0.245° to +0.245° without changing its arrival. No 13 ms output may change. At 17 ms the average and Kalman estimate should change. The held value comes from stamp 16 in both cases. Another test moves the arrival itself from 15 to 13, keeping the value fixed. The Kalman forecast at 13 then moves from −0.10993° to −0.13261°. At 17 the two packet histories agree again.

For the reading −0.035°, both (angle, bias) = (−0.035°, 0°) and (+0.015°, −0.050°) work. They even put the pencil on opposite sides. Check the sensor against a separately established level pose. Repeat after the run to look for drift. On installation B in Chapter 11 the old forward model missed by up to 0.2952°. An unexplained inverse based on that fit would undermine the meaning of a small filtering error.

## Page 2 · Two different costs

**Delivered average.** Start at −0.400°. The values at 5, 9 and 13 ms are −0.39125°, −0.3609375° and −0.3609375°. At 17 ms use both newly available readings in order. The intermediate result is −0.331953125° and the published one is −0.288964844°. Counting a held packet twice would overweight one noise realization.

**At rest.** For independent zero-mean observations, V′ = (1 − α)²V + α²R. The steady variance is αR/(2 − α), which gives R/7 here. The standard deviation is 0.020/√7 ≈ 0.00756°. The reduction can make it easier to line up a stationary tool.

**On a ramp.** If L is the previous angle minus its average and each new angle advances by u, the new lag is (1 − α)(L + u). Its fixed point is (1 − α)u/α. For u = 0.060° and α = 0.25 that is 0.180°, three sampling periods. The first positive reference at a decision on the practice stroke is at 29 ms. The hold first turns positive at 33 and the average at 41. The observed 4 ms and 12 ms differences are relative to that first positive decision. They are quantized by the schedule. The continuous reference actually crosses zero at about 27.33 ms.

I would prefer the average to line up a ruler at rest, then hold if these were my only two choices for a moving stroke. A switch brings a problem of its own. A changing display can distract the person drawing, and we have no user observations here.

**Correlated errors.** The derivative of the variance is 2[K(P + R − 2D) − (P − D)]. The unconstrained minimizer is

$$
K = \frac{P-D}{P+R-2D}.
$$

For independent errors with standard deviations 0.040° and 0.020° this gives 0.8. For P = R = D the variance of the difference is zero. With equal zero means the two errors agree almost surely, so any gain gives the same variance. Measuring one value twice in software offers no new evidence.

## Page 3 · The first velocity correction

Start with the first sample already incorporated. At d = 0.004 s the two entries of G are 0.000008 and 0.004 in their respective time units. The process covariance contributes 0.00001024, 0.00512 and 2.56 to p, c and u. Add the propagated prior to get

$$
P^-=\begin{bmatrix}0.00201024&0.40512\\0.40512&102.56\end{bmatrix}.
$$

The main contribution to the cross covariance is d × 100 = 0.4. A starting velocity error has now had time to create a position error of the same sign.

At stamp 4 the innovation is −0.365 − (−0.400) = +0.035°. Its variance is 0.00241024 deg². Dividing the first column of the prior by this number gives Kₛ = 0.834041 and Kᵥ = 168.082847 s⁻¹. The second gain converts an angle into velocity. A bound of one would depend on whether we used seconds or milliseconds.

The corrected state is (−0.37080855°, +5.88289963°/s). The updated covariance entries are p = 0.000333617, c = 0.06723314 and u = 34.466277. With no additional information the three answers issued at 5 ms are

| Target time | Elapsed from the state | Result |
|---|---:|---:|
| 4 ms | 0 s | −0.37081° |
| 5 ms | 0.001 s | −0.36493° |
| 12 ms | 0.008 s | −0.32375° |

At 13 ms skipping the absent observation leaves the prior covariance unchanged. Inserting a fake measurement equal to the prior gives zero innovation but subtracts KSKᵀ. That would report a gain in precision without observing anything.

## Page 4 · What the preview promises

A held value has 0.25 − 0.06 − 0.04 − 0.05 = 0.10° left for aging. At a speed bounded by 20°/s, 5 ms spends it all. At 13 ms the stamp is 8. Just before 15 ms it is still 8, almost 7 ms old. The possible motion approaches 0.14°. If the display only refreshes on decisions, it may retain stamp 8 until 17 ms. A single dropped packet on an otherwise punctual schedule also permits an age approaching 9 ms, or 0.18° of motion. An expiry timer must run between publications for a continuous freshness promise.

At 25 ms the posterior for stamp 24 gives

- Current estimate −0.0450965 + 0.001 × 15.6894 = **−0.02941°**.
- Forecast for stamp 32, −0.0450965 + 0.008 × 15.6894 = **+0.08042°**.
- The last reading is 1 ms old. The preview clears +0.040°, so the rule issues **past**.

For the forecast apply the covariance prediction twice with independent process increments. The model gives a two-standard-deviation interval of about [+0.01690°, +0.14394°]. The assumed acceleration distribution and zero alignment do real work here. Passing that interval off as a hard bound would be an error.

| Practice | Stamp RMSE | Present RMSE | Forecast RMSE | Forecast peak | Calls | Wrong |
|---|---:|---:|---:|---:|---:|---:|
| Hold | 0.02232 | 0.02921 | 0.12625 | 0.17500 | 13/15 | 1 |
| Average | 0.14793 | 0.16182 | 0.26249 | 0.34794 | 12/15 | 4 |
| Kalman | 0.00748 | 0.00928 | 0.03821 | 0.11000 | 14/15 | 0 |

All angle scores are in degrees. I would prioritize avoiding a false claim of having passed the corner over reducing mean error on the long straight approach. Someone using the preview solely as a faint guide might accept more false calls in exchange for fewer interruptions. The intended use matters.

## Page 5 · The reserved stroke

| Challenge | Stamp RMSE | Present RMSE | Forecast RMSE | Forecast peak | Calls | Wrong |
|---|---:|---:|---:|---:|---:|---:|
| Hold | 0.03044 | 0.03836 | 0.12933 | 0.19500 | 12/15 | 0 |
| Average | 0.10131 | 0.11037 | 0.17951 | 0.25119 | 14/15 | 0 |
| Kalman | 0.05827 | 0.06938 | 0.16272 | 0.43593 | 13/15 | 2 |

At 25 ms the predicted +0.08042° faces a reference of −0.11000°, a signed error of +0.19042°. At 29 ms the prediction is +0.14318° against −0.17000°. Both labels are wrong. At **33 ms** the error grows to +0.20593 − (−0.23000) = **+0.43593°**. Age is 9 ms. The rule waits, so the largest error contributes to RMSE and peak but never becomes a wrong label.

**An unavoidable ambiguity.** At 25 ms the delivered records agree. At 32 ms the reference angles are +0.070° and −0.110°. Any deterministic forecast based only on that history returns one number for both strokes. The triangle inequality forces a worst error of at least 0.180°/2 = **0.090°**. The midpoint −0.020° attains that bound on this pair. It would trigger a wait. We learned the endpoints after the reveal, so using their midpoint as a new model would spend this test.

Both positions and velocities match through 25 ms. A perfect instantaneous rate sensor would also agree. It could help after the maneuver starts. To distinguish the futures before then we would need an earlier relevant cue, a restriction on the allowed motions, or a later decision.

### Separate the turn from the missing readings

The first wrong call occurs before the first lost stamp. To isolate packet loss, restore the two missing readings on the turning stroke with the same perturbations as the straight stroke. As a second control, remove those packets on the straight stroke. Keep the two delayed deliveries, all filter settings and the scoring rule.

| Motion | Readings at stamps 28 and 32 | Kalman forecast RMSE | Peak | Wrong calls |
|---|---|---:|---:|---:|
| Straight | Both present | 0.03821° | 0.11000° | 0 |
| Straight | Both lost | 0.03838° | 0.11000° | 0 |
| Turn | Both present | 0.12110° | 0.23230° | 2 |
| Turn | Both lost | 0.16272° | 0.43593° | 2 |

The turn alone produces both wrong-side calls in this constructed comparison. Missing packets enlarge the worst error. These are diagnostic replays using knowledge of the generator. They do not validate a revised design.

### What I would show

At 25 ms I would label −0.035° as a reading taken at 24 ms and −0.029° as the current estimate. If the preview is enabled I would show a distinct mark at +0.080° labeled *forecast for 32 ms*. A report on a specific side of the corner is too strong if both continuations must be covered. At 33 ms the most recent reading still comes from 24 ms. The model now estimates +0.096° without a new observation. I would blank the live preview, flag the age and keep the estimate available in the log. Remove any cue as soon as its newest evidence exceeds 5 ms, even between decision ticks.

A different defensible choice is a physical guide and no preview on the final segment. To compare these options I would need evidence about missed corners, unnecessary stops and whether Mara understands the cue. The replay gives none of that evidence.

### Reproducing the cases

Let t be in milliseconds. The practice angle is −0.410 + 0.015t degrees. The second stroke follows it through 25 ms. Subtract 0.0075(t − 25)² for 25 < t < 27, then subtract 0.030(t − 26) for t ≥ 27. This keeps angle and velocity continuous and changes the speed from +15 to −15°/s. The imposed acceleration is −15,000°/s² over two milliseconds, a deliberately severe challenge to the working model. Its physical plausibility for a specific mechanism remains a question for Chapter 13.

For both strokes add the following perturbations to the stamped reference, in thousandths of a degree, from stamp 0 through 64 ms.

~~~text
10  -15   20  -15   10  -10   15  -15   20  -10    5  -15   15  -25   10   -5   15
~~~

Deliver each packet 1 ms later except stamps 12 and 44, which take 3 ms. Omit stamps 28 and 32 only on the challenge. Keep reference values through all losses. At each deadline use the whole delivered prefix. A withheld forecast still belongs in the error calculation.

## Marking guide

| Page | Points | Credit |
|---|---:|---|
| 1 | 8 | Timing table (3), intervention on a late row (2), bias pair and alignment check (3) |
| 2 | 8 | Average replay (2), variance and ramp lag (3), use case (1), correlation (2) |
| 3 | 8 | Predicted covariance (2), gains and units (2), posterior and three times (3), skipped update (1) |
| 4 | 8 | Continuous age check (3), forecast and uncertainty (3), signed decision and tradeoff (2) |
| 5 | 8 | Scores including withheld peak (2), indistinguishable futures (2), controlled comparison (2), display and unsupported claim (2) |

Keep the 25 ms decision, its target and the acceleration assumption for the next chapter. A replay of an impossible maneuver would tell us about the equations while leaving the hardware question open.
