# Hardware Systems · Chapter 0
## Introduction

The course project is a small instrument that measures the angle between two hinged arms. A scale on the hinge gives you a reference. You can compare the sensor readings with that scale before and after you take the instrument apart.

[Open the lecture](Introduction.pdf) for a tour of the apparatus, the six parts of the course and the final handoff test. Slide 2 shows one reason the design of the sensor mount matters.

| Slides | What to look for |
|---|---|
| 2–3 | The joint, the instrument and the test fixture |
| 4–10 | How the six parts of the course fit together, with all 26 planned chapters |
| 11–12 | Why a correct average can hide a problem, and how to test a rebuild |
| 13–14 | What you can do independently and which claims need bench evidence |
| 15–16 | Time, prerequisites and the first measurement problem |

The numerical limits are design targets for the class. Slide 11 uses illustrative readings. The photographs show examples of hardware you may encounter. You can start Chapter 1 without ordering any of it.

## Rebuilding the slides

Keep the four images beside `Introduction.tex`. Run `xelatex Introduction.tex` twice from this folder with a current LaTeX installation that includes Beamer, Latin Modern, TikZ and booktabs. All diagrams are drawn in the source.

## Photograph credits

SparkFun Electronics, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The photographs are included unchanged and scaled to fit the slides. [SparkFun's licensing statement](https://news.sparkfun.com/735).

- Slide 1 · [Pi Zero pan-tilt camera assembly](https://learn.sparkfun.com/tutorials/setting-up-the-pi-zero-wireless-pan-tilt-camera/all)
- Slide 6 · [ISM330DHCX inertial measurement unit](https://www.sparkfun.com/sparkfun-6dof-imu-breakout-ism330dhcx-qwiic.html)
- Slide 7 · [Pan-tilt bracket kit](https://www.sparkfun.com/pan-tilt-bracket-kit-multi-attachment.html)
- Slide 8 · [Metal gearmotor with encoder](https://www.sparkfun.com/metal-gearmotor-with-encoder-12v-9-7-1.html)
