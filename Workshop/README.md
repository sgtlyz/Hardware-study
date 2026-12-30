# The motion bench

**[Current SO-101 route](../SO101/README.md).** Use the first exchange below, the divider on page 1 and pages 3–5 of [Guide.pdf](Guide.pdf), the [controller replay](replay.cpp) and [review 4](Reviews.md#review-4). The IMU card and the two-speed demonstration below form the original alternative project. Use the [combined budget](../SO101/Parts.md) once.

A technician replaces a sensor lead. The fixture still rests against the same stop. Yesterday's slow cue now comes out fast. By the end of the course you should be able to follow that change from a physical reference through the program to a moving shaft, and to decide if a printed scale would have served the technician better.

## The first fifteen minutes

Open [Introduction](../Chapter00/Introduction.pdf) at slide 2. Set up two notes, one for the builder and one private to the reviewer. An ordinary chat works. Send this now.

> I have ten minutes with a locked hinge. It reads 1.65 V before a recorder is connected, 1.32 V afterward. The display says 72 degrees at a 90-degree stop. Give me two physically different explanations consistent with that observation. Sketch the path that changes in each. Offer a cheap test on which the explanations predict different outcomes. Mark every assumption you need. Leave the decision to me.

Before reading the reply, write a second angle, your prediction and a result that would change your mind. Keep the first reply. Ask for a numerical prediction at the new angle only after both models are fixed. Compare with [Chapter 01](../Chapter01/README.md). A constant display offset and a shunted potentiometer can agree at a single stop. Draw both curves through it. If working offline, use those two candidate mechanisms as the supplied proposal and mark the exercise “rehearsal”.

Return to [week 1](../SO101/Study.md#week-01) with this prediction. For the station, the [review procedure](motion-review/SKILL.md) is available when you need it. Use the same log throughout.

## Optional full motion bench

Read the [lecture](Studio.pdf), [illustrated bench sheets](Guide.pdf), [equipment and budget](Parts.md) and [review criteria](Reviews.md). Keep the original projects for the theory and their worked examples. Choose this alternate build only if you want the tilt and harness project. For the sorting station use the divider and [motor review](Reviews.md#review-4) only. Times below are additional planning allowances. Schedule supervised access separately.

| Chapters | Added hours | Bench work | Keep |
|---|---:|---|---|
| 00–04 | 5–7 | Divider, fixture zero, motion sampling | Raw voltages, static burst, sweep and film |
| 05–08 | 6–9 | Design, fabricate, fit and revise | Cradle, drawing, remount trial |
| 09–13 | 4–6 | Test static projection and drift | Blind angle, residuals, refused pose |
| 14–19 | 12–18 | Wiring, interrupts, PWM, fixed duty and feedback | Scope capture, count check, controller comparison |
| 20–23 | 5–8 | Failures and repeatability | A failed trial and restart decision |
| 24–27 | 8–12 | Build signal harness, design PCB, commission review | Change record, physical handoff, independent challenge |

Use one Feather in two sessions. First capture the tilt with the driver disconnected. Inspect the proposed speed and the physical reference. Then isolate power, change configurations and use a locally chosen, fixed speed in the drive sketch. Feedback closes around motor speed only. This avoids a live control dependency on I²C, a laptop or a language model. A second axis, current regulation, position following, load assistance and human use are outside this experiment.

## Run the software

From the Workshop directory, Python 3.9+ uses only its standard library. Start without electronics.

    python -B checks.py
    python -B review.py synthetic speed synthetic.csv
    python -B adapter.py
    python -B adapter.py --allow --trace

The [sample](synthetic.csv) comes from [a toy plant](replay.cpp). To rerun the same [controller](Drive/Control.h) with a C++11 compiler, use the following in a working copy. Use ./replay on Unix and .\replay.exe on Windows. To preserve ASCII on older Windows PowerShell, use the Python capture line.

    g++ -std=c++11 -Wall -Wextra replay.cpp -o replay
    python -c "import pathlib,subprocess; pathlib.Path('trial.csv').write_bytes(subprocess.check_output([str(pathlib.Path('replay').resolve())]))"
    python -B review.py synthetic speed trial.csv

For the supplied replay, 50 intervals yield about 1.106 gearbox turns. The first interval gives 8 counts in 0.040 seconds. Check that 60 × 8 / (1204.44 × 0.040) gives about 9.96 rpm. The command of 119 acts on the next interval.

For Chapter 17, keep three separate copies of the replay output. In a working copy of replay.cpp, change only the line beginning with **const Settings plan** and recompile each time.

| Condition | Initializer for plan |
|---|---|
| Fixed duty | {FIXED, 35, 90, 0.0f, 0.0f} |
| P | {TRACK, 35, 90, 1.0f, 0.0f} |
| PI | {TRACK, 35, 90, 1.0f, 4.0f} |

Repeat after changing the second plant gain from 0.32 to 0.28. Compare final-window error against peak error. The gain change simulates a disturbance. These gains describe the toy plant and have no standing on the physical rig.

For the pose and full drive exports described in [Guide.pdf](Guide.pdf), copy only the heading and numeric rows. Preserve the complete terminal capture separately, especially on abort.

    python -B review.py bench pose zero.csv pose.csv
    python -B review.py bench speed run.csv
    python -B adapter.py --file run.csv --origin bench --allow --trace

[review.py](review.py) summarizes a record. The origin is your declaration. No program authenticates a physical run. A pulse or interrupted trial belongs in the fault record and cannot earn a tracking score. The [stdio exercise](adapter.py) uses the same teaching protocol as [Chapter 26](../Chapter26/README.md). The host reads a selected file and passes inline CSV. With no grant it stops after discovery. With a grant it sends a single request. A separate model subscription, installation or device connection is unnecessary.

**Build status.** Firmware sources for [Tilt](Tilt/Tilt.ino) and [Drive](Drive/Drive.ino) are supplied for local verification. The host tests exercise the algorithm, synthetic data and review path. Board compilation, actual clock jitter, starting duty, stop behavior, thermal behavior, fabrication fit and accuracy remain open until measured. If facilities are unavailable, submit the work you can verify and name the blocked gate.

[Course index](../README.md) · [Reading guide](../Readings.md)

## A second driver for the independent motor

The [board studio](../MotorBoard/README.md) carries the V1 breakout experiment into a separate V2 driver design. Keep the page 6 four-wire service exercise as an optional signal-only harness. The two boards have different jobs and connector maps. Recheck the pin numbers even when the plugs appear to fit.
