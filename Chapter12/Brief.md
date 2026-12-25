# A commission for a pencil display

I want Mara to know whether a number describes a mark she has already made or a mark she may make next. If the distinction disappears on the screen, I would rather omit the preview. Keep the evidence behind each displayed number available for review.

## Hand this part to the builder

> Build a replay for one edge of a drawing. The corner is at zero degrees. Use only the packets supplied by the reviewer at a given deadline. Each carries a sample stamp, delivery time and angle. Return the newest stamp, its age, an estimate for the nominal sample time, an estimate for the publication time and a forecast seven milliseconds beyond publication. Save each decision as issued. Show how the result changes if a packet arrives late.

Call the procedure at q = 1, 5, …, 57 ms. The nominal sample is at t = q − 1 ms. An arrival at the deadline is available. The three target times are t, q and q + 7 ms. Convert time differences to seconds before multiplying by velocity. Reset at the start of each stroke.

Compare these three methods.

1. Hold the latest delivered reading.
2. Start at the first reading. For each new packet in stamp order move one quarter of the way toward it. Both baselines give flat forecasts.
3. Estimate angle and velocity with the constant-velocity Kalman model in slides 14–20. Start at the first angle with variance 0.0004 deg², velocity zero with variance 100 (deg/s)² and zero cross covariance. Each 4 ms interval has independent constant acceleration of mean zero and standard deviation 400 deg/s². Use measurement variance 0.0004 deg². Skip updates at absent stamps. Recompute from the available prefix if a late reading has since arrived.

Apply the same label rule to each forecast. Wait when age exceeds 5 ms or the magnitude is at most 0.040°. Otherwise report **past** for positive or **short** for negative. Keep the forecast even when the label is withheld. A side label makes no claim about velocity.

## A small acceptance case

Supply these packets as triples of stamp in ms, arrival in ms and degrees.

| Stamp | Arrival | Reading |
|---:|---:|---:|
| 0 | 1 | −0.400 |
| 4 | 5 | −0.365 |
| 8 | 9 | −0.270 |
| 12 | 15 | −0.245 |
| 16 | 17 | −0.160 |

At q = 13 the caller sends only the first three packets. The hold forecast must be −0.270° and age must be 5 ms. At q = 17 send all five. Explain the difference between replaying the state and editing the previous decision. Show why a missing update cannot be replaced with an artificial reading equal to the predicted mean.

## Reviewer procedure

Keep the full trial, reference columns and scoring routine outside the builder's workspace. A tool exposed to a builder needs only the current deadline and the corresponding delivered packets. It has no reason to open the trial file. For a paper review, use a second sheet to cover undelivered rows.

- Change all readings delivered after 13 ms. The 13 ms forecast must be unchanged. Then deliver the 12 ms packet at 13 ms and expect a change.
- Sign the model, times, abstention rule and metrics before opening the second stroke. Compare stamp and present estimates against their own references. Score all fifteen forecasts against the future reference. Report RMSE, peak absolute error, call count and wrong-side count. Either definite label at exactly zero is wrong.
- Keep the first result if the model changes. Ask for one failure that earlier delivery could prevent and one that earlier delivery of the same samples cannot resolve. A revised design needs a fresh test.

A good submission can recommend turning off the preview. Include the condition that would make you restore it.
