# 23 · Safety, Ethics and Responsibility

**[SO-101](../SO101/README.md) · Find a failed grasp**

Ask for stop and restart rules. With energy isolated, rehearse loss of support and a shifted clamp. Name who inspects the arm and who can permit a fresh cycle.

Keep 23-stop with the assistant's [pick review](../SO101/pick-review/SKILL.md), your independent check and the decision. [Studio 5](../SO101/Reviews.md#review-5) gives the physical evidence to bring.

**After a stop · [Slides 36–41](Responsibility.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)**

Rehearse the handoff on an isolated, supported rig. Assign responsibility for restoring the fixture and authorizing a fresh trial. Pause on slide 39 and try the last lab page before reading the solution.

At 3:20 Mara puts the mug down. She is willing to let the team inspect the saved trace. She is done for the day. The technician has a fix and the chair has a booking until four.

Open [Responsibility.pdf](Responsibility.pdf) and [Lab.pdf](Lab.pdf). Bring two sheets of paper or a notebook. A pencil is enough. All arm records and meetings in the shop are fictional. Nothing here requires a purchase, personal data, a device, or a trial with a person.

By the end you should be able to trace an unwanted command past a working pause control, bound the order of two events, write a restart rule and explain whose authority the rule assumes. Keep an objection on the record even when the calculation passes.

## Work in two sittings

| Time | Reading and work | Keep |
|---|---|---|
| 20 min | Slides 1–4 and lab page 1 | The part of Elm's report you can still sign |
| 35 min | Slides 5–12 and page 2 | Two histories for one pair of clock readings and the missing observation |
| 25 min | Slides 13–18 and question 8 | A briefing that preserves disagreement |
| 45 min | Slides 19–26 and pages 3–4 | An event ledger, a rival policy and your signed rule |
| 30 min | [Trial.pdf](Trial.pdf) and page 5 | Both versions of a decision after a witness changes their account |
| 25 min | Slides 27–35 and [Review.md](Review.md) | Your mark out of 40 and a decision someone else can challenge |

**Stop after slide 26.** Complete page 4 before opening the trial or the worked review. Cover the lower section of the trial until question 14 is done. Give an assistant only [Brief.md](Brief.md) and [practice.csv](practice.csv). A preview of the later slides or the reserved CSV would disclose the test.

Allow a further 60–90 minutes for the [Studio V review](Project.md). The project uses a different incident. Leave its envelope closed until you have made the first recommendation.

## A small experiment

Open [Bench.html](Bench.html) in a browser after extracting the folder. Change the indicated commit from 95 to 94 ms. Keep that time and change the recorder position. Write down the two different reasons a reviewer might withhold a signature.

Try *clear* and *tie*. Keep a prediction before stepping through each ticket. The clock illustration and the ticket run separately. **Use this time in a new example** connects them. With a blind recorder that example adds F to invalidate the packet. For other cases you decide when to record the discovery. Download the visible record before closing or clearing the page. No network or automatic storage is used.

The optional [Python replay](replay.py) uses only the standard library. Run these commands inside Chapter23. The fourth line opens reserved material.

```sh
python replay.py
python replay.py --case repair --trace
python replay.py --events "H V1A:94 Y1 C1 H+G1" --trace
python replay.py --reveal --case offer --trace
```

For a fresh file use `python replay.py --file copy.csv --trace`. See the [event grammar](Brief.md). The clerk accepts the packet description as given and cannot verify who spoke, how a clock was calibrated or where a probe sat. A printed start means that the fictional rule admitted a request. Neither program issues a command or an authorization.

## Photographs and sources

- Slide 1 · [Emergency stop button on a Haas CNC](https://commons.wikimedia.org/wiki/File:Emergency_stop_button_on_a_HAAS_CNC.jpg) by Flygklubben, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Preview](stop.jpg). The panel makes the stop control visible. It cannot establish who may resume work.
- Slide 13 · [STS51L-10144 black smoke](https://commons.wikimedia.org/wiki/File:STS51L-10144_black_smoke.jpg), photograph by NASA, derived image by Bcs78 at Hungarian Wikipedia, public domain in the US. [Included image](smoke.png) with the published arrows. The observation at liftoff was unavailable during the previous evening's debate.
- Slide 15 · [Artemis I Flight Readiness Review](https://commons.wikimedia.org/wiki/File:Artemis_I_Flight_Readiness_Review_%28KSC-20220822-PH-KLS02_0030%29.jpeg), NASA/Kim Shiflett, August 22, 2022, public domain in the US. [Preview](review.jpg). The meeting concerns Artemis I. Our proposed briefing is an exercise.

Copies from Wikimedia Commons are scaled to fit. The [reading guide](../Readings.md#23--safety-ethics-and-responsibility) distinguishes historical evidence, ethical principles and the policy invented here.

[Chapter 22](../Chapter22/README.md) · [Continue to Chapter 24](../Chapter24/README.md) · [Lecture source](Responsibility.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
