# 17 · Feedback and Control

**[Single motor](../Workshop/README.md) · Close the loop on a separate motor**

Ask for candidate gains using fixed-duty observations alone. Compute three intervals yourself. Vary plant gain in a copy of the C++ replay before proposing a physical setting.

Keep 17-gain with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 4](../SO101/Reviews.md#review-4) gives the physical evidence to bring.

**A path and a feedback law · [Slides 38–55](Feedback.pdf#page=38) · [Lab page 6](Lab.pdf#page=6)**

Derive a smooth reference and inspect the independent motor controller one sample at a time. Test derivative action only in analysis or simulation. Pause on slide 53 and try the last lab page before reading the solution.

At 320 ms Mara's mark is inside the limit. At 340 ms it is back inside. Between those readings the hinge has time to travel almost another milliradian. The inspection sheet has no box for that part of the motion.

Open [Feedback.pdf](Feedback.pdf) and [Lab.pdf](Lab.pdf). Keep a pencil handy. This is a 400 ms experiment with a simulated hinge. The printed records are enough to complete it. You can also run it on a laptop, offline, without buying or installing anything.

## From a display to a correction

In [Chapter 16](../Chapter16/README.md) a late number could be removed from a display. Here, while a new reply is on its way, the previous command keeps moving the mark. We borrow three reply ages from that exercise. Everything that follows is a new simulation. The forecast in Chapter 13 still has no authority to operate a device.

Mara wants a brief steady interval before setting down a mug. She also wants the correction to stop when she says so. The load can still move the hinge after that instant. Put both instructions on your drawing before you choose what to score.

By the end you should be able to derive a sampled feedback law from a torque balance, explain why delay changes the state you need to remember, predict when a small error will grow, and challenge a report that measures the wrong part of the motion. The last decision belongs to you. Write down when you would prefer a fixed balance or leave the hinge alone.

## Two sittings

| Time | Work | Keep |
|---|---|---|
| 30 min | Slides 1–14 and lab page 1 | A drawing with a separate interruption path and two fixed commands |
| 35 min | Page 2, then slides 15–16 | Two hand traces and an angle the sampler missed |
| 50 min | Slides 17–26 and page 3 | A stability boundary and its assumptions |
| Optional 20 min | Slides 27–29 | One proof that works for arbitrary switching in a specified delay range |
| 40 min | Slide 30 and page 4, then slides 31–32 | A signed public decision and a reason to reverse it |
| 45 min | [Trial.pdf](Trial.pdf) and page 5 | The first failure, its cause and a revised claim |
| 30 min | Slides 33–37 and [Review.md](Review.md) | A score out of 40 and one test to carry into Chapter 18 |

**Stop at slide 32.** Sign page 4 before opening the trial. Keep the initial decision even if the next run makes it look silly. A change of mind is useful evidence when you can point to the observation that changed it.

## At the desk

**Paper.** The table on page 4 is a draft submitted for inspection. Correct it with your work from page 2. On the trial sheet, cover the observations with a second sheet of paper while you make your predictions.

**Browser.** Extract the course archive and open [Bench.html](Bench.html) locally. Begin with *weave* at gain 14. Move the cursor from 320 through 340 ms and compare the dots with the line. Change to *block*. Keep the gain fixed and account for the difference. Then try gain 8. On *edge*, move to 40 ms and drop that reply. Reset the case before the next experiment. On *stop*, inspect 91 and 92 ms and clear the pause to see what would have arrived.

Changing a case reloads its inputs and keeps your gain. **Drop this reply** replaces the reply for the selected 20 ms interval and replays the entire run from zero. **Pause here** sets one local interruption at the cursor. The browser recomputes the history when you edit it. Save your observations on paper. The page contains only the public runs.

**Commission.** Give a builder a fresh folder containing [Brief.md](Brief.md) and [practice.csv](practice.csv) alone. A classmate or an AI can write the simulator. Ask for the intermediate records, then audit one switch by hand. Keep control of the limits, the second workload, and the decision about further work. You can play both roles yourself.

**Python.** The [reference replay](loop.py) uses the Python 3 standard library. From Chapter17, use the first command to compare the four plans, the next to inspect a trace and the third to read a copy of the public file you have edited. Save the last command for after page 5. It adds [challenge.csv](challenge.csv).

~~~console
python loop.py
python loop.py --gain 8 --trace
python loop.py --file copy.csv
python loop.py --gain 8 --reveal
~~~

In the trace, *cut* is the scheduled switch or deadline. A pause may split an interval again. The half-open segments below the table record the torque that actually acted. Later requests are hypothetical. All angles are in mrad, times in ms and torques in mN m. A result marked *pause* concerns the withdrawal of torque alone.

## What the pictures establish

The two photographs show a steering servo and a centrifugal governor. The plotted trajectories come from the model. The hinge has viscous drag, no spring, no retained inertia and an ideal source of bounded torque. Neither the classroom limits nor the pause rule establish the suitability of a physical support. There is no human or hardware test here.

- Slide 1 · [Inside a radio-controlled car steering servo](https://commons.wikimedia.org/wiki/File:Inside_a_servo_motor.JPG) by Jstapko, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](servo.jpg) at presentation resolution. Locate the motor and gears. Which signal could tell a controller when to stop correcting?
- Slide 4 uses [Boulton and Watt centrifugal governor](https://commons.wikimedia.org/wiki/File:Boulton_and_Watt_centrifugal_governor-MJ.jpg) by Dr. Mirko Junge, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). The [local preview](governor.png) is resized and converted to PNG. [Local image](governor.png)

Use the [reading guide](../Readings.md#17--feedback-and-control) for the governor, proportional and integral control, discrete stability and the optional Lyapunov proof. Take a record of requested and applied torque to [Chapter 18 · Actuation and Physical Interaction](../Chapter18/README.md).

[Chapter 16](../Chapter16/README.md) · [Lecture source](Feedback.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
