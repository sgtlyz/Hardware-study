# 16 · Communication and Timing

**[Single motor](../Workshop/README.md) · Close the loop on a separate motor**

Request a decoder for an observation carrying five angles and a jaw value. Delete a key and change a timestamp in copies. Check refusal and preserve one full original record.

Keep 16-bus with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 4](../SO101/Reviews.md#review-4) gives the physical evidence to bring.

**A joint report in transit · [Slides 36–52](Communication.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)**

Budget a shared bus, then corrupt one saved observation. Separate the properties checked by the course adapter from those a hardware integration must still supply. Pause on slide 50 and try the last lab page before reading the solution.

Mara finds a curious line in the rehearsal log. The controller sent one more byte than it did on the last run. The laptop finished four milliseconds later. Sending the byte took a tenth of a millisecond.

Keep the [Chapter 15](../Chapter15/README.md) decision on the desk. The controller owns the only live display and keeps the release stamp. The laptop does the arithmetic. This leaves 10 ms for both directions of the trip, including the time spent waiting for someone to read the request.

Open [Communication.pdf](Communication.pdf) and [Lab.pdf](Lab.pdf). Try the public ledger before slide 28. **Stop at slide 30**, sign page 4 and only then open the second workload. Allow about four hours across two sittings. No purchases, installations, electronics or online accounts are required.

## The job

On the paper arm a dot sits 100 mm to the right of the pin. One coin sits 75 mm right. A stack of three sits 30 or 28.5 mm left. We reuse the [Chapter 13](../Chapter13/Review.md) predictions on the original attested A fixture. The inspection line is 1.90 mm. A number on the display can call for inspection. It cannot command an actuator.

The release is at 2 ms. A prediction for 82 ms needs 60 ms of lead, so write by 22 ms. The [Chapter 14 reviewer](../Chapter14/README.md) still removes the number when it expires or the operator pauses. The timeline now has 50 µs resolution. On this grid the first expired reading is 22.05 ms. The earlier whole-millisecond grid sampled that state at 23 ms.

By the end, you should be able to explain an apparently disproportionate delay, locate the queue that must honor a priority rule and tell a reviewer which timing claims can be supported by two clocks. You will use those claims to choose a link and negotiate a different service if the host misses a read.

## Two sittings

| Time | Work | What to keep |
|---|---|---|
| 30 min | Slides 1–9 and lab page 1 | A bit-level drawing and the complete message budget |
| 45 min | Slides 10–18 and page 2 | A seven-event timeline, including the last byte at each end |
| 45 min | Slides 19–26 and page 3 | Two timing explanations for one log and a counterexample to a driver assumption |
| 40 min | Slide 27, [Brief.md](Brief.md), page 4, then slides 28–30 | A signed plan and assumptions |
| 45 min | [Trial.pdf](Trial.pdf) and page 5 | The original results and a revised timing commitment |
| 35 min | Slides 31–35 and [Review.md](Review.md) | A score out of 40 and the delay record for Chapter 17 |

## Run the comparison

**Paper.** Use the printed rows. Convert the offset and pause from microseconds to milliseconds once. Draw vertical lines at the local instants of the host polls. Move the final request bit across one line. Leave the reply path unchanged.

**Browser.** Extract the archive and open [Bench.html](Bench.html) locally. It includes just the public data. Start with *edge*, select Plain and press **+1 byte up**. Compare the request arrival and pickup times. Select *phase*, move to Decision and look at the two reviewers. Change the offset from −2150 to +1850 µs and locate a poll that moved, if you can. Finally, try *bulk* on Fast and Priority. Record which bytes each policy makes wait.

**Builder.** Give an AI or a classmate a clean folder with only the [commission](Brief.md) and [practice.csv](practice.csv). Ask for the timing trace and the first counterexample to a simpler design. Keep the trial, check program, slides and worked review on your side. One person can do both jobs with two sheets of paper.

**Python.** The [reference replay](link.py) uses the Python 3 standard library. From the Chapter16 directory, use the first line for public cases. The second reads a copy you have edited. Save the last two for after completing page 5. They include [challenge.csv](challenge.csv).

~~~console
python link.py --trace
python link.py --file copy.csv
python link.py --reveal
python link.py --reveal --period 2000 --trace
~~~

Times in the program are integer microseconds. A trace lists the first time of each visible mode. Each lasts until the next change. In the table, mode means the local decision at W. False and lost count individual 50 µs readings across the whole run. A dash in the service column indicates a waiver.

## What we have assumed

The full-duplex UART, both rates, message sizes, queue snapshots and host appointments are teaching assumptions. Host and local clocks differ by a constant during each row. There are no corrupted frames, retransmissions or overlapping releases. The controller can withdraw a number while the worker is busy. A real display needs a measured response, and one eligible instant says little about whether a human can read it.

The [reading guide](../Readings.md#16--communication-and-timing) connects the experiment to UART framing, network delay, Classical CAN and clock synchronization.

- Slide 1 · [Nine-pin D-sub connector](https://commons.wikimedia.org/wiki/File:9_pin_d-sub_connector_male_closeup.jpg) by Mike1024, public domain (via Wikimedia Commons). [Included copy](pins.jpg) at presentation resolution. Pin count alone does not tell us the data rate, voltage levels or framing.
- Slide 5 uses [USB to Serial Converter With CH340T IC](https://commons.wikimedia.org/wiki/File:15938_-_USBtoSerial_1.jpg) by SparkFun Electronics, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The [included preview](serial.png) is a PNG. The slide trims the margins.
- Slide 34 · [Saleae Logic8](https://commons.wikimedia.org/wiki/File:Saleae_Logic8_IMG_2876.jpg) by Myself248, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/) (via Wikimedia Commons). [Included copy](analyzer.jpg) at presentation resolution. A digital transition can mark a software event. A visible change needs its own observation.

Take the 12 ms and 20 ms delays to [Chapter 17 · Feedback and Control](../Chapter17/README.md). Each command now changes the next measurement.

[Chapter 15](../Chapter15/README.md) · [Lecture source](Communication.tex) · [Lab source](Lab.tex) · [Course map](../README.md)
