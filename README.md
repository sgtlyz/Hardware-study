# Hardware Systems

Lock a hinge at 90°. The meter says 90° too. Plug in a recorder and it says 72°.

Did the hinge move? Did the meter miss something? Before you reach for a screwdriver, try changing just one connection.

## Ten minutes at the bench

Download [Bench.html](Chapter02/Bench.html) and open it in a browser. No parts, packages or internet connection are needed after download.

1. Choose **Plug it in**. Connect the 100 kΩ load and watch the displayed angle. Give the recorder more time. Does it help?
2. Choose **Swap channels**. Leave the hinge alone and switch the previous input from Ground to Supply. Predict the direction of the error before you switch back.
3. Choose **Beat the clock**. Find the shortest setting that passes both tests. Keep the number. Chapter 2 shows how to calculate it.

## Course materials

| Chapter | Lecture | Experiment | Worked answers |
|---|---|---|---|
| [00 · Introduction](Chapter00/README.md) | [The joint and the course map](Chapter00/Introduction.pdf) | Inspect a mounting error on slide 2 | [Acceptance tests](Chapter00/Introduction.pdf#page=11) |
| [01 · Measuring a joint angle](Chapter01/README.md) | [Why does the voltage drop?](Chapter01/Measurement.pdf) | [Lab](Chapter01/Lab.pdf) · [Notebook](Chapter01/Lab.ipynb) | [Solutions](Chapter01/Solutions.pdf) |
| [02 · Stored energy and settling time](Chapter02/README.md) | [Why does channel order matter?](Chapter02/Settling.pdf) | [Lab](Chapter02/Lab.pdf) · [Notebook](Chapter02/Lab.ipynb) | [Solutions](Chapter02/Solutions.pdf) |

A pencil and the PDFs are enough for the core problems. The notebooks use the Python standard library. Download the whole chapter to keep its CSVs beside the notebook. The readings are simulated unless explicitly marked as bench measurements.

## Where the hinge leads

Start with a rotary potentiometer. Once you can explain a bad reading from a single wire, replace the potentiometer with two inertial sensors on removable mounts. Now the angle depends on both clocks, both mounts and the estimator. The final test is to hand the parts to someone else and see whether they can rebuild the instrument and reproduce your results.

The introduction outlines 26 technical chapters. The table above lists what you can study today.

| Chapters | Question |
|---|---|
| 01–04 · Physical models | Can a model predict a reading you haven't seen? |
| 05–09 · Electronics and firmware | Where did the missing sample go? |
| 10–14 · Mechanical design | Can you remove a sensor and put it back at the same angle? |
| 15–18 · Actuation and power | What can a small motor move on the bench? |
| 19–22 · Estimation and control | Can two good sensors disagree about a rigid joint? |
| 23–26 · Integration and testing | Can a second person reproduce the result? |

Allow roughly four to seven hours per technical chapter. The first four chapters have a no-purchase route. Real mounting accuracy and repeatability require a physical build. The separate powered exercise uses a supervised bench.

[Open course issues](https://github.com/sgtlyz/Hardware-study/issues) · [How to contribute](CONTRIBUTING.md)
