# Hardware Systems

A technician changes the stop on a hinge, puts the sensors back on and gets four more degrees on the display. By Friday, a designer has to decide whether to credit the new part. The machinist would be happy to know that the arm clears the tray.

This course is about the judgment involved in making things with AI. You will work out what each person needs, decide what the instrument can establish and commission something they can try. Sometimes the most useful thing you can do for a project is to change what counts as success.

## Start here

Read [Engineering Judgment](Chapter00/EngineeringJudgment.pdf) for the course introduction. Then set aside 90 minutes for [Studio 01](Studio01/README.md). Begin with the [case sheet](Studio01/Case.pdf). Download [Review.html](Studio01/Review.html) and open it locally to test your decision. The first exercise works on paper or in a browser. No purchases or programming experience are needed.

By the final project, you should be able to take an idea from a few sentences to an AI-assisted prototype someone else can run, challenge and revise. You should know which conclusion you would defend, which choice you kept for yourself and what would make you change your mind. A simulation can establish how your rule behaves in the cases you tried. Claims about a physical build require measurements on that build.

## How we will work

In every studio, learn a technique by following the problem that made someone reach for it. Work through just enough mathematics to predict what it will do on a new case. Find out which assumption you relied on and what you would change if it failed.

In the shop, a reference block can tell us how far the reading has shifted at one position. The calculation on [pages 3–4 of the case](Studio01/Case.pdf#page=3) shows exactly when we can carry that correction over to the end of the swing. On page 6, try the same reasoning on a moving average that smooths a wearable motion log.

**Critique** means tracing a claim back to the conditions that would justify it. The same display reading can have two quite different histories. Find both and ask what evidence would distinguish them.

**Reflection** turns the inquiry back on our own choices. We chose to measure an angle. The machinist cares about clearance. If we start checking only clearance, someone investigating a snag may lose the motion record they needed.

**Judgment** means choosing what to do while some of that uncertainty remains. Name who takes the risk and give that person a way to question the decision.

Each studio puts those ideas to work in a design. Draw the boundary between the device, the assistant and the people who use the result. Give the assistant a [brief in ordinary language](Studio01/Brief.md). Ask for competing proposals, choose one and try to break the delivery with a case of your own.

## Course map

| Studio | Work to bring to the review | Status |
|---|---|---|
| [00 · Introduction](Chapter00/README.md) | A claim you might be willing to sign | Available |
| [01 · Evidence for a decision](Studio01/README.md) | A calibration tested on a fresh angle | Available |
| 02 · The purpose of a device | Two rival designs, including a simpler alternative | Planned |
| 03 · What a model leaves out | A prediction and a trial that could overturn it | Planned |
| 04 · Authority and interfaces | A working tool with a clear limit on its authority | Planned |
| 05 · Failure and responsibility | A failure demonstration and a recovery procedure | Planned |
| 06 · Independent project | A prototype another person can test and challenge | Planned |

## Technical references

The studios teach the principles needed for each decision. These earlier chapters go further into circuits, timing and sampling. Their numbering belongs to the original technical sequence. Each has a lecture, a lab and worked solutions.

| When you need to understand… | Reference | Offline experiment |
|---|---|---|
| Why connecting a recorder can move a reading from 90° to 72° | [01 · Measuring a joint angle](Chapter01/README.md) | [Connect a load](Chapter02/Bench.html) |
| Why the previous channel affects the next reading | [02 · Stored energy and settling time](Chapter02/README.md) | [Vary the sampling time](Chapter02/Bench.html) |
| How two different motions can leave the same samples | [03 · Sampling, aliasing and noise](Chapter03/README.md) | [Change the clock](Chapter03/Sampling.html) |

Download HTML files to run them locally. Keep each notebook with its CSV files. Unless marked as bench measurements, the data are synthetic.

[Course issues](https://github.com/sgtlyz/Hardware-study/issues) · [Contributing](CONTRIBUTING.md)
