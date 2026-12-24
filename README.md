# Hardware Systems

Hardware Systems is a self-study course in mechatronics. You’ll learn circuit analysis, mechanical design, embedded programming and control by building an instrument that measures the angle of a robotic joint.

The joint is a tabletop hinge with a scale you can read by eye. In the first few chapters, you’ll compare that scale with the reading from a rotary sensor. Later, you’ll mount a motion sensor on each arm of the hinge and combine their readings to estimate the angle.

The final project includes a handoff. A classmate or lab partner will use your drawings, code and instructions to rebuild the instrument and repeat your measurements. Even a small shift in the way a sensor sits on its mount can change the result.

## Getting started

Start with [Chapter 0 · Introduction](Chapter00/Introduction.pdf). Slide 4 maps the course. Slides 11–14 show how to test the finished instrument and what you should be able to do on your own.

You’ll need algebra, basic calculus and enough Python to read a data file. The course assumes no prior circuit analysis. Allow about four to seven hours per technical chapter. You can work through the first four chapters without buying equipment.

## Available chapters

| Chapter guide | Lecture | Practice | Review |
|---|---|---|---|
| [00 · Introduction](Chapter00/README.md) | [Project and course map](Chapter00/Introduction.pdf) | Inspect the sensor mount on slide 2 | [Acceptance tests](Chapter00/Introduction.pdf#page=11) |
| [01 · Measuring a joint angle](Chapter01/README.md) | [Sensor voltage and loading](Chapter01/Measurement.pdf) | [Lab](Chapter01/Lab.pdf) · [Notebook](Chapter01/Lab.ipynb) | [Solutions](Chapter01/Solutions.pdf) |
| [02 · Stored energy and settling time](Chapter02/README.md) | [Charging and sampling](Chapter02/Settling.pdf) | [Lab](Chapter02/Lab.pdf) · [Notebook](Chapter02/Lab.ipynb) | [Solutions](Chapter02/Solutions.pdf) |
| [03 · Sampling, aliasing and noise](Chapter03/README.md) | [Motion between samples](Chapter03/Sampling.pdf) | [Lab](Chapter03/Lab.pdf) · [Notebook](Chapter03/Lab.ipynb) | [Solutions](Chapter03/Solutions.pdf) |

The labs include a paper version. If you use a notebook, download the chapter folder so the CSV files stay beside it. The calculations use the Python standard library. Lab data are simulated unless marked as bench measurements.

## A ten-minute experiment for Chapters 1 and 2

The rotary sensor produces a voltage that changes as the hinge turns. A recorder reads that voltage and displays the corresponding angle. In the [virtual lab](Chapter02/Bench.html), the hinge stays at 90° while you change how the recorder takes its measurement.

Download **Bench.html** and open it in a browser. It runs offline.

1. **Plug it in.** Connect the recorder’s 100 kΩ load. The displayed angle falls to about 72°. Chapter 1 explains how connecting a second device changes the voltage.
2. **Swap channels.** The recorder reads several inputs in turn. Change the input it reads just before the hinge from Ground to Supply. Watch which way the angle shifts.
3. **Beat the clock.** Find the shortest sampling time that keeps both readings within 0.25° of 90°. Chapter 2 shows how to calculate that time.

## Sampling a moving joint in Chapter 3

The hinge now swings two degrees to either side of 90°. Download [Sampling.html](Chapter03/Sampling.html) and open it offline. The first six readings fit two different motions. Turn on **Show continuous motion**, then choose **Change the clock** to see the two sets of readings separate.

## Course plan

The introduction outlines 26 technical chapters in six parts. The table above lists the chapters available now.

| Chapters | What you’ll work on |
|---|---|
| 01–04 · Physical models | Predict a sensor reading and test the prediction on a new trial. |
| 05–09 · Electronics and firmware | Connect a sensor to a controller and record samples with timestamps. |
| 10–14 · Mechanical design | Design a removable mount and measure how much its alignment changes after reassembly. |
| 15–18 · Actuation and power | Choose a motor and power supply for a separate, supervised bench exercise. |
| 19–22 · Estimation and control | Combine two sensor readings and test how a controller responds to delays and missing data. |
| 23–26 · Integration and testing | Build the instrument, document it and have another person repeat your tests. |

You can test the calculations in simulation. To measure mounting accuracy and repeatability, you’ll need a physical build.

[Course issues](https://github.com/sgtlyz/Hardware-study/issues) · [Contributing](CONTRIBUTING.md)
