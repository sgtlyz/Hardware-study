# One SO-101 follower, one pick

A red cube sits on one of two white pads. The arm can finish its entire program while the cube stays where it started. Your job is to build the station and leave enough evidence for someone else to catch that failure.

![A single SO-101 follower with its two-finger gripper](Follower.jpg)

TheRobotStudio, SO-101 follower. [Source and license](Sources.md). One follower uses five rotary axes and a gripper. The camera chooses between two surveyed stations. Each station has its own previously checked trajectory. A local operator may approve one cycle. No leader, learned policy or unrestricted language-to-motor connection is required.

## Where to start

Use the [chapter and exercise guide](Study.md) to follow the mechanics, robot model, separate speed loop and handoff through the main lectures. The offline examples need only Python. The arm manual below covers assembly and physical reviews.

Open [the introduction](../Chapter00/Introduction.pdf) at slide 2. Give an assistant the [hinge brief](../Workshop/README.md#the-first-fifteen-minutes). Keep the next observation private. Repeat this pattern from the first page of each chapter. For chapters 00–19 use the [general procedure](../Workshop/motion-review/SKILL.md), retaining its restrictions on device access. From 20 onward use the [pick review skill](pick-review/SKILL.md). The student, camera and physical witness remain separate sources of evidence.

Read [Arm.pdf](Arm.pdf) with [Lab.pdf](Lab.pdf). Check [Parts.md](Parts.md) and the [quantity sheet](Parts.csv) before ordering. Then follow [Setup.md](Setup.md) and the [reviews](Reviews.md). The chapter lectures still use a wearable support to discuss goals and responsibility. Bring the engineering argument into the tabletop experiment. Never attach the powered rig to a person.

| Chapters | Work | Additional hours | Hand in |
|---|---|---:|---|
| 01–04 | Loaded divider, pointer, independent witness and timing | 6–8 | [Review 1](Reviews.md#review-1) |
| 05–08 | Follower, camera support and SOLIDWORKS tray locator | 10–15 | [Review 2](Reviews.md#review-2) |
| 09–13 | FK, IK, load estimate and model comparison | 7–10 | [Review 3](Reviews.md#review-3) |
| 14–19 | **Required separate motor lab**, including fixed duty, P and PI | 12–18 | [Review 4](Reviews.md#review-4) |
| 20–23 | Two approved paths, scene recognition and failure tests | 6–9 | [Review 5](Reviews.md#review-5) |
| 24–27 | One supervised pick at a time, repeated test and transfer | 9–15 | [Review 6](Reviews.md#review-6) |

The 50–75 added hours cover hands-on work on the original two rigs. The [motor board studio](../MotorBoard/README.md) adds 12–22 hours across 07, 18 and 26. Include its design review in the handoff even if fabrication stays on hold. Allow separate time for printing, access and sourcing. The [original IMU bench](../Workshop/README.md) remains an alternative project. Only its opening exchange, divider and motor work are required here. The printed arm never uses the motor bench as a power or control interface.

## First computer session

In this folder with Python 3.9 or later, run the following without connecting hardware.

    python -B checks.py
    python -B model.py --xyz-mm 280 50 120
    python -B scene.py
    python -B cycle.py
    python -B adapter.py --trace
    python -B adapter.py --case placed --allow --trace

The [kinematic exercise](model.py) reads the [official joint description](so101_new_calib.urdf). [Nine synthetic scenes](cases.json) test the [window classifier](scene.py). [cycle.py](cycle.py) previews a toy trajectory. [station.py](station.py) joins a registered image to a route preview after you have measured the two paths. The [teaching adapter](adapter.py) follows the [Chapter 26](../Chapter26/README.md) protocol. Compare the discovery-only trace with one released record. It has no route execution tool. No program here opens a motor port when run as a script.

For a real review save one JSON object containing origin set to bench and views set to the observed_windows list from scene.py. Use the local host with python -B adapter.py --file record.json --allow --trace. Only inline labels reach the teaching server. Compare the claim against the actual film and complete [Handoff.md](Handoff.md).

**Evidence boundary.** The supplied exercises verify software on a host, including a mocked follower. Assembly dimensions, calibration, hardware timing, clip behavior, camera thresholds, trajectories, stopping and actual picks require local testing. There is deliberately no generic physical trajectory or automatic port opener. Keep a hold when the checks have not been met.

[Reading and hardware sources](Sources.md) · [Course index](../README.md)
