# Hardware Systems

*Engineering Judgment, Physical Reality, and Artificial Intelligence*

A hinge is clamped at 90°. Someone plugs in a recorder. The screen now says 72°. Before replacing a sensor or correcting a line of code, it helps to draw the circuit that came into existence when the plug went in.

This is the first of a series of decisions about a wearable robot. You will follow a measurement from a workbench into a motion record, then design a support, model its behavior and decide how much authority to give a controller. You will also commission work from an AI assistant and check it with evidence you kept out of its instructions.

**Start with [00 · The Nature of Engineering](Chapter00/README.md).** On slide 2 ask an assistant for competing explanations. Keep a second angle private. Every chapter opens with a specific commission, an independent check and a record to save. The [first exchange](Workshop/README.md) takes about 15 minutes and needs no equipment.

## The motion bench

The recommended build runs alongside all six studios. Open the [workshop lecture](Workshop/Studio.pdf), [bench guide](Workshop/Guide.pdf) and [cost and equipment check](Workshop/Parts.md) before committing to hardware.

| When | What you make | What can go wrong |
|---|---|---|
| 01–13 | Loaded divider, hand-tilted sensor cradle, a fit coupon and a calibrated angle recorder | Replacing a cable changes the zero more than filtering helps. |
| 14–19 | A separate guarded gearmotor with encoder, local controls and a speed loop | An apparently excellent fit uses the wrong shaft for its units. |
| 20–27 | A two-speed demonstration driven by reviewed recordings, a replaceable signal harness and an offline review tool | A new installation makes a perfectly good speed reading the wrong cue. |

[Six workshop reviews](Workshop/Reviews.md) add physical evidence to the original studios. The [AI procedure](Workshop/motion-review/SKILL.md) works in ordinary chat. Keep devices under local human control. The paper route and supplied replays remain available without buying equipment. Label unbuilt work clearly. The powered rig never attaches to the arm or a person.

## Course map

**All 27 chapters and six studio reviews are available.** Budget roughly 150–220 hours for the core plus 40–60 for the workshop (190–280 total, excluding procurement and facility waits). You can start with algebra. Some later derivations use calculus, complex numbers, probability and linear algebra.

### I · Evidence for a Decision

[Studio project](Chapter04/Project.md) · Deliver an angle record with a defensible claim about motion, one observation that could overturn it and an independent test.

| Chapter | Design task |
|---|---|
| [01 · Measurement and Reality](Chapter01/README.md) | Identify what the recorder changes when it is plugged in. |
| [02 · Calibration and Uncertainty](Chapter02/README.md) | Find how much of a reported gain could come from remounting. |
| [03 · Signals, Noise and Information](Chapter03/README.md) | Decide which reversals a smoother may hide. |
| [04 · Sampling and Reconstruction](Chapter04/README.md) | Separate two motions that agree at every recorded instant. |

### II · The Purpose of a Device

Propose two ways to help the same person. Include a simpler alternative and say whose work becomes harder in each design.

**Project 01 · Passive Arm Support** begins in Chapter 07. Build the first three parts with [the SOLIDWORKS workshop](Chapter07/SolidWorks.pdf) or investigate the same fit problem in [the offline experiment](Chapter07/Bench.html). In Chapter 08, [build a tabletop arm](Chapter08/Build.pdf) with scrap card and four coins. The [Studio II review](Chapter08/Project.md) takes a fit check and a measured release log into the design decision.

| Chapter | Design task |
|---|---|
| [05 · Needs and Specifications](Chapter05/README.md) | Turn a request for help into criteria the wearer can contest. |
| [06 · Form, Function and Structure](Chapter06/README.md) | Compare a guided joint with a compliant support. |
| [07 · Materials and Physical Constraints](Chapter07/README.md) | Build a SOLIDWORKS fit study and test the link against its physical limits. |
| [08 · Trade-offs and Design Decisions](Chapter08/README.md) | Defend a choice when mass, fit and assistance compete. |

### III · What a Model Leaves Out

[Studio III review](Chapter13/Project.md) · Build a physical model and a learned predictor. Reserve a new installation for a test that could discredit either model.

