# One SO-101 follower, one pick

A red cube sits on one of two white pads. The arm can finish its entire program while the cube stays where it started. Your job is to build the station and leave enough evidence for someone else to catch that failure.

![A single SO-101 follower with its two-finger gripper](Follower.jpg)

TheRobotStudio, SO-101 follower. [Source and license](Sources.md). One follower uses five rotary axes and a gripper. The camera chooses between two surveyed stations. Each station has its own previously checked trajectory. A local operator may approve one cycle. No leader, learned policy or unrestricted language-to-motor connection is required.

## Where to start

[The semester guide](Study.md) is the schedule. Use one copy of [Handoff.md](Handoff.md) from the first reading to the last trial. Each [review](Reviews.md) checks the work already there.

Open [the introduction](../Chapter00/Introduction.pdf#page=2) and try the [first brief](../Workshop/README.md#the-first-fifteen-minutes). For a preview, run `python -B SO101/rehearsal.py` from the course root. The [walkthrough](Setup.md#follow-one-cube-before-buying-parts) follows a pick through a simulated arm and a separate witness.

## At the bench

Use [Arm.pdf](Arm.pdf) as a short technical reference and [Lab.pdf](Lab.pdf) for the six review sheets. Keep sheet entries or photos as part of your log. Check [the budget](Parts.md), [quantity sheet](Parts.csv) and [setup](Setup.md) before spending. A separate breakout and encoder motor expose the speed loop. They never power or command the follower.

The [custom board studio](../MotorBoard/README.md) and the [tilt project](../Workshop/README.md) are optional extensions. The recurring wearable is a design case. Never attach the powered rig to a person.

## Reference commands

In this folder with Python 3.10 or later, run these offline exercises as needed.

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
