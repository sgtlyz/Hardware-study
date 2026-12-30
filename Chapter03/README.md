# 03 · Signals, Noise and Information

[Week 02](../SO101/Study.md#week-02) · [Review 1](../SO101/Reviews.md#review-1) · [Station log](../SO101/Handoff.md)

Keep the brief reversal in the original film. A smoother trace can erase the event the operator needed.

**Semester reading** · [3–7](Signals.pdf#page=3)

<details>
<summary>Optional practice with an assistant</summary>

Request a causal smoother for a filmed hand sweep of the pointer. Hide one short reversal and time how late it appears. Preserve the raw frames for comparison with a wrist trace.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

A motion log records four positive speeds and then one negative speed. The person preparing a demonstration would like to smooth the trace. The colleague investigating a possible snag wants the exact moment the sign changed.

Start with [Signals.pdf](Signals.pdf). The first nine slides use averages and the uncertainty ideas from Chapter 2. Slides 10–13 introduce a rotating vector. Its horizontal coordinate is a cosine. If complex numbers are new, draw the five arrows on slide 11 first.

## One way through the chapter

- **45 minutes** · Stop after slide 2. Write down what a live reviewer can know at time zero. After slide 4, fill out page 1 of [Lab.pdf](Lab.pdf) before looking at the plotted averages.
- **45 minutes** · Work through slides 5–9. Try the slow reversal and a shared error. Keep the raw sample time distinct from the first filtered sign change.
- **50 minutes** · Read slides 10–13. Add one cycle of the vibration on paper. Derive a frequency at which the five-point average vanishes and one at which an alternating input survives.
- **45 minutes** · Finish slides 14–16 and the second lab page. Give a reviewer both time labels and one test that would expose the use of future data.
- **25 minutes** · Read [the worked review](Review.md) and revise the contract you would give an AI assistant.

Run [signals.py](signals.py) with Python 3 after making your prediction. From this directory, use `python signals.py` for the fast reversal and `python signals.py --speed 2` for the slow one. The script extends the four printed outputs by one sample. It also compares five-point averages at 20 and 50 Hz. All records are synthetic. Paper calculations are sufficient.

## Keep one failure for the next chapter

A stored mean can lose a vibration even when the raw samples contain it. Save both versions. The next experiment tests how much a recorder can miss *before* any averaging takes place.

## Photographs

- Slide 2 · [Triangle and square waves on an oscilloscope](https://commons.wikimedia.org/wiki/File:Oscilloscope_sine_square.jpg) by Xato, public domain (via Wikimedia Commons). [Included copy](traces.jpg) at presentation resolution. Compare a rounded peak with a sharp transition. The joint readings are synthetic.
- Slide 9 · [Dial indicator on a lathe](https://commons.wikimedia.org/wiki/File:Dial_Indicator_in_Use.jpg) by David English, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](indicator.jpg) at presentation resolution. Imagine the mount shifting before the first reading. The entire set can move together.

[Reading guide](../Readings.md) · [04 · Sampling and Reconstruction](../Chapter04/README.md)