Keep the four-coin arm for [the timing experiment](Chapter10/Lab.pdf). If you are returning after a break, the constructed frame records let you work through the whole cycle on paper. Chapter 11 pairs a second pencil line on that arm with [a recorder experiment](Chapter11/Lab.pdf). Both can be done without electronics. In [Chapter 12](Chapter12/README.md), replay a pencil stroke one packet at a time and decide when a forecast is worth showing.

| Chapter | Design task |
|---|---|
| [09 · Modeling Physical Systems](Chapter09/README.md) | Predict the first motion of a counterweight and test what its direction leaves open. |
| [10 · Dynamics and Energy](Chapter10/README.md) | Account for work, stored energy and dissipation over a cycle. |
| [11 · Identification and Observability](Chapter11/README.md) | Design a motion that separates two plausible parameter sets. |
| [12 · Estimation and Prediction](Chapter12/README.md) | Compare a state estimate with a forecast on a fresh run. |
| [13 · Simulation and Reality](Chapter13/README.md) | Find a simulation success that depends on an idealization. |

### IV · Authority and Interfaces

[Studio IV review](Chapter19/Project.md) · Simulate a complete sensing and control loop. Demonstrate what happens when the wearer interrupts a motion.

| Chapter | Design task |
|---|---|
| [14 · Abstraction and Decomposition](Chapter14/README.md) | Specify what each component promises its neighbors. |
| [15 · Computation in the Physical World](Chapter15/README.md) | Allocate sensing and decisions across a controller and a host. |
| [16 · Communication and Timing](Chapter16/README.md) | Budget delay from acquisition to command, including stale data. |
| [17 · Feedback and Control](Chapter17/README.md) | Find a delay or disturbance that spoils a controller's performance. |
| [18 · Actuation and Physical Interaction](Chapter18/README.md) | Compare motor and pneumatic drives under a changing load. |
| [19 · Human–Machine Agency](Chapter19/README.md) | Preserve an interruption even when it hurts the tracking score. |

### V · Failure and Responsibility

[Studio V review](Chapter23/Project.md) · Investigate a disputed restart. Keep the passing test, the failed task and the participant's objection in the same decision record.

| Chapter | Design task |
|---|---|
| [20 · Failure as a Source of Knowledge](Chapter20/README.md) | Make a hidden dependency visible by breaking it. |
| [21 · Robustness and Reliability](Chapter21/README.md) | Map the conditions under which performance degrades. |
| [22 · Verification and Validation](Chapter22/README.md) | Test the specification and the original need separately. |
| [23 · Safety, Ethics and Responsibility](Chapter23/README.md) | Assign authority to halt, investigate and resume a trial. |

### VI · Independent Creation

Hand over an AI-assisted prototype, a reusable procedure, a test someone else can run and a record of your decisions.

[Studio VI review](Chapter27/Project.md) · Choose your own mechanism, revisit the tabletop arm or [build the loose-lead fixture](Chapter27/Build.pdf) from scrap. Keep an unfamiliar installation for the [final defense](Chapter27/StudioReview.md).

Start with [the archive commission](Chapter24/Intent.pdf). Give two builders the same incomplete record. Decide which differences in their replies matter before asking either builder to change the program.

| Chapter | Design task |
|---|---|
| [24 · Expressing Engineering Intent](Chapter24/README.md) | Write a brief that leaves design freedom and names its limits. |
| [25 · Designing AI Engineering Tools](Chapter25/README.md) | Build a read-only tool and catch a reply that cites the wrong evidence. |
| [26 · Skills, MCP and Reusable Engineering Workflows](Chapter26/README.md) | Run one review under three grants and decide how much to delegate. |
| [27 · Independent Capstone Project](Chapter27/README.md) | Defend a prototype against a new case chosen by a reviewer. |

## How to use the material

Write down a prediction before revealing a trial. Keep the raw observation, the calculation and the claim in separate lines. When the prediction fails, locate the assumption that did the work. Sometimes a different measurement helps. Sometimes the person using the device needs a different answer altogether.

Ask an assistant for competing designs, a small implementation and a way to reproduce its output. Choose the tradeoff yourself. A good handoff includes an example on which your chosen method gives bad advice. No subscription is needed for the supplied exercises.

[Introduction and reading guide](Chapter00/README.md) · [Sources and teaching choices](Readings.md) · [Development](CONTRIBUTING.md) · [Issues](https://github.com/sgtlyz/Hardware-study/issues)
