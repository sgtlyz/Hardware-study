# 02 · Calibration and Uncertainty

[Week 01](../SO101/Study.md#week-01) · [Review 1](../SO101/Reviews.md#review-1) · [Station log](../SO101/Handoff.md)

Two stops give you a line. Reserve a third position to check what the line misses.

**Semester reading** · [14–16](CalibrationSlides.pdf#page=14)

<details>
<summary>Optional practice with an assistant</summary>

Ask for a joint-zero error budget. Use a paper pointer and protractor until the arm is built. Measure the same stop after remounting and reserve one reading to challenge the proposed offset.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

The shop fitted a new stop. The arm now opens four degrees farther, according to a pair of sensors that the technician took off and put back on overnight. By Friday someone will have to decide what to write in the report.

Start with **[the 38-slide lecture](CalibrationSlides.pdf)**. Keep [the seven-page case sheet](Calibration.pdf) beside it. The two use the same shop log. Slide numbers below refer to the lecture and page numbers refer to the case sheet.

Allow about four to five hours over two sittings, including the exercises. You can work on paper. The main argument uses algebra. Slide 14 uses the product rule and slide 22 uses a short integral. On a first pass, you can take those two results as given.

## First sitting · Reconstruct the two days

| Slides | Case sheet | Stop and try |
|---|---|---|
| 1–6 | p. 1 | Choose an instrument on slide 4. Name the quantity you care about before comparing errors. |
| 7–11 | pp. 2–3 | Predict what the reference will show in each history. Derive the correction and try the six inspection decisions. |
| 12–18 | p. 4 | Fit the line, then draw another response that passes the same two checks. Choose a third angle before slide 17. |

Download [Review.html](Review.html) and open it locally. Write your prediction before revealing the independent checks. Save the review before closing the tab. On paper, cover the last column in the first table in [Review.md](Review.md).

For the third angle, run `python replay.py --angle 70` in this chapter's directory. Try another value between 45° and 73°. [The program](replay.py) uses the Python standard library. All observations in the chapter are synthetic.

## Second sitting · Decide how much you can claim

| Slides | Case sheet | Stop and try |
|---|---|---|
| 19–27 | pp. 3, 5 | Treat one degree first as a bound, then as a standard uncertainty. Compute the effect of sharing a reference. |
| 28–32 | p. 6 | Budget twelve readings. Compare uncertainty in the mean with prediction error on the next installation. |
| 33–36 | pp. 6–7 | Test the stops in both orders, give an assistant a brief and decide which sentence you would sign. |
| 37–38 | Fresh problem | Fit two unfamiliar scales. Make a decision about the independent check before reading the solution. |

The letter **B** on slide 20 denotes the hard bound called *u* on page 3 of the case sheet. The lecture reserves *u* for standard uncertainty.

Write your instructions before opening [the sample brief](Brief.md). Compare your report with [one worked review](Review.md). If the machinist only needs to check clearance, explain what you would give up by replacing the angle record with a gauge.

[Readings](../Readings.md) · [Next chapter · Signals, Noise and Information](../Chapter03/README.md)

## Source and photograph

[Lecture source](CalibrationSlides.tex) · [Case sheet source](Calibration.tex). Compile each twice from this directory.

- Slide 1 · [GY-521 sensor board](https://commons.wikimedia.org/wiki/File:GY-521_MPU-6050_Module_3_Axis_Gyroscope_%2B_Accelerometer_0487.jpg) © Nevit Dilmen / [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](module.jpg) at presentation resolution. The holes establish where the board can be held. The installer still has to align it with the joint.
