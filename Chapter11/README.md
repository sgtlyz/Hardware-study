# 11 · Identification and Observability

[Week 06](../SO101/Study.md#week-06) · [Review 3](../SO101/Reviews.md#review-3) · [Station log](../SO101/Handoff.md)

When an error changes sign with the approach, a single correction to zero deserves a second look.

**Semester reading** · [17](Identification.pdf#page=17) · [44–47](Identification.pdf#page=44)

<details>
<summary>Optional practice with an assistant</summary>

**What the data can identify · [Slides 33–49](Identification.pdf#page=33) · [Lab page 6](Lab.pdf#page=6)** · Pause at 47

Request a method to separate base shift, joint offset and backlash. Measure a reference from opposite approaches. Keep a third pose out of the fit.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

The pencil support seems to have reversed direction. The mark on the arm has barely moved. Earlier that afternoon somebody changed the order in which the recorder reads two channels.

Two decisions are waiting. The builder would like a better estimate of the friction at the pin. Mara would like to know whether the pencil went past the corner of her drawing. An extra line on the board might do more for her than another afternoon measuring the pin.

**Start with [Identification.pdf](Identification.pdf) and [Lab.pdf](Lab.pdf).** Keep a sheet of paper over the lower table on lab page 3 until you have written two predictions. Save the separate test on page 4 for last. All supplied readings and frame records are synthetic.

## Returning to the project

At C45 in [Chapter 10](../Chapter10/Review.md), moving a stack half a millimetre changed which model survived a video. On the tabletop arm, the single coin sits to the right of O and the stack of three to its left. The point you watch is 100 mm right of O. A crossing below level counted as an event. This time a second line records the other direction.

A pencil, a calculator and the tables in the lab are enough. Print [the last run](challenge.csv) separately or keep it closed as a text file. No purchases or software installs are required. If you still have the [Chapter 08 build](../Chapter08/Build.pdf), check pages 5–6 and follow lab page 1 for an optional repeat. Use the unpowered fixed pivot, both stops, taped packets and no post. Keep this test on the desk. The simulated electronic recorder from [Chapter 01](../Chapter01/README.md) has its own reference fixture. The CSV files do not describe the coin arm.

## Two sittings

| Time | Read and do | Keep |
|---|---|---|
| 35 min | Slides 1–9 and lab page 1 | A prediction that survives an interval of placements |
| 50 min | Slides 10–18 and page 2 | Three fits and two possible clocks for one decay |
| 15 min | Slide 19 and the top of page 3 | Two signed predictions before you see the display |
| 40 min | Slides 20–23, finish page 3 and try the offline experiment | Signed errors in order and grouped by prior |
| 25 min | Page 4 | A signed choice and one test on another installation |
| 45 min | Slides 24–32 and page 5 | Two indistinguishable states and a timing requirement for Chapter 12 |

Allow another half hour if you film. If matrix rank is new, try adding a degree to the angle and subtracting one from the offset on slide 26. Write the first three readings explicitly before returning to the matrix.

## Try the second clock

Open [Bench.html](Bench.html) locally after extracting the archive. Compare **Selection · self only** with **Selection · switch**. Both use the same sequence of fixture angles. Then use the fit run and double one timing control at a time. The fixed, original schedules have synthetic readings. For changed schedules the page can only predict. It contains no test from installation B.

The [builder's brief](Brief.md) also works with a partner or an AI. Hand over the data in stages. For a solo run, use a new sheet for each stage. [Review.md](Review.md) contains the full solution and the 40-point marking guide, including the reserved test.

## Optional replay

[identify.py](identify.py) uses only the Python 3 standard library. From Chapter11, run the first command after making the forecasts on page 3. Use the second only after signing page 4.

~~~console
python identify.py --trace
python identify.py --reveal
~~~

The first command fits [fit.csv](fit.csv) and compares the locked coefficients on [select.csv](select.csv). The second repeats that deterministic choice and reads the new installation once for scoring. The order of access is a study protocol. Anyone with the full folder can read the answers. Use a separate folder for a builder working blind.

| Column | Meaning |
|---|---|
| source, installation, run | Each file holds a single run. Use one source type across the exercise. The first two runs share a mount. The third has a new mount and run ID. |
| t_ms | End of a 20 ms hold, starting at 20. Each acquisition lasts 8 μs. Reset to zero before the first hold. |
| reference_deg | Independently known fixture angle during that interval. Positive angles point down. |
| prior_deg | Equivalent starting voltage in display degrees, or **self** for the model's previous predicted value. |
| reading_deg | Display at the end of the interval. Preserve precision between predictions. |

For another case use `--folder path/to/case` with the same filenames, units, reset and schedule. Keep observed trials separate from synthetic data. A different acquisition time needs a different experiment. The program cannot check wiring, the truth of a reference or the duration of an unlogged acquisition.

## Photograph credits

- Slide 1 shows [Dual Trace Oscilloscope](https://commons.wikimedia.org/wiki/File:Dual_Trace_Oscilloscope.jpg), Santhosh Notagar99, 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The included preview is resized for the lecture. The scope illustrates a bench instrument. It did not supply the data. [Local image](scope.jpg)
- Slide 10 · [Mini Star 416 slide potentiometer](https://commons.wikimedia.org/wiki/File:Mini_Star_416_-_Slide_potentiometer-2974.jpg) © Raimond Spekking / [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](slider.jpg) at presentation resolution. A slider and a shaft can both move a contact. The recorder model represents a separate part of the circuit.

[Next chapter · Estimation and Prediction](../Chapter12/README.md) · [Lecture source](Identification.tex) · [Lab source](Lab.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
