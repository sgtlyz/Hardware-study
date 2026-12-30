# The arm in the lectures

A gripper can reach the right point, close at the expected time and come back empty. The drawings, equations and records below help you tell those failures apart.

## A first pass in fifteen minutes

1. **Two ways to miss a grasp** · Start at [Chapter 09, slide 45](../Chapter09/Models.pdf#page=45). Predict how a small positive lift change moves the gripper in model coordinates. Then look at [Chapter 13, slide 38](../Chapter13/Simulation.pdf#page=38). The same local mark on two nearly coincident frames can land on opposite sides of a narrow opening.
2. **A controller that almost passes** · Read [Chapter 17, slides 51–55](../Chapter17/Feedback.pdf#page=51). Cover the answer, calculate the fourth duty on [lab page 6](../Chapter17/Lab.pdf#page=6) and change the plant gain while leaving the controller alone.
3. **A misleading success** · Score [Chapter 27, lab page 7](../Chapter27/Lab.pdf#page=7). Compare with [slides 44–45](../Chapter27/Capstone.pdf#page=44). Explain to a future operator why five deliveries can still leave the build unapproved.

## A second board for the same motor

Follow these pages after the usual pause and solution in each lecture. All three use the [board worksheets](../MotorBoard/Lab.pdf). The [field notes](../MotorBoard/Practice.md) show which problems came from real builds.

| Lecture | Stop | Record |
|---|---:|---|
| [07 · 42–44](../Chapter07/Materials.pdf#page=42) | 43 | Two configurations and the plug width that consumes the gap |
| [18 · 55–64](../Chapter18/Actuation.pdf#page=55) | 63 | A KiCad revision, independent evidence and a speed verdict |
| [26 · 42–45](../Chapter26/Workflow.pdf#page=42) | 43 | A placement discrepancy and a release decision |

## Reading order

Open each chapter's brief first. Record an assistant's prediction, reserve a case it has not seen and work through the original lecture. Continue into the robotics pages in that same deck. At the pause slide, open the final lab page. Write your own calculation or decision. The two slides immediately following each pause work through the case and one variation. Bring the result to the posted studio review alongside the physical evidence.

The page numbers below count from the first page of each PDF. If a viewer ignores page links, type the number into its page box.

| Chapter and case | New slides | Lab page | Pause | Keep |
|---|---:|---:|---:|---|
| [06 · The fixture and the arm](../Chapter06/README.md) | [34–43](../Chapter06/Structure.pdf#page=34) | [5](../Chapter06/Lab.pdf#page=5) | 41 | Compare bearing reactions and the bending moment at B. |
| [07 · A fit you can measure](../Chapter07/README.md) | [32–41](../Chapter07/Materials.pdf#page=32) | [5](../Chapter07/Lab.pdf#page=5) | 39 | Keep the coupon drawing and two extreme fit configurations. |
| [08 · Choosing a transmission](../Chapter08/README.md) | [31–40](../Chapter08/Choices.pdf#page=31) | [5](../Chapter08/Lab.pdf#page=5) | 38 | Mark the feasible ratio interval on the motor curve. |
| [09 · Where the jaws land](../Chapter09/README.md) | [31–48](../Chapter09/Models.pdf#page=31) | [5](../Chapter09/Lab.pdf#page=5) | 46 | Predict tip motion by hand. Check a real URDF column. |
| [10 · What the shoulder feels](../Chapter10/README.md) | [32–48](../Chapter10/Energy.pdf#page=32) | [5](../Chapter10/Lab.pdf#page=5) | 46 | Separate the hold moment from the inertia of a reversal. |
| [11 · What the data can identify](../Chapter11/README.md) | [33–49](../Chapter11/Identification.pdf#page=33) | [6](../Chapter11/Lab.pdf#page=6) | 47 | Predict the third pose without seeing the two approach errors. |
| [12 · The age of a pose](../Chapter12/README.md) | [34–50](../Chapter12/Estimation.pdf#page=34) | [6](../Chapter12/Lab.pdf#page=6) | 48 | Correct at exposure time and carry uncertainty to the present. |
| [13 · From a model to the table](../Chapter13/README.md) | [34–51](../Chapter13/Simulation.pdf#page=34) | [6](../Chapter13/Lab.pdf#page=6) | 49 | Compare two virtual marks and a held-out station. |
| [14 · Two meanings of drive](../Chapter14/README.md) | [34–50](../Chapter14/Interfaces.pdf#page=34) | [6](../Chapter14/Lab.pdf#page=6) | 48 | Name each zero, direction and unit on both power maps. |
| [15 · Forty milliseconds of work](../Chapter15/README.md) | [35–51](../Chapter15/Computation.pdf#page=35) | [6](../Chapter15/Lab.pdf#page=6) | 49 | Locate a late sample, then change the permit at the same tick. |
| [16 · A joint report in transit](../Chapter16/README.md) | [36–52](../Chapter16/Communication.pdf#page=36) | [6](../Chapter16/Lab.pdf#page=6) | 50 | Distinguish a recent reply from a fresh measurement. |
| [17 · A path and a feedback law](../Chapter17/README.md) | [38–55](../Chapter17/Feedback.pdf#page=38) | [6](../Chapter17/Lab.pdf#page=6) | 53 | Recompute four logged duties and challenge the plant model. |
| [18 · From current to shaft motion](../Chapter18/README.md) | [38–54](../Chapter18/Actuation.pdf#page=38) | [6](../Chapter18/Lab.pdf#page=6) | 52 | Decide between two encoder conventions using a continuous witness. |
| [19 · Who can stop the loop](../Chapter19/README.md) | [36–52](../Chapter19/Agency.pdf#page=36) | [6](../Chapter19/Lab.pdf#page=6) | 50 | Keep all 18 starts and explain the fate of an aborted run. |
| [20 · An empty grasp](../Chapter20/README.md) | [36–41](../Chapter20/Failure.pdf#page=36) | [6](../Chapter20/Lab.pdf#page=6) | 39 | Identify the last supported event before a missing cube. |
| [21 · After the tray is remounted](../Chapter21/README.md) | [36–41](../Chapter21/Reliability.pdf#page=36) | [6](../Chapter21/Lab.pdf#page=6) | 39 | Separate remounting error from repeated landing scatter. |
| [22 · A witness for delivery](../Chapter22/README.md) | [36–41](../Chapter22/Verification.pdf#page=36) | [6](../Chapter22/Lab.pdf#page=6) | 39 | Check the whole footprint and the time after withdrawal. |
| [23 · After a stop](../Chapter23/README.md) | [36–41](../Chapter23/Responsibility.pdf#page=36) | [6](../Chapter23/Lab.pdf#page=6) | 39 | Review support, isolation and the authority for a fresh start. |
| [24 · A brief for one pick](../Chapter24/README.md) | [35–43](../Chapter24/Intent.pdf#page=35) | [6](../Chapter24/Lab.pdf#page=6) | 41 | Write an observable delivery claim that survives a substitute cube. |
| [25 · Nine windows in a photograph](../Chapter25/README.md) | [35–43](../Chapter25/Tools.pdf#page=35) | [6](../Chapter25/Lab.pdf#page=6) | 41 | Reconstruct the 136th vote and cover a corner. |
| [26 · Permission for one record](../Chapter26/README.md) | [33–41](../Chapter26/Workflow.pdf#page=33) | [6](../Chapter26/Lab.pdf#page=6) | 39 | Trace one permitted call between two withheld records. |
| [27 · The next operator](../Chapter27/README.md) | [37–45](../Chapter27/Capstone.pdf#page=37) | [7](../Chapter27/Lab.pdf#page=7) | 43 | Keep the wrong decision in a ten-trial series. |

## Three experiments before buying parts

Run these from the extracted course root with Python 3.10 or later. The [exercise program](drills.py) reads course files locally and uses the standard library. All the numerical data in these comparisons are model or replay values.

### A point can agree while a jaw misses

```sh
python SO101/drills.py arm
python SO101/drills.py arm --offset-mm 0 0 0
python SO101/drills.py arm --offset-mm -20 0 0
```

Draw a short line from each model origin to the same local mark. The default run compares two solutions near (280, 50, 120) mm. Their origins differ by about 0.410 mm. Their marks at local (20, 0, 0) mm differ by about 24.703 mm. The origin-only run makes the two reported distances equal. Predict the third run before inspecting the result.

The exercise composes the frames from the base, then compares each cross-product Jacobian column with a numerical derivative of the original tip-first computation. The two routines share the same URDF. A reversed sign in that common description can survive the check. Keep a separate bench witness.

### The same controller, a weaker motor model

```sh
python SO101/drills.py motor
python SO101/drills.py motor --gain 0.30
```

The program independently reconstructs the 51 rows of [the original replay](../Workshop/synthetic.csv). Compare the baseline final MAE of 1.582 rpm with 3.139 rpm for the weaker slope of 0.28. There are twelve scored intervals. The first begins at 1.52 s. Try the intermediate slope after predicting which side of 3 rpm it falls on.

The [C++ version](../Workshop/replay.cpp) runs the actual controller header on a host. The Python version is a small model for this one plan. For the physical comparison use [Workshop review 4](../Workshop/Reviews.md#review-4), including the separate release witness and fixed, P and PI trials.

### A single pixel and a second permission

```sh
python SO101/drills.py vision --red 135
python SO101/drills.py vision --red 136
python SO101/adapter.py --case placed --trace
python SO101/adapter.py --case placed --allow --trace
```

At 135 votes the candidate is withheld. At 136 the same synthetic window suggests B, until the corner is obscured. The last two commands use a different, fixed A record. Compare HELD with the one assessment that returns CHECK_VIDEO. No command here connects to a motor. A physical approval requires a local operator.

## What to carry to the bench

- [Assembly and calibration](Setup.md) and [combined costs](Parts.md) cover one follower. The independent motor keeps its own electronics, release and speed measurement.
- [Studio reviews](Reviews.md) specify the physical evidence. For the optional MuJoCo comparison obtain the complete matching upstream simulation folder from [Sources](Sources.md). The local URDF supports the offline calculations without those meshes.
- [The trial ledger](Handoff.md) belongs to one revision. Keep the next scene and the unedited witness with the reviewer. A software replay cannot close a physical check.

## Edition check

The original 934 lecture slides keep their page positions, including the introductory and workshop decks. Chapters 06–27 add 280 teaching slides and 22 lab pages. The motor board studio adds 18 more slides in 00, 07, 18 and 26, plus three worksheet pages. The full set has 1,232 lecture slides across 30 decks. Lab manuals and build guides are counted separately. Chapters 01–05 keep their original material. The revised Introduction explains the additional reading time. Budget 20–30 hours for the robotics lectures and exercises and 12–22 for the board studio, in addition to the original bench schedule.

[Course map](../README.md) · [Reading comparisons](../Readings.md#reading-alongside-the-robotics-exercises) · [Single-arm build](README.md)
