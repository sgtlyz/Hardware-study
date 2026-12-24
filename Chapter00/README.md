# Hardware Systems · Introduction

[Engineering Judgment](EngineeringJudgment.pdf) introduces the course through a small dispute about the travel of a hinge. The team has a working instrument and a passing grade. Before anyone signs a report, the team needs to know what that grade means.

| Slides | A place to pause |
|---|---|
| 1–4 | Pick a project you would like to direct. Name one technical choice you would want to understand before approving it. |
| 5–9 | Construct a rival account of the display readings. Consider what changes when the shop takes up a simpler gauge. |
| 10–14 | Mark the decision hidden inside a proposed interface. Draft the instruction you would give an AI assistant. |
| 15–16 | Decide what someone else should be able to reproduce. Start [Studio 01](../Studio01/README.md). |

## From the lecture to the shop

Slide 7 breaks the displayed change into motion and mounting error. In [the case, pages 3–4](../Studio01/Case.pdf#page=3), work out how the instrument could separate the two. Fit a correction, commit to a prediction and test it at an angle you kept out of the fit. The last page carries the same reasoning into a motion log.

## Read after the case

- [Philosophy of Technology](https://plato.stanford.edu/entries/technology/), sections 2.3 and 3.1.2. Identify a value judgment that entered the design before the technician took a reading.
- [Dewey’s Moral Philosophy](https://plato.stanford.edu/entries/dewey-moral/), section 3, on means and ends. Trace how adopting a gauge might alter what the team means by a good inspection.
- [NIST on metrological traceability](https://www.nist.gov/metrology/metrological-traceability), FAQ 5.1.4. Try defending the old 3° limit to a person who has to decide whether a part fits.

## Earlier edition

[Introduction.pdf](Introduction.pdf) preserves the original syllabus as a historical document. Its chapter sequence has been retired. The limits on slide 12 were classroom targets. Studio 01 examines whether they justify a different decision. Use the [current course map](../README.md) to plan your study.

## Rebuilding the slides

Keep `assembly.jpg` and `bracket.jpg` beside [EngineeringJudgment.tex](EngineeringJudgment.tex). Run `xelatex EngineeringJudgment.tex` twice from this directory with Beamer, Latin Modern, TikZ and booktabs installed. The historical source uses all four images.

## Photograph credits

SparkFun Electronics, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Images are unchanged and scaled for the slides. [Licensing statement](https://news.sparkfun.com/735).

- Slide 1 · [Pi Zero pan-tilt camera assembly](https://learn.sparkfun.com/tutorials/setting-up-the-pi-zero-wireless-pan-tilt-camera/all)
- Slide 8 · [Pan-tilt bracket kit](https://www.sparkfun.com/pan-tilt-bracket-kit-multi-attachment.html)
- The earlier edition also includes the [ISM330DHCX inertial measurement unit](https://www.sparkfun.com/sparkfun-6dof-imu-breakout-ism330dhcx-qwiic.html) and [metal gearmotor with encoder](https://www.sparkfun.com/metal-gearmotor-with-encoder-12v-9-7-1.html).
