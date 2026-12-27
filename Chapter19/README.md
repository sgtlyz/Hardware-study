# 19 · Human–Machine Agency

**[Single motor](../Workshop/README.md) · Close the loop on a separate motor**

Request a comparison of fixed, P and PI at the second speed. Freeze settings before testing. Measure release separately. Explain what the SO-101 position interface hides from this test.

Keep 19-loop with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 4](../SO101/Reviews.md#review-4) gives the physical evidence to bring.

**Who can stop the loop · [Slides 36–52](Agency.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)**

Design an eighteen-run comparison and audit a release that arrives between two scheduled updates. Keep the motion decision separate from the performance score. Pause on slide 50 and try the last lab page before reading the solution.

Mara presses pause while lowering a mug. The word *Paused* appears. Twenty milliseconds later the support starts lifting harder. The builder points to a graph. The mug stayed closer to its mark than in any of the other trials.

Here you get the graph, the button history and the record of each decision at the drive. Keep the three beside each other. By the end you should be able to specify who can resume assistance, prove a small claim about that permission and tell Mara what the machine is still doing while the screen says *Paused*.

Start with [Agency.pdf](Agency.pdf) and [Lab.pdf](Lab.pdf). The entire chapter works on paper. The two optional replays work offline. There is nothing to buy or attach to a person.

## Two sittings

| Time | Read and do | Keep |
|---|---|---|
| 25 min | Slides 1–6 and lab page 1 | A drawing with a single final writer and two lines for the display |
| 45 min | Slides 7–12 and page 2 | Two calculations for the same 20 ms interval |
| 55 min | Slides 13–24 and page 3 | A pair of histories, a permission rule and the assumptions behind it |
| 40 min | Slide 25 and page 4, then slides 26–27 | A signed choice and a prediction that could defeat it |
| 55 min | [Trial.pdf](Trial.pdf) and page 5 | A hand calculation for the first disagreement and a verdict for each interruption |
| 25 min | Slides 28–35 and [Review.md](Review.md) | Your mark out of 40 and one change to the instructions |

**Stop at slide 27.** Cover the lower part of the trial sheet while making your predictions. If you have seen the trial, change one event yourself and predict its consequences before replaying it. Save the [Studio IV review](Project.md) for a separate 60–120 minutes. Its [incident record](Incident.md) stays closed until you have signed the studio prediction.

## The hinge on this bench

In [Chapter 18](../Chapter18/README.md) the fixture could carry the difference between the load and the drive output. Remove it. Here the unbalanced torque moves the hinge. We retain the viscous hinge from [Chapter 17](../Chapter17/README.md), give the remote calculation one tick to return and allow only upward assistance. Downward error is positive.

The public case named *motor* is the zero response-time limit. It leaves out all the gearing, current and thermal limits that mattered last time. The other cases use a single exponential response. The numbers illustrate causation in a model. They tell us nothing about whether Mara could comfortably take the load.

## Choose a way to replay the experiment

**Paper.** Use slide 25 for the inputs and lab page 4 for the builder's report. Reproduce one row by counting opportunities to write. Use page 2 for the motion. The trial sheet provides the remaining long sums.

**Browser.** Extract the folder and open [Bench.html](Bench.html) locally. On *Hold*, step back to tick 4 and forward to 5. Switch between Tap and Fresh without moving the cursor. Compare the request with the torque just before and after that interval. Switch the chart to *Angle* to compare the four hinges. Identical curves can hide behind one another. Open the decision log to inspect the samples.

The checkboxes change events at the selected tick. A missing arrival at 10 removes the reply from sample 9. The graph still shows what the hinge did at 10. Reset restores the original inputs. Moving to another case discards edits. The page includes only the six public cases and sends nothing anywhere.

**Builder.** Put just [Brief.md](Brief.md) and [practice.csv](practice.csv) in a new folder for a classmate or an AI assistant. Ask for a replay and an argument for a policy. Keep your signed prediction, the reviewer cases and the supplied solution outside that folder. Compare the first decision where you disagree before comparing averages.

**Python.** With Python 3, run these commands from this chapter's directory. The supplied [agency.py](agency.py) needs only the standard library.

```sh
python agency.py
python agency.py --policy fresh --trace
```

To invent a test, duplicate the public CSV as `copy.csv`, keep the header and change one event. Run `python agency.py --file copy.csv`. Read the grammar and timing rules in the brief. After signing and recording the six predictions, `python agency.py --policy fresh --reveal` appends the [reviewer's cases](challenge.csv). Add `--trace` for individual decisions. A dash in the audit column means no recorded violation. A zero request may come from a refusal or from a write.

## Sources and pictures

The [reading guide](../Readings.md#19--humanmachine-agency) pairs MIT's human supervisory control lectures with work on mode awareness, proofs about event sequences and control actions in context. The case, plots and data here were made for the course. The photos illustrate an interface, a setting with multiple modes and a physical drive. None supplied model parameters.

- Slide 1 uses Jengod's [pedestrian crossing button](https://commons.wikimedia.org/wiki/File:BEG_BUTTON_to_cross_street_push_button_wait_for_walk_signal.jpg), [250 px preview](button.png), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- Slide 3 · [Cessna Citation Mustang glass cockpit](https://commons.wikimedia.org/wiki/File:Cessna_Citation_Mustang_glass_cockpit.jpg) by H. Michael Miley, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/) (via Wikimedia Commons). [Included copy](cockpit.jpg) at presentation resolution. Try to distinguish a command from an indication of the active mode. No aircraft incident is being reconstructed.
- Slide 7 · [Hydraulic toy arm gripper](https://commons.wikimedia.org/wiki/File:Hydraulic_toy_robot_arm_gripper.jpg) by Scoid, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](gripper.jpg) at presentation resolution. Find the pivot and imagine a support under the tip. Our one-joint model uses invented parameters.

The lecture scales the photographs to fit. The mode exercise concerns the fictional arm support.

Keep the signed restart prediction for [Chapter 20 · Failure as a Source of Knowledge](../Chapter20/README.md). A second unit has come back with the same symptom.

[Previous chapter](../Chapter18/README.md) · [Lecture source](Agency.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
