# A commission for the recorder

Mara is tracing a window frame. She needs to know whether the pencil has passed a corner. A spurious change of direction would send her back over a finished line. I can tolerate a short interval of uncertainty on this test. I cannot defend a claim of reversal based only on the sign of an uncalibrated display.

## The reviewer keeps the last run

Hand the builder this brief and fit.csv in a separate workspace. Withhold the rest of the folder. A person can do the same job with a calculator. Keep your own copy of the thresholds, predictions and test file.

**Decision agreed before fitting.** Predict the recorder display on a fresh installation. Use every row. Require a root mean square error at most 0.10° and a largest absolute error at most 0.15°. A pass concerns this display prediction on that run. Any physical statement about the angle needs a separate argument.

## First delivery

> Fit three descriptions of a simulated recorder from a zero reset. The independently known angle x stays fixed for each 20 ms hold. Acquisition takes 8 μs. Work in degrees. Compare a static gain, a first-order lag updated over a hold, and a capacitor that retains part of its starting voltage over an acquisition. Show what each description remembers. Include units and the assumption that would let you interpret each time constant. Send the three fitted models and the two forecasts below. Stop there.

The memory update is (1 − m)gx + mp. Use m = 0 for static gain. For the lag use the previous prediction for p. For the capacitor use the logged prior, with self meaning the previous prediction. Keep observed readings out of the recursion. Fit by squared error. For each memory fraction 0, 0.01, …, 0.95 solve for the gain. Prefer smaller memory in an exact tie. Report a missing gain constraint if the input never excites it.

For the forecast, start again with x = 2° and two self rows. Use +3° and −3° equivalent preloads on rows three and four, still holding x = 2°. Send the predicted displays and one observation that would weaken the lag explanation.

## Second delivery

After saving the reply, add only select.csv.

> Replay each unchanged model from zero. Return time, prior, prediction and signed residual for every row. Plot the errors in time order and group their means by prior. Choose the lowest selection RMSE. Break an exact tie in the order gain, lag, history. Give me a competing mechanism and a trial that could separate it from your choice. Name a pair of physical states the sensor cannot distinguish.

Check the fourth row yourself. Save the selected equations, constants, reset, units and acceptance limits before opening the new installation. The builder may prepare a scoring function. The reviewer supplies the final file locally and retains the result.

## What goes into the design record

Keep the original verdict even if a later fit explains the failure. Give a revised design a new trial. Send Chapter 12 the uncertainty in absolute angle, a limit on when to report a direction, and the maximum age of an acceptable displayed value. A software tool can compute all three. The decision to act on them belongs in the review.
