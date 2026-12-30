# 18 · Actuation and Physical Interaction

[Week 10](../SO101/Study.md#week-10) · [Review 4](../SO101/Reviews.md#review-4) · [Station log](../SO101/Handoff.md)

Use the shaft mark from the film to challenge the encoder count. Resolve disagreement before relying on the error score.

**Semester reading** · [49–52](Actuation.pdf#page=49)

<details>
<summary>Optional practice with an assistant</summary>

**From current to shaft motion · [Slides 38–54](Actuation.pdf#page=38) · [Lab page 6](Lab.pdf#page=6)** · Pause at 52

Request two interpretations of twelve counts per turn. Commission the guarded pulse and fixed-duty tests. Compare the encoder integral with a film of the marked shaft.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

<details>
<summary>Optional motor board studio</summary>

**The second motor board · [Slides 55–64](Actuation.pdf#page=55) · [Board worksheet 2](../MotorBoard/Lab.pdf#page=2)**

Keep V1. Trace the [KiCad circuit](../MotorBoard/Driver/Circuit.pdf) and propose one change to the [layout](../MotorBoard/Driver/README.md). The [bare board view](../MotorBoard/Driver/Top.png) on slide 55 is a KiCad render of the course R0 artwork. Stop on slide 63 and commit to a verdict before the [comparison](../MotorBoard/Bench.md). Record an unbuilt V2 as a design review only.

</details>

## Optional full chapter

A drive passes the first demonstration. Then someone unplugs it and the arm makes exactly the same movement. The test fixture has been doing whatever work the drive left undone.

Mara is lowering the weight of a mug onto a shelf. She wants the assistance to fade as the shelf takes the load. On this week's virtual bench we can measure how much help the drive actually supplies and how hard the fixture has to push back. A geared motor and a pneumatic cylinder each get a turn.

Open [Actuation.pdf](Actuation.pdf) and [Lab.pdf](Lab.pdf). The printed records are enough for the entire lab. No purchases, account, powered equipment or person wearing a prototype are needed. The optional sketch reuses the ideas from [Chapter 7](../Chapter07/README.md).

## Two sittings

| Time | Work | Keep |
|---|---|---|
| 25 min | Slides 1–6 and page 1 | A signed torque balance and a disconnected baseline |
| 40 min | Slides 7–12 and page 2 | Two torque–speed curves, a heat budget and one missing dynamic effect |
| 50 min | Slides 13–24 and page 3 | A measured moment arm, a pressure trace and a release time |
| Optional 15 min | Slide 25 or the CAD sketch on page 3 | A second way to check the work or geometry |
| 35 min | Slides 26–28 and page 4, then slides 29–30 | A decision, a limit on that claim and a test that could overturn it |
| 55 min | [Trial.pdf](Trial.pdf) and page 5 | A counterexample, a revised gear range and a handoff |
| 30 min | Slides 31–37 and [Review.md](Review.md) | A mark out of 40 and a fresh test for the next design |

**Stop at slide 30.** Sign page 4 before reading the second workload. Keep this decision in the record even if you design a better gearbox five minutes later.

## What changed since Chapter 17

The last [feedback experiment](../Chapter17/README.md) followed the motion produced by a delayed command. Here we prescribe the motion and ask what output a drive can supply. We measure angle upward from horizontal, give both drives the same known opposing load and remove the network delay. A 50 ms interval now resolves the actuator model. The original 20 ms controller and the two drives have yet to be tested together.

The moving pin sits 20 mm from the hinge. Its vertical displacement is the stroke of an ideal guided carriage. From the slope of that displacement you can predict how rod force becomes joint torque. For the motor, a change in reduction affects the current required, the voltage available at speed and the reflected inertia. A reviewer has to decide how much each of those costs matters for the task.

## Try it four ways

**Paper.** Work the disconnected case, the two motor currents and one air interval by hand. Page 4 gives the rest of the public results. Cover the bottom of the trial sheet until you have made your predictions.

**Browser.** Extract the archive and open [Bench.html](Bench.html) locally. Start with *handoff* on Air. Inspect 200 and 300 ms, then select M40. Compare torque and fixture work. In *reach*, change only the starting angle. In *full*, increase the step until the ranking changes. The starred motor is a redesign. Move the ratio slider to explore it after keeping your first results.

The cursor shows the new command at a boundary. Dots record the preceding endpoint. At 400 ms the cursor shows the final endpoint. The pause button uses the start of the selected interval, and the menu can remove a pause. Only pauses through 300 ms leave time for the residual test. Reset restores the selected case and keeps your chosen drive. The page contains only public data and saves nothing.

**Builder.** Give a classmate or AI a new folder with only [Brief.md](Brief.md) and [practice.csv](practice.csv). Ask for signed work and the two sides of each command change. Inspect an intermediate result before accepting the summary. Keep the second workload, grading key and permission to revise the test on your side.

**Python.** The [reference program](drive.py) uses the Python 3 standard library. Run from Chapter18. The first three commands use public data or your edited copy. Save the last two for after page 5. They include [challenge.csv](challenge.csv).

~~~console
python drive.py
python drive.py --plan air --trace
python drive.py --file copy.csv --plan M40
python drive.py --reveal
python drive.py --gear 24 --reveal
~~~

The air replay integrates work exactly in Python. The browser checks it by numerical quadrature. A dash marks a quantity that does not apply. The motor heat column covers winding loss only. A comparison of total energy would need a supply model, compressor, valves, leakage and preparation cost.

## Evidence and photographs

The [reading guide](../Readings.md#18--actuation-and-physical-interaction) connects this exercise to motor circuits, gearing, virtual work and pneumatic dynamics. The constants, pressure law and tolerances are invented for the classroom. None are specifications of the equipment pictured. We have no physical measurements of interruption, interaction or support on a person.

- Slide 1 · [Load cell from a digital scale](https://commons.wikimedia.org/wiki/File:Load_Cell_Sensor_Module_from_a_Digital_Weighing_Scale_02.jpg) by Gannu03, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](load-cell.jpg) at presentation resolution. A scale under the mug could reveal when the shelf begins to carry the load.
- Slide 7 · [Open reduction gearbox](https://commons.wikimedia.org/wiki/File:Reduction_gear_%28opened%29.JPG) by S.J. de Waard, [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) (via Wikimedia Commons). [Included copy](gearbox.jpg) at presentation resolution. Trace one gear mesh. The pictured gearbox supplies no numerical ratios for this exercise.
- Slide 13 uses [Festo History Pneumatics](https://commons.wikimedia.org/wiki/File:Festo_History_Pneumatics.jpg) by Festo (Unternehmen), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [500 px preview](cylinder.jpg) shows a double-acting type DV cylinder.

Keep the interruption time, delivered torque and fixture reaction for [Chapter 19 · Human–Machine Agency](../Chapter19/README.md). Name the intended replacement for the fixture before anyone assumes the wearer can do its job.

[Chapter 17](../Chapter17/README.md) · [Lecture source](Actuation.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
