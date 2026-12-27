# 15 · Computation in the Physical World

**[Single motor](../Workshop/README.md) · Close the loop on a separate motor**

Ask for a timing budget for encoder interrupts and PWM. Compile the disabled motor sketch. Test a late sample on the host and reserve a scope trace for commissioning.

Keep 15-timing with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 4](../SO101/Reviews.md#review-4) gives the physical evidence to bring.

**Forty milliseconds of work · [Slides 35–51](Computation.pdf#page=35) · [Lab page 6](Lab.pdf#page=6)**

Audit the enabled path on paper while leaving the delivered sketch disabled. Reconstruct elapsed times and one rejected sample on the host. Pause on slide 49 and try the last lab page before reading the solution.

The laptop goes quiet eight milliseconds into Mara’s rehearsal. A green number stays on the screen. Beside the arm, she presses Pause. The number stays green.

In [Chapter 14](../Chapter14/README.md) we wrote down exactly when to take that number away. Now we have to put the rule on a machine that will still be running when the time comes.

Start with [Computation.pdf](Computation.pdf) and [Lab.pdf](Lab.pdf). **Stop at slide 29.** Allow about 3¾ hours in two sittings. You can finish on paper with no purchases, installations or accounts. All workloads and timings are synthetic.

## The drawing on Mara’s desk

The cardboard arm from [Chapter 08](../Chapter08/Build.pdf) carries a dot 100 mm to the right of a pin. A single coin sits 75 mm to the right. A stack of three sits to the left, at a radius of 30 or 28.5 mm. The arm starts level and still on the original A fixture. For this exercise we accept two replies from the [Chapter 13 model](../Chapter13/Review.md). The exercise tests when those replies can be used. It gives us no new evidence about the fit of the washer.

Mara wants an advisory display during each release. A colleague just wants to compare two layouts at lunch. Decide how much equipment you would maintain for each person. By the end you should be able to locate the last write to the screen, derive a response time from competing jobs, and defend a decision about which records the device can afford to keep.

## Two sittings

| Time | Work | Keep |
|---|---|---|
| 30 min | Slides 1–11 and lab page 1 | Two views of the same fault and a device diagram |
| 50 min | Slides 12–21 and page 2 | A fixed point checked against a slot-by-slot schedule |
| 30 min | Slides 22–25 and page 3 | A memory budget and a policy for a full recorder |
| 40 min | Slides 26–27, [Brief.md](Brief.md) and page 4, then slides 28–29 | Your signed choice, its cost and a reason to reverse it |
| 40 min | [Trial.pdf](Trial.pdf) and page 5 | Six independent comparisons made after the decision |
| 35 min | Slides 30–34 and [Review.md](Review.md) | A score out of 40 and the time left for Chapter 16 |

If you want to try a design unaided, cover slide 28 until you have scored your own table. Leave the second workload and the worked review closed until you sign page 4. Keep the signed page even if you change your mind.

## Three ways to check the work

**Paper.** The public rows appear on lab page 4. Use the rules in [Brief.md](Brief.md). Mark the release and the last eligible instant on the same line. Start a second line at release for the worker’s schedule. Add the 2 ms offset once when you bring the answer back to the first line.

**Browser.** Extract the folder and open [Bench.html](Bench.html) locally. At 22 ms and again at 23 ms compare Host with Split. Select *waiting* and ask what the local clock has bought you. Then try *busy* with a lock time of 3 and 4 CPU ms. The last panel runs a separate recording experiment. Its slider changes how long the recorder must wait to drain. Only the public rows are built into the page.

**Independent implementation.** Give a builder or AI a clean folder containing only [Brief.md](Brief.md) and [practice.csv](practice.csv). Ask for intervals and the count of missing records. Keep the reviewer, private rows and your authority to accept the design separate. You can play both roles on paper. When testing, compare the first disagreement in time before looking at the totals.

## Reference replay

Keep Chapter14 and Chapter15 side by side. [replay.py](replay.py) uses Python 3 and the standard library. It sends each delivered reply through the previous chapter’s [screen.py](../Chapter14/screen.py) and checks the visible mode at each millisecond. There is just one valid number per release.

From the Chapter15 directory, run the first command for public cases only. For the second, save an edited copy of the public CSV under the name shown. Save the last command for **after completing page 5**. It adds [challenge.csv](challenge.csv).

~~~console
python replay.py --trace
python replay.py --file copy.csv
python replay.py --trace --reveal
~~~

All clocks here agree. The local reviewer has an ideal independent path, and we assign it zero additional delay. A board test would have to account for the display driver, interrupts, pause sensing and the cost of copying a record. A one-tick publication earns timing credit in the exercise. We have yet to find out whether Mara could read it.

## Sources and images

Use the [reading guide](../Readings.md#15--computation-in-the-physical-world) for the board specifications, scheduling theory and the incident on Mars. The pictured hardware supplies a sense of scale. The CPU, logging and storage budgets are classroom proposals.

- Slide 1 uses [Arduino Uno – R3](https://commons.wikimedia.org/wiki/File:Arduino_Uno_-_R3.jpg) by SparkFun Electronics, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). A resized JPEG is included. [Local image](uno.jpg)
- Slide 6 · [ATmega328P](https://commons.wikimedia.org/wiki/File:ATMEGA328P.jpg) by CCDBarcodeScanner, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](mcu.jpg) at presentation resolution. The clock and memory figures in the example come from the Uno R3 documentation.
- Slide 21 uses [NASA/JPL, PIA00903](https://commons.wikimedia.org/wiki/File:PIA00903.jpg), a view of the Mars Pathfinder lander from Sojourner on sol 39. Public domain in the US. A resized JPEG is included. [Local image](lander.jpg)

Take the 10 ms left for the round trip into [Chapter 16 · Communication and Timing](../Chapter16/README.md). An extra byte can cost Mara an entire polling interval.

[Chapter 14](../Chapter14/README.md) · [Course map](../README.md)
