# 09 · Modeling Physical Systems

[Week 05](../SO101/Study.md#week-05) · [Review 3](../SO101/Reviews.md#review-3) · [Station log](../SO101/Handoff.md)

Mark the actual point that touches the cube. Two wrist orientations can share an origin and miss that point by different amounts.

**Semester reading** · [31–35](Models.pdf#page=31) · [44–46](Models.pdf#page=44)

<details>
<summary>Optional practice with an assistant</summary>

**Where the jaws land · [Slides 31–48](Models.pdf#page=31) · [Lab page 5](Lab.pdf#page=5)** · Pause at 46

Ask for a frame diagram from the supplied URDF. Hand-check one transform. Compare the predicted gripper frame against a physical pointer at two poses before claiming a fingertip position.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

Mara can rest a pencil on the page. Halfway through a line she wants to bring it back. A counterweight that helped her hold still now has to change direction with her.

**Open [Models.pdf](Models.pdf) and keep [Lab.pdf](Lab.pdf) beside it.** Try the two releases on slide 4 before reading ahead. You will decide how much of a drawing aid can be judged from the first movement of a strip of card.

## Coming back after a break

Nothing to buy or install. For the paper route, keep pages 1–4 of the lab and a copy of [the reserved observations](challenge.csv) folded away until page 3. The printed lab includes every training record it needs. The chapter takes about three hours over two sittings. Allow another half hour if you film the rig.

If you have the [Chapter 08 build](../Chapter08/Build.pdf), bring the measured sketch and the original release log. The same four coins, tape and strip will do. Check the contact mark, stops and coin centres against the sketch. If the joint or packet has changed, start a new setup. A pencil support works for the first direction. Use the mounted rig for video or use the supplied frame example. All physical work stays on the table with dummy loads.

| When | Try this | Keep |
|---|---|---|
| Slides 1–10 · 35 min | Draw the boundary twice. Move both packets while keeping the gravitational moment fixed. | Lab page 1 with the forces you kept and the ones you lost |
| Slides 11–19 · 45 min | Shade the allowable pairs of imbalance and resistance. Test a shortcut that worked at one station. | Lab page 2 and one proposal for a new observation |
| Slides 20–22 · 45 min | Give [the brief](Brief.md) and [public.csv](public.csv) to a builder. Keep C for yourself. | Lab page 3, two predictions saved before the reveal and a verdict afterwards |
| Slides 23–30 · 55 min | Compare a time prediction from torque alone with one using inertia. Use [Bench.html](Bench.html) locally to change the strip. | Lab page 4, the event times or a reason they remain unknown, and a recommendation |

Read [the worked review and 40-point guide](Review.md) last. If you have seen the Chapter 08 answers, use the new **spare** case on page 3. Both datasets and the timing example are synthetic. A real test needs its own source label.

## Replaying a log

The model uses the Chapter 08 header `setup,point,r_mm,pass,trials`. Each visit has exactly three D/U/S letters. Positions B, C and H put the single coin at 75, 112.5 and 150 mm. Rear centres run from 20 to 80 mm in steps of 5. A repeated visit can use the other pass, out or back. Preserve further repeats in a separate log. Use one file per installation when the earlier exporter calls them all `bench`.

The optional [Python program](model.py) uses the standard library and the [Chapter 08 reader](../Chapter08/review.py). Run these from Chapter09, keeping the course folders together. The first command uses only the spare B and H records. Save your predictions before the second command.

~~~console
python model.py
python model.py --reveal
python model.py --file ../Chapter08/public.csv --k 24 36
python model.py --file ../Chapter08/challenge.csv --k 24 36 --reveal
~~~

For an export from your own build, replace the filename and choose two offsets inside your training interval. Use `--f 3` for the lecture hypothesis or give your own nonnegative threshold in mm. With a combined file, the default calculation excludes C. Use `--reveal` to score it. With two files, use `--file training.csv --reveal --extra reserved.csv`. The extra file must contain only new C visits with matching setup names. Never give a combined file to a builder during a blind test.

OPEN means a bound or a usable test is missing. DISPUTED flags opposite unanimous visits at one setting. CONFLICT means no offset satisfies the strict clear directions at the chosen threshold. Try zero threshold before rejecting the whole family. In every case inspect the rows. A direction marked UNRESOLVED adds no inequality.

## Photographs and sources

- Slide 1 · [Big Black River Bascule Bridge, Mississippi, 1917](https://commons.wikimedia.org/wiki/File:Big_Black_River_Bascule_Bridge,_1917.jpg). Strauss Bascule Bridge Company, reproduced from its 1920 publication, fig. 4. Public domain. The visible overhead counterweight motivates the question. The strip does not reproduce this bridge's linkage. [Local image](bridge.jpg)
- Slide 23 · [Vernier photogate](https://commons.wikimedia.org/wiki/File:Vernier_Photogate.jpg) by Osanusi2151, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](photogate.jpg) at presentation resolution. Where you put the gap defines the crossing event. The coin exercise needs no new equipment.

[Next chapter · Dynamics and Energy](../Chapter10/README.md) · [Lecture source](Models.tex) · [Lab source](Lab.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
