# 12 · Estimation and Prediction

[Week 06](../SO101/Study.md#week-06) · [Review 3](../SO101/Reviews.md#review-3) · [Station log](../SO101/Handoff.md)

Write the exposure time beside the jaw position. Reserve one pose and predict its interval before opening the record.

**Semester reading** · [45–48](Estimation.pdf#page=45)

<details>
<summary>Optional practice with an assistant</summary>

**The age of a pose · [Slides 34–50](Estimation.pdf#page=34) · [Lab page 6](Lab.pdf#page=6)** · Pause at 48

Ask for an inverse solution to a measured point. Try two seeds in the offline solver. Keep a case where position agrees but jaw orientation makes a grasp impossible.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

Mara is finishing a window in a line drawing. At 25 ms the sensor has her pencil just short of the corner. The preview puts it on the far side. On the display, both numbers are labeled *position*.

Start with [Estimation.pdf](Estimation.pdf) and [Lab.pdf](Lab.pdf). Set aside the separate trial sheet and the review until you have signed lab page 4. A pencil, a second sheet of paper and a calculator are enough. The entire chapter works offline. **New purchases cost $0.**

## Coming back after a break

Last time, a calibration learned on one installation missed its target on another. The [Chapter 11 review](../Chapter11/Review.md) explains why the same recorded number can correspond to two different physical angles. Today we assume a separately zeroed angle sensor. That assumption lets us study timing. It leaves the old calibration failure open.

The corner is zero. A positive angle puts the pencil beyond the corner along the edge. A positive velocity means that the coordinate is increasing. A pencil can be past the corner and already moving back. Our labels describe the side of the corner at a specified future instant.

## Two sittings, about 3½ hours

| Time | Work | What to keep |
|---|---|---|
| 30 min | Slides 1–6 and lab page 1 | The list of packets you could actually use at 13 ms |
| 35 min | Slides 7–13 and page 2 | A variance calculation and the time it costs on a moving stroke |
| 45 min | Slides 14–21 and page 3 | A Kalman update by hand, including a speed correction from an angle |
| 35 min | Slides 22–29, the practice replay and page 4 | A seven-millisecond forecast and a signed scoring rule |
| 40 min | Slide 30, the separate trial and page 5 | A lower bound on the error of any predictor given the same observations |
| 25 min | Slides 31–33 and the worked review | A revised display and an experiment for Chapter 13 |

For a first encounter with covariance, start at slide 15. Imagine guessing a pencil speed too low and watching a position error accumulate. The sign of the product of those two errors explains the off-diagonal entry. On slide 16, the scalar equations give the same calculation as the matrix product.

## Three ways to run the lab

**Paper.** Cover each undelivered row on page 1. Slide 29 gives the practice scores. After page 4 open [Trial.pdf](Trial.pdf), cover the rightmost column and mark your calls before scoring. All three sets of predictions are printed, so you need only check a few by hand.

**Offline replay.** Open [Bench.html](Bench.html) locally after extracting the archive. At 13 ms turn the delay off. Compare the new forecast with the old one. Repeat at 17 ms. Then skip two readings and inspect the age at 33 ms. The page contains only the practice motion. Its check button reveals the evaluator's target for one decision at a time.

**Python.** The optional [estimate.py](estimate.py) replay uses the Python 3 standard library. From Chapter12, use the first command on the practice stroke. The second also opens the reserved stroke.

~~~console
python estimate.py --trace
python estimate.py --trace --reveal
~~~

All records are synthetic. The program separates delivered packets from reference values, then generates predictions before scoring. It replays the available history at each deadline for clarity. This takes quadratic time over a long log. A deployed device would need timing tests and a more efficient implementation.

| Field | Meaning |
|---|---|
| run | One run name per file. Reset the filter at its beginning. |
| t_ms | Scheduled sensor stamp from 0 in 4 ms steps. |
| arrival_ms, reading_deg | Delivery time and reading. Both fields are empty for a lost packet. An arrival must be at or after the stamp and before the next stamp. The first packet must arrive by 1 ms. |
| ref_deg, ref_plus1_deg | Evaluator-only angles at the stamp and one millisecond later. The future target comes from the reference two rows ahead. |

For a fresh synthetic case copy [practice.csv](practice.csv) into a new directory with the same name and schema. Pass that directory with `--folder`. Keep at least three grid rows. The default run never opens [challenge.csv](challenge.csv). For blind work give the builder only [Brief.md](Brief.md) and the packet fields available by the deadline. Anyone with the full archive can see the answers.

## After the second stroke

[Review.md](Review.md) includes the calculations, two extra controlled comparisons and a 40-point marking guide. Keep the record of the original forecasts. In [Chapter 13, Simulation and Reality](../Chapter13/README.md), we examine which assumptions a simulation silently grants us.

## Photograph credits

- Slide 1 uses [Drafting board with T Square](https://commons.wikimedia.org/wiki/File:Drafting_board_with_T_Square.jpg), Michael Holley, 2012, released into the public domain by the photographer. The included Wikimedia Commons preview is 960 × 640. [Local image](drawing.jpg)
- Slide 31 · [InvenSense MPU-6050 on a Nexus 7 board](https://commons.wikimedia.org/wiki/File:Nexus_7_%282012%29_-_board_-_InvenSense_MPU-6050-4865.jpg) © Raimond Spekking / [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](gyro.jpg) at presentation resolution. The chip marking identifies a sensor. Its orientation relative to the moving joint requires a separate check.

[Lecture source](Estimation.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
