# 01 · Measurement and Reality

[Week 01](../SO101/Study.md#week-01) · [Review 1](../SO101/Reviews.md#review-1) · [Station log](../SO101/Handoff.md)

Connecting the recorder changes the voltage. Carry that possibility into the camera test before blaming the sensor.

**Semester reading** · [5–11](Measurement.pdf#page=5)

<details>
<summary>Optional practice with an assistant</summary>

Ask the assistant to draw the meter branch in the [divider experiment](Lab.pdf#page=2). Reserve a third load. Keep a separate column for each predicted value, measured value and displayed value. Use that convention for servo telemetry.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

The recorder says 72°. An independent fixture holds the joint at 90°. If we can reproduce the voltage right down to the millivolt, there is still a question about what we have measured.

Start with [the illustrated lecture](Measurement.pdf). Give yourself 4–5 hours over two sittings. You need a pencil and algebra. A derivative appears in two of the design problems. The optional bench extension is separate from the no-purchase route.

## First sitting · Reconstruct the instrument

1. Read slides 1–5. Put the angle, terminal voltage and displayed angle on three lines. Write one test that can tell a change in voltage from a change in joint position.
2. Follow the sliding contact in the photograph on slide 6 into the drawing on slide 7. Use conservation of charge to derive the loaded voltage. Cover the worked example on slide 14 until you can explain where the missing 0.33 V went.
3. On slides 15–19, choose a resistor before looking at the optimum. Draw the second meter if you propose using one. Its current must go somewhere.
4. Use slides 20–23 and [Lab.pdf](Lab.pdf), page 1. Predict the reading of two sealed devices at a third load. Commit to an interval before opening [trial3.csv](trial3.csv). The [optional notebook](Lab.ipynb) uses the Python standard library. Keep it beside the CSV.

## Second sitting · Decide what to change

Use slides 24–30. Download [Bench.html](Bench.html) and open it offline. Set the previous channel to ground, then supply. Compare a longer acquisition with a longer wait after the switch opens. Try the 100 kΩ load and repeat. Keep the two explanations for a low reading separate.

Solve the problems on page 3 of the lab. Page 2 is an optional extension for a supervised teaching bench. Finish slides 31–34, then compare your reasoning with [Solutions.pdf](Solutions.pdf). The point values grade the calculations. Use the following design review to judge the interpretation.

## Design review · A cable across a soft support

The recorder will move to a wearable prototype. Suppose routing a cable across the support might change its motion. Give an assistant the brief on slide 33. If you work alone, treat the two proposals on slide 32 as its response.

Keep one electrical test to yourself. For example, choose a new angle and recorder input resistance. Ask for the terminal voltage, displayed angle and model assumptions. Test one mechanical explanation separately. Save one paragraph explaining what change you would authorize and the observation that would make you reverse it.

<details>
<summary>One way to check the handoff</summary>

At 60° with a 100 kΩ track, 200 kΩ load and 3.30 V supply, the unloaded output is 1.10 V. The source resistance is 22.22 kΩ. Expect 0.990 V and a 54° display. Adding 18° now overshoots by 12°. The commissioning brief should require a record of the paired sensor and recorder.

For a separate mechanical test, use a compliant fixture with a repeatable applied load and an independent optical reference. Change the cable routing while keeping the electronics and supply fixed. A shift in the optical record challenges an electrical-only explanation. A null result applies to the loads and routing you tried. No test on a person is needed here.

</details>

[Course readings](../Readings.md) · [Next chapter · Calibration and Uncertainty](../Chapter02/README.md)

## Photograph credits

- Slide 1, [rotary.jpg](rotary.jpg) — [SparkFun Electronics, Rotary Potentiometer COM-09939](https://www.sparkfun.com/rotary-potentiometer-10k-ohm-linear.html). [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/).
- Slide 6, [contact.jpg](contact.jpg) — [Junkyardsparkle, Single-turn potentiometer with internals exposed, oblique view](https://commons.wikimedia.org/wiki/File:Single-turn_potentiometer_with_internals_exposed,_oblique_view.jpg). [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The two labels are editable TikZ overlays. The photograph shows another example of the same mechanism.
- Slide 19, [redboard.jpg](redboard.jpg) — [SparkFun Electronics, Activity Guide for SparkFun Tinker Kit, Circuit 2](https://learn.sparkfun.com/tutorials/activity-guide-for-sparkfun-tinker-kit/circuit-2-potentiometer). [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The blue wire runs from the wiper to A0 on this 5 V breadboard circuit.

The photographs are reproduced at presentation resolution. [SparkFun's image use announcement](https://news.sparkfun.com/735) covers attribution and reuse. The 3.30 V hinge circuit and the two unknown devices are examples for calculation. No measurements are inferred from the photos. Keep all three JPG files in the same folder as Measurement.tex when compiling.
