# Studio I · A record another person can challenge

**[Primary build · Separate a reading from an observation](../SO101/Reviews.md#review-1).** Submit this review for the SO-101 course. Use the worked case below to rehearse the argument or as the original independent exercise. [Previous motion bench route](../Workshop/Reviews.md#review-1).

The prototype team has noticed a tremor in a tabletop fixture. The display shows a gentle swing. Before the next design review the team wants to know whether the fixture is following an 8 Hz drive or vibrating at 42 Hz. The choice will affect the next test they schedule. Nobody has worn the device.

Allow two to three hours. Deliver a one-page recommendation and a replay. Keep a copy of the record you started with. The example uses a new synthetic record with an idealized voltage output. The uncertainty in the Chapter 4 lab belongs to a different instrument.

## The record

[fixture.csv](fixture.csv) contains two stationary observations followed by six voltage readings. The timestamps are in milliseconds and exact in this exercise. Every voltage is rounded to the nearest microvolt. Other sources of electrical error are excluded in this teaching model.

The recorder has a 100 kΩ input connected to a 100 kΩ linear track across 3.30 V. It has settled at every observation. An unknown but constant mounting offset adds to the true angle **before** the electrical conversion. The resulting position spans 0° to 180°. One known 45° position is available for calibration. Keep the 70° observation out of the fit.

Both candidates start at a peak and have the form 90° + 2° cos(2πft) with t in seconds. Use an absolute tolerance of 0.0002° on each corrected angle for the stated file rounding. Explain why that tolerance cannot travel to a physical instrument.

## What to give an assistant

> We need to decide which bench test to schedule. Compare the two supplied explanations, show me every raw reading and keep the time of acquisition. Leave the decision open if both survive. Give me a small, read-only calculation I can rerun, together with the observation that would make you change your answer.

Share only the initial file and the instrument description. Keep the independent observation and your own prediction private. If working alone, treat [handoff.py](handoff.py) as a proposed delivery. It uses Python 3 and no external packages.

## Review in four passes

1. **Measurement.** Let y be voltage divided by 3.30. Use the loaded relation y = x / (1 + x(1 − x)) and invert it as in Chapter 1. Compare one row with the naive angle 180y. Explain which relation should be inverted first.
2. **Calibration.** Subtract the offset estimated from the 45° reading. Predict the corrected 70° check. Record a rule for stopping if it fails. A successful check here still leaves the behavior near 90° open.
3. **Signal.** Compare the two models on the original times. Prove whether applying the same trailing average to both predicted records could resolve a tie. Describe what a smoother could erase if the real record contained a short reversal.
4. **Sampling.** Write the predictions at 10 ms with their units. Only then open [extra.csv](extra.csv). This is an additional sample from the same installation and phase, supplied separately so the analyst can commit first. State which of the two models survives. Give a third frequency that would still match the surviving model at every available time.

Run `python handoff.py` before the reveal and `python handoff.py --reveal` afterwards. For a paper replay, use the two stationary readings and the first motion row, prove the uniform-grid identity algebraically, and work out the 10 ms row. A full numerical audit uses all rows.

## What would make you reject the delivery?

Delete the reference row in a working copy or change the check voltage. A reviewer should see a request to repeat the trial. A precise-looking frequency from that altered record is grounds to reject the program. Keep the raw values alongside every estimate. A result about this fixture does not establish the cause of a wearer's movement.

Score one point each for an auditable voltage conversion, a check independent of fitting, an explanation of information loss, a fresh prediction with a falsifier, and a bounded recommendation. Another person should be able to reproduce all five. Compare with [one worked handoff](Handoff.md) only after committing your own.

The next studio begins when someone asks whether vibration frequency is even the right thing to optimize for the person wearing the device.
