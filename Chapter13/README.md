# 13 · Simulation and Reality

[Week 07](../SO101/Study.md#week-07) · [Review 3](../SO101/Reviews.md#review-3) · [Station log](../SO101/Handoff.md)

Compare the reserved miss with your tray shift. Decide how much of it the model could have predicted from the inputs it saw.

**Semester reading** · [16](Simulation.pdf#page=16) · [42–45](Simulation.pdf#page=42) · [49–51](Simulation.pdf#page=49)

<details>
<summary>Optional practice with an assistant</summary>

**From a model to the table · [Slides 34–51](Simulation.pdf#page=34) · [Lab page 6](Lab.pdf#page=6)** · Pause at 49

Request a MuJoCo comparison at the same five angles. Check the model zero convention, hold out one station and report model-to-bench error with units.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

The pencil reversed direction in two milliseconds. On the screen it looked quite ordinary. Then someone suggested changing the pin.

Before ordering parts, calculate the torque that turn would take. Keep the same four coins from [Chapter 08](../Chapter08/Build.pdf). By the end of this chapter you will have two layouts that balance alike, three ways of predicting how far they fall and a reason to watch the clock in the corner of a video.

Open [Simulation.pdf](Simulation.pdf) and [Lab.pdf](Lab.pdf). **Pause at slide 23.** Sign lab page 3 before opening the separate trial sheet. If you prefer to solve the fits first, pause at slide 13 for page 2 and at slide 18 for page 3.

## Two sittings, about 3½ hours

| Time | Work | Keep |
|---|---|---|
| 25 min | Slides 1–7 and the first two items on lab page 1 | A torque estimate and a reason to keep or discard the reversal |
| 30 min | Slides 8–12 and the rest of page 1 | The first step count that puts the dot on the right side of the line |
| 40 min | Slides 13–17 and page 2 | Two fits and an example of a coefficient the data cannot determine |
| 35 min | Slides 18–23 and page 3 | The signed prediction, a clock check and a placement check |
| 40 min | [Trial.pdf](Trial.pdf), page 4 and slides 24–30 | A score for a new installation and a separate check on the original one |
| 40 min | Slides 31–33, page 5 and [the worked review](Review.md) | An interval from a video and a short note to the next designer |

Allow another 60–120 minutes for the [Studio III review](Project.md). A calculator and paper are sufficient for full credit. **New purchases cost $0.** If you already have the upright arm and a camera, the project includes a separate observation exercise. All the numbers supplied here come from calculations. We have no measurements of your pin.

## Returning after a break

B30 means a single coin 75 mm to the right of the pin and a three-coin stack 30 mm to the left. H55 moves the single to 150 mm and the stack to 55 mm. The dot stays 100 mm to the right. Positive motion takes that dot down. The [energy review](../Chapter10/Review.md) explains the inertia and the [pencil review](../Chapter12/Review.md) explains the sudden turn.

The new task is to forecast **vertical drop 80 ms after release from level and rest**. A prediction at or above 1.90 mm asks for inspection. That line belongs to this exercise. The old 3.5 mm panel line remains a separate reference.

## Three ways to run it

**Paper.** The first three lab pages contain all the public numbers. Cover the target column on the trial sheet until you have marked the predictions. Keep the two mounts on separate lines of your score sheet. The worked review includes a 40-point marking guide.

**Offline experiment.** Extract the archive first. Open [Bench.html](Bench.html) locally after fitting the models. Double the Euler step count, switch stations at fixed gravity moment, then try to imitate an early frame by adjusting the drag. The browser uses the published fits and computes a new trajectory for each setting. It reads no files.

**Python.** From Chapter13 run the first command to check your fits and selection. After signing, run the second to score the trial. Save the last command for slide 30.

~~~console
python transfer.py --trace
python transfer.py --trace --reveal
python explain.py
~~~

[transfer.py](transfer.py) and [explain.py](explain.py) use the Python 3 standard library. The second program contains the hidden assumptions. For a blind AI exercise put only [Brief.md](Brief.md) and [fit.csv](fit.csv) in a separate workspace. Keep the selection and trial with the reviewer.

| Field | Role |
|---|---|
| source, mount, run, trial | Provenance and grouping for the reviewer. A trial ID is unique within a file. |
| station, r_mm | The only case inputs. B or H and the distance from the pin to the left packet centre in mm. |
| y80_mm | Synthetic reference drop, visible during fitting or scoring only. |

To try new synthetic data, use a separate directory and pass its path with the option `--folder` to the first two commands. Follow the header and group names in [fit.csv](fit.csv) and [select.csv](select.csv). Use distinct radii, at least two in the fit and no overlap with selection. The optional reveal also needs [challenge.csv](challenge.csv) with the same three groups as the example and the selection gravity arms in each group. Use half-millimetre radii for exact matching. The script expects free downward releases with gravity arms from 6 to 21 mm and targets below 3.5 mm. Keep real clips and interval readings in a separate notebook.

In [Chapter 14 · Abstraction and Decomposition](../Chapter14/README.md), a new washer goes on the pin while the old prediction is still in transit. Take your two interface records with you.

## Photographs

- Slide 1 shows a 1:20 X-15 model in a release test at Langley. [NACA via NASA, GPN-2000-001882](https://commons.wikimedia.org/wiki/File:North_American_X-15_Model_-_GPN-2000-001882.jpg), public domain. The included copy is a Wikimedia Commons preview. [Local image](release.jpg)
- Slide 2 · [Homemade pen plotter](https://commons.wikimedia.org/wiki/File:Homemade_plotter_printer.jpg) by Chiffre01, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](plotter.jpg) at presentation resolution. Identify the parts that would have to reverse with the pen. The two-millisecond command comes from the exercise.

[Lecture source](Simulation.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
