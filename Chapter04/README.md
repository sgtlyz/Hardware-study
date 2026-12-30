# 04 · Sampling and Reconstruction

[Week 02](../SO101/Study.md#week-02) · [Review 1](../SO101/Reviews.md#review-1) · [Station log](../SO101/Handoff.md)

Read alternate frames of that same movement. Write down when the evidence leaves two motions possible.

**Semester reading** · [4–6](Sampling.pdf#page=4) · [12](Sampling.pdf#page=12)

<details>
<summary>Optional practice with an assistant</summary>

Ask for two ways to timestamp camera and joint observations. Remove a sample in a copy. Show how a plausible position can be paired with the wrong image.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

A strobe flashed 25 times a second as a ball bounced. The photograph records positions. Any curve through them is partly our own work.

Open [Sampling.pdf](Sampling.pdf). This chapter follows a small hinge oscillation from a clocked voltage reading to a reconstructed motion. The two candidate frequencies are 8 Hz and 42 Hz. All three runs are synthetic.

## A first experiment

Download [Sampling.html](Sampling.html) and open it locally. The circles and diamonds initially coincide. Sketch the motion before selecting **Show continuous motion**. Try a phase of 30° for the slower swing and reverse the phase of the faster one. Choose **Change the clock** and inspect sample 3 at 60 Hz.

## Study guide

| Time | Work | Evidence to keep |
|---|---|---|
| 20 min | Slides 1–6 and the offline experiment | Two motions through the same six samples |
| 45 min | Slides 7–14 | A proof of the ambiguity and an experiment to separate the candidates |
| 35 min | Slides 15–18 | Two estimates of the effect of timing error |
| 45 min | Slides 19–23 | A filter that meets the two gain targets and a reason to place it before sampling |
| 30 min | Slides 24–26 | Three answers at 10 ms, with the assumptions behind them |
| 60 min | Slides 27–29 and [Lab.pdf](Lab.pdf), pages 1–2 | A prediction for a new run and a decision using the original times |
| 60 min | Lab page 3 and [Solutions.pdf](Solutions.pdf) | A revised measurement plan |

## Make a prediction first

Start with [Run A](run_A.csv). Write both predictions for your chosen time before opening [Run B](run_B.csv). On [Run C](run_C.csv), compare a calculation based on the row number with one using the actual acquisition time. Both endpoints of the nominal interval are included. The [notebook](Lab.ipynb) uses standard Python and expects the CSV files in its own directory. The lab also gives a paper route.

Finish with the [Studio I project](Project.md). Its review combines this record with the load, mounting and filtering decisions from Chapters 1–3.

## Photographs

- Slide 1 · [The Horse in Motion](https://commons.wikimedia.org/wiki/File:The_Horse_in_Motion_high_res.jpg) by Eadweard Muybridge, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/) (via Wikimedia Commons). [Included copy](gallop.jpg) at presentation resolution. Read the sequence for changes in contact. Use the separate ball photograph on slide 2 for the timed calculation.
- Slide 2 · [Bouncing ball](strobe.jpg), [MichaelMaggs, edited by Richard Bartz](https://commons.wikimedia.org/wiki/File:Bouncing_ball_strobe_edit.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Published edit shown at reduced resolution.

[Next chapter · Needs and Specifications](../Chapter05/README.md) · [Reading guide](../Readings.md) · [Course map](../README.md)
