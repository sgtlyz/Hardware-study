# 08 · Trade-offs and Design Decisions

**[SO-101](../SO101/README.md) · Build and calibrate one follower**

Ask for an assembly order using a single follower. Check the six IDs against their physical locations, finish assembly and calibration under supervision and retain one fit correction. Use the passive arm case for the trade-off argument.

Keep 08-assembly with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 2](../SO101/Reviews.md#review-2) gives the physical evidence to bring.

**Choosing a transmission · [Slides 31–40](Choices.pdf#page=31) · [Lab page 5](Lab.pdf#page=5)**

Compare two reductions on paper, then plan a low-cost build that keeps both the arm and the independent motor experiment intact. Pause on slide 38 and try the last lab page before reading the solution.

A coin at the end of a cardboard strip drops when you let go. Three coins on the short end can lift it again. Build the arm, then see whether you can predict how far the stack must move when the load changes position.

**Start with [Build.pdf](Build.pdf).** If you have ten minutes, a pencil, stiff card, tape and four matching coins, try page 7. If you have a split pin, build the upright rig on pages 3–6. Both versions are unpowered tabletop mechanisms for dummy loads. Neither carries a person or supports an arm.

## Put something on the desk today

1. Find a flat piece of stiff packaging at least 245 × 15 mm. Mark the pivot 90 mm from the left. The long end extends 155 mm to the right.
2. Choose [PatternA4.pdf](PatternA4.pdf) or [PatternLetter.pdf](PatternLetter.pdf). Print at 100% and check the scales. No printer is needed if you follow the dimensions on page 3 of the build guide.
3. Test the flat sweep before taping on any coins. The 12 mm paper post deliberately obstructs a half-size link. Remove it, add the two stops and only then stand the mounted rig upright.
4. Record three releases per setting. Use [Bench.html](Bench.html) offline to enter your own results and export a CSV before leaving the page. The paper log is on build page 8. Label every simulation and prediction separately.
5. Before trying the third station, write down what would surprise you. Save a photo or a measured sketch of the setup. The [Studio II review](Project.md) explains what to keep.

The 90 mm tail is new. The first test keeps the projected geometry from [Chapter 07](../Chapter07/README.md). The second compares a counterweight with the earlier spring concept. Mass, friction, spring stiffness and load limits do not scale with the paper pattern. Leave testing on people out of this project.

## Budget for one build

| Item | Need today | Cheapest route | US package example |
|---|---|---|---:|
| Card, panel, box, paper, stops | Scraps | Reuse packaging and brace the box with books | $0 if available |
| Four matching coins | One single and one stack of three | Retrieve after testing | No consumption |
| Pivot | One split pin | Borrow one or use the pencil balance | [$5.49 for 100](https://www.staples.com/acco-round-head-fastener-1-brass-100-box-a7071504/product_103572) |
| Tape | A few short strips | Use what is on hand | [$1.78 per roll](https://business.walmart.com/ip/Pen-Gear-Transparent-Tape-0-75-in-x1300-in-Clear-Color-1-Pack/5391849692) |
| Ruler, scissors, pencil | One of each | Borrow or reuse | Assumed available |

With those tools and supplies already on hand the build can cost **$0 in new spending**. The two illustrative US listings total $7.27 before tax, shipping or printing. These are reference prices checked in December 2026. Verify local availability. If you have to travel or order a whole pack, try the pencil version first. No printer, CAD subscription, scale, bearing, spring, electronics or 3D printer is required for the physical exercise.

## Work through the chapter

| Lecture | Studio work |
|---|---|
| [Slides 1–11](Choices.pdf) | Use [Lab.pdf](Lab.pdf) page 1. Find the weight at which two designs exchange places. Recheck the constraints before scoring. |
| 12–15 | Build pages 3–4 and lab page 2. Test a scaled collision and explain why the strip cannot establish full-size stiffness. |
| 16–23 | Run the balance. Reserve station C. Give [the brief](Brief.md) and [public.csv](public.csv) to a builder. |
| 24–30 | Open [challenge.csv](challenge.csv) after your prediction. Compare with [the review and marking guide](Review.md). Finish [Project.md](Project.md), including the section view and parts list. |

Allow about 60–90 minutes for the first mounted build, then two further sittings for the calculations, log and review. Existing SOLIDWORKS users can extend the native assembly. A dimensioned drawing on paper is sufficient for the low-cost route.

## Optional replay

The [Python review](review.py) uses only the standard library and the previous chapter's [mechanical model](../Chapter07/screen.py). Keep those folders together. Run the first two commands from Chapter08. For the third, save your exported file in that folder first. The fourth combines two changes that defeat both current candidates.

```console
python review.py
python review.py --challenge
python review.py --file my_trials.csv
python review.py --weight 0.70 --force 6 --span 130 --cover 19
```

## Credits and source files

Slide 1 shows a [four-beam balance](balance.jpg). [Glueball, Cent-o-gram-311](https://commons.wikimedia.org/wiki/File:Cent-o-gram-311.jpg), released into the public domain by the photographer. The build illustrations show the proposed rig. No physical measurements were used to produce the synthetic examples.

- Slide 14 · [Corrugated cardboard](https://commons.wikimedia.org/wiki/File:Corrugated_Cardboard.JPG) by Richard Wheeler (Zephyris), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](cardboard.jpg) at presentation resolution. Look along the torn edge before borrowing a stiffness estimate from solid stock.

[Next chapter · Modeling Physical Systems](../Chapter09/README.md) · [Lecture source](Choices.tex) · [Build source](Build.tex) · [Lab source](Lab.tex) · [A4 source](PatternA4.tex) · [US Letter source](PatternLetter.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
