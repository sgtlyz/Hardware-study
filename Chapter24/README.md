# 24 · Expressing Engineering Intent

**[SO-101](../SO101/README.md) · Defend a camera-guided pick**

Commission a bounded sorting brief with two stations and one tray. Keep a distractor and a no-move case private. State what changes would invalidate the recorded routes.

Keep 24-intent with the assistant's [pick review](../SO101/pick-review/SKILL.md), your independent check and the decision. [Studio 6](../SO101/Reviews.md#review-6) gives the physical evidence to bring.

**A brief for one pick · [Slides 35–43](Intent.pdf#page=35) · [Lab page 6](Lab.pdf#page=6)**

Write a job that an assistant can challenge. Give the reviewer a near miss that the text has to resolve without opening the route editor. Pause on slide 41 and try the last lab page before reading the solution.

The technician has one retrieval left. Jo has a list of runs with high readings. Sam has a longer list of clips worth keeping. They were given exactly the same sentence.

> Flag any alignment run where the cup dropped more than 900 micrometres. Use only the saved record.

This chapter opens Studio VI. You will commission a small program, decide which differences between implementations are acceptable and amend the brief when the cost of a choice becomes clear. Keep the original wording and both replies. All records are synthetic. You need a pencil and no purchases, accounts, hardware or personal data.

## Two sittings

Open [Intent.pdf](Intent.pdf) and [Lab.pdf](Lab.pdf). If you are returning after a break, Mara agreed to an inspection of the saved record and declined another session. Setup A is alignment beside a shelf. B is a landing over a pad.

| Time | Work | What to keep |
|---|---|---|
| 20 min | Slides 1–8 and page 1. Pause at slide 3. | Two headings and two possible histories |
| 25 min | Slides 9–15 and page 2. Pause at slide 13. | Bounds you can attain and one claim you cannot make |
| 35 min | Slides 16–22 and page 3. Try question 8 before slide 18. | A sharp step limit and your own first request |
| 35 min | Slides 23–27 and page 4. Compare with [Brief.md](Brief.md) and [the paper replies](Practice.md). | A signed brief, a fresh test and its failure condition |
| 25 min | [Trial.pdf](Trial.pdf) and page 5. Cover the lower note until question 16 is finished. | Both original assessments and an amendment |
| 20 min | Slides 28–34, [worked review](Review.md) and [handoff](Handoff.md) | Score out of 40 and one failure to preserve in Chapter 25 |

**Stop after slide 27.** Sign page 4 before opening the trial, the reserved CSV, the worked review or the handoff. The two halves of the trial use the same evidence. The second half changes what the technician needs from it.

## Commission a build

Start with the one sentence above. Ask an assistant to predict two plausible outputs for the same incomplete row. Decide what a flag should mean. Give the builder only your version of [the commission](Brief.md) and [practice.csv](practice.csv). Keep the private example and grading rule yourself. If working alone, use Jo and Sam for the first exchange and the two supplied implementations for comparison.

[Bench.html](Bench.html) runs offline after extraction. Start with Ink. Record a prediction and select **Erase one slot** at 50 ms. Predict again. A copy of each input and both replies stays in the current tab. Save the JSON before closing. Enter only the eight plain fields for a new row. After the paper trial, try the same row under both versions.

The optional [Python runner](assess.py) needs only the standard library. Run in Chapter24. The last two commands disclose reserved material.

~~~sh
python assess.py
python assess.py --row "Spare,A,um,820,845,?,865,880"
python assess.py --file copy.csv
python assess.py --reveal --builder west
python assess.py --reveal --builder west --version v2
~~~

The two implementations share an error model. Neither can check that a marker stayed fixed, recover an image, infer consent or establish the trajectory between samples. The offline desk does not grade free text. Use the rubric to evaluate the reasoning.

## Photographs and reading

- Slide 1 · [MotionCapture.jpg](https://commons.wikimedia.org/wiki/File:MotionCapture.jpg) by T-tus at English Wikipedia, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [Included copy](markers.png), reproduced in PNG. Trace a marker from the performer to the display and consider what a row of coordinates leaves out.
- Slide 5 · [LightBeamTiming.jpg](https://commons.wikimedia.org/wiki/File:LightBeamTiming.jpg) by Andrew Hecker, 2007 Pan American Games, released into the public domain by the author. [Preview](beam.jpg). The single-beam example is hypothetical.
- Slide 15 · [GaugePlugThreadGoNoGo.jpg](https://commons.wikimedia.org/wiki/File:GaugePlugThreadGoNoGo.jpg) by Glenn McKechnie, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [Preview](gauge.jpg). Compare the two ends of the lower gauge. No workpiece is shown.

The photographs come from Wikimedia Commons. The last two are reduced-resolution copies. The [reading guide](../Readings.md#24--expressing-engineering-intent) connects the exercise to Zave and Jackson, MIT 6.102 and NASA's requirements checklist.

[Chapter 23](../Chapter23/README.md) · [Continue to Chapter 25](../Chapter25/README.md) · [Lecture source](Intent.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
