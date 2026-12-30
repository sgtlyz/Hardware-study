# 22 · Verification and Validation

[Week 12](../SO101/Study.md#week-12) · [Review 5](../SO101/Reviews.md#review-5) · [Station log](../SO101/Handoff.md)

Specify where the entire cube must lie and how long it must stay there. A single red patch cannot answer both questions.

**Semester reading** · [21](Verification.pdf#page=21) · [36–39](Verification.pdf#page=36)

<details>
<summary>Optional practice with an assistant</summary>

**A witness for delivery · [Slides 36–41](Verification.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)** · Pause at 39

Request an acceptance test for the sentence “put the red cube in the blue tray.” Challenge a trial with correct joint positions and a cube outside the tray.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

## Optional full chapter

Mara brings the mug back to the shop. The technician has a recording of the last pause, with two green lights beside it. Mara brings a drawing of the shelf.

She puts her pencil against the front edge. “I still have to get past this bit.”

Keep both records. The technician may have done an excellent job on a test that leaves Mara's difficulty untouched. Your job is to find out how far you can trust the test and decide what to change in the brief.

Open [Verification.pdf](Verification.pdf) and [Lab.pdf](Lab.pdf). A pencil, a ruler and a basic calculator are enough. All hinge data and dialogue are fictional. The limits are classroom choices. Work on the drawings and simulated records only. You need no parts, software installation, account or participant.

## Two sittings

| Time | Work | What to keep |
|---|---|---|
| 20 min | Slides 1–6 and lab page 1 | Three drawings and an observation that could contradict each claim |
| 35 min | Slide 7, question 4, then slides 8–10 and page 2 | An independent answer table and two clock predictions before slide 11 |
| 35 min | Slides 11–17 and page 3 | An instrument report that can leave a decision open |
| 30 min | Slides 18–21 and question 10 | A drawing that exposes a missing dimension |
| 45 min | Slides 22–24 and question 11 before slide 25 | Two paths through the same points |
| 20 min | Slides 25–27 and question 12 | A signed decision about alignment |
| 40 min | [Trial.pdf](Trial.pdf) and page 5 | Two assessments of the same motion under different instructions |
| 20 min | Slides 28–35 and [Review.md](Review.md) | A mark out of 40, a revised brief and a disputed restart |

**Stop after slide 27.** Sign page 4 before opening the independent trial. Cover the part below its red line. Finish question 13 before reading the second task, then finish question 14 before slide 28.

## Returning after a break

In [Chapter 21](../Chapter21/README.md), a local pause stopped new commands. Torque took time to decay. A fast withdrawal let the hinge fall farther. A slow one left it pushing upward. The shop therefore checked torque and angular travel 100 ms after the button event. We keep both limits, including equality.

Here a camera follows a mark near the bottom of the mug. We care about the entire path while Mara lines up the mug. The drawing places a virtual line 0.90 mm below the starting point. We allow the mark to touch that line. Write down whether you think Mara would accept that convention. A line on paper exerts no force. The motion calculation ends before any physical collision is modeled.

One unit change makes the lab much easier. Express the two shop limits as 5000 µN·m and 5000 µrad. Express the line as 900 µm. Use exact integers until you calculate a bound between frames.

## Four experiments on the laptop

Extract the archive and open [Bench.html](Bench.html) locally. The page works offline. Each of the four sections has a different purpose. Save your decisions on the lab sheet before you close it.

1. **Between two frames.** First draw your two paths. In Near, select **Hide frame**. The mark's last observed position stays put. Explain what the red path now permits. Restore the frame, then withdraw the speed bound. Compare Far.
2. **Verify the recorded pause.** Select Edge. Look at the intervals before touching the error controls. Try a smaller torque error. Specify what experiment would justify using it. Selecting another record restores the original bounds.
3. **Try to break the display.** Enter exact values. Give the second channel a failing value on its own. A program that gets every row right by calling its own implementation to generate the answers has taught you little.
4. **Move the mark.** Hold the half-time fixed and compare the two radii. This separate model places two marks on the same rotating arm. Moving the actual load would require another torque calculation.

## Work with an AI builder

Give the builder only [Brief.md](Brief.md) and [practice.csv](practice.csv) in a clean folder. Leave the lab, the supplied program, your expected values and the [reserved records](challenge.csv) outside it. Keep the choice of task and the release decision yourself. Ask for a program you can run on a new file without sending the trial back to the builder.

The supplied [acceptance.py](acceptance.py) uses the Python 3 standard library. From this directory run

```sh
python acceptance.py --probe 5001 4400
python acceptance.py --trace --case near
python acceptance.py --trace --case sparse
python acceptance.py --unbounded
```

The probe compares exact inputs against a deliberately faulty display. The audit uses the full instrument readings. Try a fresh row with `python acceptance.py --file copy.csv --trace`. After page 5 use `python acceptance.py --reveal --trace` to audit the reserved records. The software cannot decide which task the person intended.

## Reading and photographs

The [reading guide](../Readings.md#22--verification-and-validation) links the shop review to NASA systems engineering, MIT 16.842 and JCGM guidance on measurement decisions.

- Slide 1 shows [Good and Massimino during EVA 4](https://science.nasa.gov/image-detail/sts-125-ms1-good-and-ms4-massimino-during-eva4-28249064771-o/), NASA, [256 px preview](hubble.png). [STS-125 Mission Control Status Report 13](https://science.nasa.gov/missions/hubble/sts-125-mcc-status-report-13/) describes how the handrail obstructed the capture plate. Slide 2's imagined bench result is a classroom example.
- Slide 3 · [Stacked espresso cups](https://commons.wikimedia.org/wiki/File:Stacked_white_espresso_cups_arranged_neatly_in_a_modern_cafe_setting.jpg) by [Nenad Stojković (Shixart1985)](https://commons.wikimedia.org/wiki/User:Shixart1985), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) (via Wikimedia Commons). [Included copy](stack.jpg) at presentation resolution. Pick the two edges that would meet first during placement. The photo supplies no scale.
- Slide 12 · [Opened 13-track Gray-code absolute encoder](https://commons.wikimedia.org/wiki/File:Gray_code_rotary_encoder_13-track_opened.jpg) by Mike1024, public domain (via Wikimedia Commons). [Included copy](encoder.jpg) at presentation resolution. The disc has a reference pattern. Relating its zero to the arm requires a mounting convention. The classroom bounds are independent of this encoder.
- Slide 34 · [STS-125, EVA 4, working inside Hubble](https://commons.wikimedia.org/wiki/File:STS-125_EVA4_Working_inside_Hubble_2.jpg) by NASA, public domain (via Wikimedia Commons). [Included copy](access.jpg) at presentation resolution. A closer view of the work area for the same spacewalk. The picture illustrates access and does not establish which bolt was stuck.

Bring the unresolved restart decision into [Chapter 23 · Safety, Ethics and Responsibility](../Chapter23/README.md).

[Chapter 21](../Chapter21/README.md) · [Lecture source](Verification.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
