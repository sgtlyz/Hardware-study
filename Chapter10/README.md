# 10 · Dynamics and Energy

**[SO-101](../SO101/README.md) · Predict where the gripper will land**

Request a gravity-moment estimate for a raised arm and a small foam cube. Derive the change when you double the horizontal reach. Record assumptions about link masses and acceleration.

Keep 10-moment with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 3](../SO101/Reviews.md#review-3) gives the physical evidence to bring.

**What the shoulder feels · [Slides 32–48](Energy.pdf#page=32) · [Lab page 5](Lab.pdf#page=5)**

Derive the effort for a single link, then let the elbow move. Use the gripper Jacobian to check the sign of a payload moment. Pause on slide 46 and try the last lab page before reading the solution.

Mara overshoots the corner of a window in her drawing. Getting the pencil back takes a quick reversal. The support had felt beautifully balanced while she paused. That test told her very little about the correction.

**Start with [Energy.pdf](Energy.pdf) and [Lab.pdf](Lab.pdf).** You can do the whole chapter on paper with a calculator. A second route uses the [offline experiment](Bench.html) to change the packet positions, the placement error and the fraction of energy recovered on the return. No new spending, software installation or prior physical recording is required.

## If you put the arm away last term

B30 means one coin at B, 75 mm right of the pivot, and a stack of three centred 30 mm to its left. H55 moves the single coin to 150 mm and the stack to 55 mm. Use the same strip, taped packets and joint. The centreline mark lies 100 mm to the right of the pin. Its crossing line is 3.5 mm below level.

For the optional video, check the assembly against [Build.pdf](../Chapter08/Build.pdf), pages 5–6, and the [previous timing instructions](../Chapter09/Lab.pdf), page 4. Use the unpowered mounted arm only. Keep both stops in place, with the post removed and the mark visible before contact. The pencil balance has a moving contact. Use the supplied frames for that version. A changed installation gets a new name.

The physical exercise ends at a line drawn on the panel. The catch, return drive, energy store, prescribed reversal and 90° sweep are thought experiments. No powered apparatus or human loading is involved.

## Two sittings

| Work | Time | Keep for the review |
|---|---:|---|
| Slides 1–11 and lab page 1 | 35 min | A sketch with the positive angle and four event records |
| Slides 12–16 and lab page 2 | 35 min | Predictions of time, speed and energy for both layouts |
| Slides 17–21 and lab page 3 | 40 min | One closed work balance and a torque estimate for the reversal |
| Slides 22–27 | 25 min | A limit on the short-angle approximation and two surviving models |
| Slides 28–31 and lab page 4 | 45 min | A prediction made before the reveal and a second verdict with uncertain placement |

Allow another half hour if you film a trial. The optional derivation on slide 23 uses a change of variables. For paper calculations, use slide 11 at the ink line and the exact work formula on slide 15.

Give a builder [Brief.md](Brief.md) and [public.csv](public.csv). Keep [challenge.csv](challenge.csv) folded or closed until you have picked the test. The builder can be you on a separate sheet. Read [the worked review and marking guide](Review.md) last. All supplied records are synthetic, including those carried over from Chapter 09. The two candidate sets are hypotheses.

## Running the experiment

Open the offline page locally after extraction. Change B30 to H55 without changing the other controls. Try the virtual quarter turn, then go back to the ink line for the reserved test. The page displays predictions only. Keep your notes separately.

[energy.py](energy.py) is optional and runs on Python 3 with the standard library. From Chapter10, run the first two commands before the reveal. The second changes the fraction of arrival energy returned on the lift. It leaves the release prediction alone.

~~~console
python energy.py
python energy.py --recovery 0.5
python energy.py --reveal
~~~

For a new trial copy [record.csv](record.csv) to `my_frames.csv` and add one row per release. Run `python energy.py --file my_frames.csv`. The Chapter 09 D/U/S log has no timestamps and cannot be used as a time record. Preserve it separately. The two models are fixed in this replay. No number is fitted to your file.

| Field | Meaning |
|---|---|
| source, setup, trial | Use synthetic or observed, an installation name and a unique trial ID for that source and setup. |
| point, r_mm | B, C or H and the actual rear centre in mm, from 20 to 80. Decimals are accepted. Record the intended tick separately when the placement differs. |
| fps, release_lo, release_hi | Constant rate in frames/s, last supported frame and first free frame. Keep the raw clip. For variable rates use timestamp differences on paper. |
| event = hit | frame_lo is the last frame above the line. frame_hi is the first at or below it. |
| event = clear | Leave frame_lo empty. frame_hi is the last frame through which a downward crossing could reliably have been seen. |
| event = missing | Leave both event frames empty. A concealed mark gives no time. If the release itself is unobservable, leave the clip in the notebook outside this replay. |

INSIDE means a predicted time lies within the frame bracket. NOT EXCLUDED means the model permits the observed delay or absence of a downward crossing. OPEN leaves a missing observation unscored. FAIL flags a disagreement under the declared geometry, release and observation assumptions. Inspect the clip before naming the cause.

## Sources

The [flywheel photograph](flywheel.jpg) on slide 1 shows a stationary steam engine at the Deutsches Museum in Munich. [Wilfredor, 2024, via Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Stationary_steam_engine_flywheel,_Deutsches_Museum.jpg), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The picture illustrates a different design purpose for inertia. It is independent of the tabletop experiment.

- Slide 30 · [Beam engine flywheel at Markfield](https://commons.wikimedia.org/wiki/File:Beam_Engine_flywheel%2C_Markfield_Sewage_works%2C_N15.jpg) by sludgegulper, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/) (via Wikimedia Commons). [Included copy](rim.jpg) at presentation resolution. Compare these spokes with the full wheel on slide 1. Neither photograph tells us the mass distribution.

[Next chapter · Identification and Observability](../Chapter11/README.md) · [Lecture source](Energy.tex) · [Lab source](Lab.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
