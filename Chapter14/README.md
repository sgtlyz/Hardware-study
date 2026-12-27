# 14 · Abstraction and Decomposition

**[Single motor](../Workshop/README.md) · Close the loop on a separate motor**

Commission two separate pin and power maps. Trace the ESP32 and bridge wiring against the [motor guide](../Workshop/Guide.pdf) and the follower bus against the arm manual. Check both with power absent.

Keep 14-interfaces with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 4](../SO101/Reviews.md#review-4) gives the physical evidence to bring.

**Two meanings of drive · [Slides 34–50](Interfaces.pdf#page=34) · [Lab page 6](Lab.pdf#page=6)**

Trace the independent PWM bench and the follower bus on separate drawings. Label every conversion from software units to a physical observation. Pause on slide 48 and try the last lab page before reading the solution.

There is a pale ring in the cardboard where the old washer sat. Mara has already put the pin back. On the laptop, a calculation started before the change has just finished.

The number is right for the arm she took apart.

Start with [Interfaces.pdf](Interfaces.pdf) and [Lab.pdf](Lab.pdf). **Stop at slide 27.** Keep the reserved trial, worked review and remaining slides closed until you have signed lab page 4. Allow about 3½ hours. No new purchases, software installation or physical tests are required.

## Back at the drawing board

This chapter opens Studio IV, *Authority and Interfaces*. In the [Studio III review](../Chapter13/Project.md) an old record for A had a forecast. The record for a replacement washer had no supporting observation. This time you decide how to keep a receiver from confusing those records.

A dot sits 100 mm to the right of a fixed pin. B30 means one coin 75 mm right and a packet of three centred 30 mm left. A release starts level and still. G1 is the fitted formula from [Chapter 13](../Chapter13/Review.md). At B30 it predicted a downward drop of 1.78815 mm in 80 ms. The inspection line is 1.90 mm. G1 failed on the earlier remount. Use its original synthetic A setup for a software comparison only.

## Two sittings

| Time | Read and do | Keep |
|---|---|---|
| 30 min | Slides 1–9 and lab page 1 | Two histories that reach the same screen but demand different decisions |
| 40 min | Slides 10–18 and page 2 | A sketch showing the ruler origin, a replacement test and a release ticket |
| 35 min | Slides 19–24 and page 3 | Every view of the public event log and a calculation with two clocks |
| 35 min | Slides 25–27, page 4 and the offline experiment | Your first design, three attempts to break it and two signed obligations |
| 35 min | [Trial.pdf](Trial.pdf) and page 5 | A publication ledger from the reserved installation |
| 35 min | Slides 28–33 and [Review.md](Review.md) | A score out of 40, a counterexample and an allocation proposal for Chapter 15 |

For a physical reminder, put a prediction on a paper tag beside the pin of your [Chapter 08 arm](../Chapter08/Build.pdf). Have the next installer remove the tag before changing the setup. You can try the same handoff with a sketch. Ask what the reader will see if the installer forgets. The timing exercise is entirely synthetic. The 60 ms lead is a classroom design choice.

## Run the experiment

**Paper.** The [commission](Brief.md) contains the rules. The practice events are printed on page 3. Keep only the latest eligible ticket. Cross it out when it expires, even if there is no new answer.

**Browser.** Extract the archive and open [Bench.html](Bench.html) locally. Read the two displays at 22, 23 and 35 ms. Move the first reply to 24 ms. Restore the original run before trying each fault on page 4. Then put a pause at 30 ms and inspect the very next millisecond. The page includes the public record only. A reply at an existing tick replaces that tick.

**AI commission.** Give a builder a separate folder containing only [Brief.md](Brief.md) and [practice.csv](practice.csv). Keep the second record, program, worked solution and slides to yourself. A hand-written procedure is equally acceptable. Ask the builder for the actual output, including any brief extra publication.

**Python.** The reference [screen.py](screen.py) uses the Python 3 standard library. Run the first line from Chapter14 to check the public log. Use the second only after the trial. The default command leaves [challenge.csv](challenge.csv) unopened.

~~~console
python screen.py
python screen.py --reveal
~~~

For another experiment, make a copy of the practice CSV, change one thing and use `python screen.py --trace copy.csv`. Keep the file sorted. For a delay to 24 ms, move the row past both ticks. The program checks the whole input for structural errors before replay. It reports one view per event time. Add a tick to ask about an idle instant. A real display would need a timer or a fresh check on every read.

Take the last test from page 5 into [Chapter 15 · Computation in the Physical World](../Chapter15/README.md). At 7 ms a number appears. At 8 ms the laptop stops updating for 200 ms.

## Photographs

- Slide 1 shows [Plain washer1](https://commons.wikimedia.org/wiki/File:Plain_washer1.jpg) by Tiesse, released into the public domain by the photographer. It illustrates the part type. [Local image](washer.jpg)
- Slide 9 shows [Mars Climate Orbiter during tests](https://commons.wikimedia.org/wiki/File:Mars_Climate_Orbiter_during_tests.jpg), NASA, GPN-2000-000498, public domain. The picture shows an acoustic test. The interface error discussed in class occurred in ground software. The [reading guide](../Readings.md) points to the investigation. [Local image](orbiter.jpg)
- Slide 12 · [Scale on a vernier caliper](https://commons.wikimedia.org/wiki/File:Scale_on_vernier_caliper_DSC01343.JPG) by Peter Southwood, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](vernier.jpg) at presentation resolution. Find the fixed and moving zeros before deciding how to interpret a reported length.

[Lecture source](Interfaces.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
