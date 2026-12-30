# Hardware Systems

*Engineering Judgment, Physical Reality, and Artificial Intelligence*

A red cube starts on either of two white pads. Your SO-101 arm carries it to a blue tray. By the last week, another person should be able to remove the tray, put it back and judge a pick without asking you what counts as success.

**[Start week 1](SO101/Study.md#week-01)** · [See the station](SO101/README.md) · [One project log](SO101/Handoff.md) · [Parts and budget](SO101/Parts.md)

Start with the [locked hinge on slide 2](Chapter00/Introduction.pdf#page=2). Then watch the same measurement problem come back in the gripper. From the extracted course folder, try the first pick on a virtual clock. Python 3.10 or newer is enough. No hardware or downloads are needed for this exercise.

```sh
python -B SO101/rehearsal.py
```

Both simulated runs return to rest. Only one cube lands inside. Keep the observation that tells them apart.

## One semester

Follow the **[14-week route](SO101/Study.md)**. Allow about **5–8 hours a week**, 88 planned hours in total. Each week ends with one entry in the station log. A sketch, a reading or a link to your code is enough. The six reviews use those entries. If a build has to wait, continue with a labelled replay and leave the physical result open. Allow extra time for equipment access, printing, sourcing and repeat trials.

| Weeks | What changes at the station | Review |
|---|---|---|
| [01–02](SO101/Study.md#week-01) | Give an assistant a sensor reading. Keep an observation it cannot see. | [Trust the witness](SO101/Reviews.md#review-1) |
| [03–04](SO101/Study.md#week-03) | Assemble one follower and design a removable tray locator. | [Refit the tray](SO101/Reviews.md#review-2) |
| [05–07](SO101/Study.md#week-05) | Predict where a mark on the jaw lands relative to that tray. | [Check a fresh pose](SO101/Reviews.md#review-3) |
| [08–10](SO101/Study.md#week-08) | Open a speed loop on a separate encoder motor. Carry the stop rule back to the arm. | [Compare controllers](SO101/Reviews.md#review-4) |
| [11–12](SO101/Study.md#week-11) | Refit the locator. Find a scene where the operator should hold. | [Challenge a pick](SO101/Reviews.md#review-5) |
| [13–14](SO101/Study.md#week-13) | Adapt a read-only AI tool. Give the station and your test to another operator. | [Defend the handoff](SO101/Reviews.md#review-6) |

Budget **$232–323** for the physical route with a loan camera, shared instruments and low-cost printing, before tax and shipping. Buying a camera adds an estimated $20–40. Use the [setup and supervision requirements](SO101/Setup.md) before physical work. The motor experiment stays electrically separate. AI has no live control.

## Course map

[00 · The Nature of Engineering](Chapter00/README.md) introduces the project. The weekly route selects 142 pages from the numbered lectures. The full lectures below are a reference for deeper study. Time estimates inside the extended cases apply only to those cases.

<details>
<summary>Browse chapters 01–27 and their longer cases</summary>

| Chapter | Design task |
|---|---|
| [01 · Measurement and Reality](Chapter01/README.md) | Identify what the recorder changes when it is plugged in. |
| [02 · Calibration and Uncertainty](Chapter02/README.md) | Find how much of a reported gain could come from remounting. |
| [03 · Signals, Noise and Information](Chapter03/README.md) | Decide which reversals a smoother may hide. |
| [04 · Sampling and Reconstruction](Chapter04/README.md) | Separate two motions that agree at every recorded instant. |
| [05 · Needs and Specifications](Chapter05/README.md) | Turn a request for help into criteria the wearer can contest. |
| [06 · Form, Function and Structure](Chapter06/README.md) | Compare a guided joint with a compliant support. |
| [07 · Materials and Physical Constraints](Chapter07/README.md) | Build a SOLIDWORKS fit study and test the link against its physical limits. |
| [08 · Trade-offs and Design Decisions](Chapter08/README.md) | Defend a choice when mass, fit and assistance compete. |
| [09 · Modeling Physical Systems](Chapter09/README.md) | Predict the first motion of a counterweight and test what its direction leaves open. |
| [10 · Dynamics and Energy](Chapter10/README.md) | Account for work, stored energy and dissipation over a cycle. |
| [11 · Identification and Observability](Chapter11/README.md) | Design a motion that separates two plausible parameter sets. |
| [12 · Estimation and Prediction](Chapter12/README.md) | Compare a state estimate with a forecast on a fresh run. |
| [13 · Simulation and Reality](Chapter13/README.md) | Find a simulation success that depends on an idealization. |
| [14 · Abstraction and Decomposition](Chapter14/README.md) | Specify what each component promises its neighbors. |
| [15 · Computation in the Physical World](Chapter15/README.md) | Allocate sensing and decisions across a controller and a host. |
| [16 · Communication and Timing](Chapter16/README.md) | Budget delay from acquisition to command, including stale data. |
| [17 · Feedback and Control](Chapter17/README.md) | Find a delay or disturbance that spoils a controller's performance. |
| [18 · Actuation and Physical Interaction](Chapter18/README.md) | Compare motor and pneumatic drives under a changing load. |
| [19 · Human–Machine Agency](Chapter19/README.md) | Preserve an interruption even when it hurts the tracking score. |
| [20 · Failure as a Source of Knowledge](Chapter20/README.md) | Make a hidden dependency visible by breaking it. |
| [21 · Robustness and Reliability](Chapter21/README.md) | Map the conditions under which performance degrades. |
| [22 · Verification and Validation](Chapter22/README.md) | Test the specification and the original need separately. |
| [23 · Safety, Ethics and Responsibility](Chapter23/README.md) | Assign authority to halt, investigate and resume a trial. |
| [24 · Expressing Engineering Intent](Chapter24/README.md) | Write a brief that leaves design freedom and names its limits. |
| [25 · Designing AI Engineering Tools](Chapter25/README.md) | Build a read-only tool and catch a reply that cites the wrong evidence. |
| [26 · Skills, MCP and Reusable Engineering Workflows](Chapter26/README.md) | Run one review under three grants and decide how much to delegate. |
| [27 · Independent Capstone Project](Chapter27/README.md) | Defend a prototype against a new case chosen by a reviewer. |

</details>

The [wearable design case](Chapter07/SolidWorks.pdf) explores how the same ideas change when a person bears the load. The [optional motor board studio](MotorBoard/README.md) follows a repair from a cable problem to a KiCad design and a JLCPCB review. Choose it later if the breakout is hard to service. No custom PCB is needed to finish.

[Readings and teaching choices](Readings.md) · [Development](CONTRIBUTING.md) · [Issues](https://github.com/sgtlyz/Hardware-study/issues)
