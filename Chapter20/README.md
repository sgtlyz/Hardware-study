# 20 · Failure as a Source of Knowledge

[Week 11](../SO101/Study.md#week-11) · [Review 5](../SO101/Reviews.md#review-5) · [Station log](../SO101/Handoff.md)

Return to the tray. Find the first instant the evidence allows you to distinguish an empty grasp from a later drop.

**Semester reading** · [36–39](Failure.pdf#page=36)

<details>
<summary>Optional practice with an assistant</summary>

**An empty grasp · [Slides 36–41](Failure.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)** · Pause at 39

Ask for a fault tree for an empty grasp. Remove a camera frame in replay, compare three plausible causes and locate one that joint angles alone cannot distinguish.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

## Optional full chapter

A repair ticket comes in with a familiar complaint. Mara pressed pause. The support eased off and then began to help again. The shop has seen this once already. The first technician found that the control process forgot the pause when it restarted.

Someone has penciled the same explanation onto the new ticket. This time the record that identified the writer is missing.

This chapter opens Studio V, *Failure and Responsibility*. You will reproduce the symptom in several ways, spend a small experimental budget on telling them apart and decide what to do when the available explanations run out. You will also give a builder a test that a permanently disabled controller cannot pass.

Open [Failure.pdf](Failure.pdf) and [Lab.pdf](Lab.pdf). The printed route is complete. Everything is synthetic. No purchase, account, electronics or human trial is needed.

## Two sittings

| Time | Work | Keep |
|---|---|---|
| 30 min | Slides 1–8 and lab page 1 | A repair ticket with separate observations and hypotheses |
| 45 min | Slides 9–12 and page 2 | One reconstructed interval and a bound on measurement error |
| 50 min | Slides 13–14, then question 7 before slide 15 | A signed prediction table and a choice of two experiments |
| 30 min | Slides 15–22 and the rest of page 3 | A comparison that exposes a hidden fault |
| 35 min | Slides 23–27 and page 4 | A recovery choice and a reason to withdraw it |
| 45 min | [Trial.pdf](Trial.pdf) and page 5 | Diagnoses for five units, plus four tests of a repair |
| 20 min | Slides 28–35 and [Review.md](Review.md) | A mark out of 40 and the next experiment |

**Stop at slide 14 to design your tests and at slide 27 to sign the repair order.** Keep the lower half of the independent trial covered while predicting the four new runs. If you know the answers, change the restart time or remove one recorded bit and write a new prediction.

## Returning after a break

The [previous incident](../Chapter19/Incident.md) established what happened to the first unit. Its worker proposes a torque every 20 ms. The reply arrives one tick later. The local gate decides whether it can reach the drive. A pause should persist until a new grant. Only a sample taken at or after that grant may be used to resume. Through all of this the worker continues calculating.

On the second unit we also consider a service connection that might carry a proposal around the gate. In the exercise you can disable just that path. You can also make the gate hear a second pause. Keep the worker running during both experiments. Turning off the entire system would leave you with very little to diagnose.

## A blind test and an open bench

Extract the archive and open [Bench.html](Bench.html) locally. The short exercise at the top draws a hidden unit. Each test restores its original conditions. You can spend two runs, select a diagnosis and choose **Check evidence**. A lucky guess can still leave two explanations standing. **New unit** starts another round. The lower controls have no effect on the hidden unit.

The open bench starts on a known bypass fault. Look at the gate and the drive side by side. Change the fault to state loss and inspect the same instant. Now add a second pause. The orange line marks restart, the dark dot marks the selected observation and the shaded time shows when Mara has withdrawn permission. The acceptance bit is read one tick after restart. The log lets you inspect every other decision as well.

Select *Return* to compare recoveries, then change the grant time or drop one reply. The recovery table counts actual writes during a pause, earlier samples accepted at a grant and eligible replies refused. The inspection bit alone cannot tell you whether the run met the agreement. The page works offline and retains no data after closing.

## Commission the replay

Give a classmate or AI assistant just [Brief.md](Brief.md) and [practice.csv](practice.csv) in a separate folder. Keep the independent evidence out of that folder. Ask for one test of the model itself, including an observation that would leave no matching explanation. The printed records on pages 2 and 4 let you audit the same work on paper.

The supplied [replay.py](replay.py) uses the Python 3 standard library. From this chapter's directory run

```sh
python replay.py
python replay.py --case press --model S --trace
python replay.py --case return --model SB --repair rearm --trace
```

After your prediction on page 3, use `python replay.py --diagnose "1??0"` for a partial record in Original, Press, Cut, Joint order. Quote the symbols so the shell leaves them alone. Use `--file copy.csv` to try an edited copy of the public inputs.

After page 5, run `python replay.py --reveal --model SB --repair rearm`. The program first interprets [challenge.csv](challenge.csv) using the original fault models. It then applies the selected recovery to the public cases and [stress.csv](stress.csv). Change the recovery to `lock` to compare service. A dash means the record contains no qualifying write. Check how many chances it had.

## Reading and image credits

The [reading guide](../Readings.md#20--failure-as-a-source-of-knowledge) connects the lab to MIT 6.033, the Hubble optical investigation and the NIST engineering statistics handbook. The photographs provide context. The torque records, units returned for review and service path were invented for the course.

- Slide 1 · [Hands-free oscilloscope probes on a circuit board](https://commons.wikimedia.org/wiki/File:PCBite_handsfree_oscilloscope_probes_measuring_a_circuit_board.jpg) by Sensepeek AB, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](probes.jpg) at presentation resolution. Choose probe locations that could distinguish a retained command from a bypass.
- Slide 6 · [Nucleo board](https://commons.wikimedia.org/wiki/File:Nucleo-board.jpg) by Avandalen, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](controller.png) at presentation resolution. The board is an example of a controller. Neither fault is attributed to it.
- Slide 7 uses NASA's [Working on Hubble’s Main Mirror (1990)](https://science.nasa.gov/asset/hubble/working-on-hubbles-main-mirror-1990/), [256 px preview](mirror.png). The photograph shows the mirror. The spacing discrepancy was in a test instrument.

Take your failure record, two nearby settings and one untested assumption into [Chapter 21 · Robustness and Reliability](../Chapter21/README.md).

[Chapter 19](../Chapter19/README.md) · [Lecture source](Failure.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
