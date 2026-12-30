# 05 · Needs and Specifications

[Week 03](../SO101/Study.md#week-03) · [Review 2](../SO101/Reviews.md#review-2) · [Station log](../SO101/Handoff.md)

Before buying a robot, give a chute a fair chance at the same two pickup locations.

**Semester reading** · [2–6](Needs.pdf#page=2)

<details>
<summary>Optional practice with an assistant</summary>

Commission two ways to get a red foam cube into a blue tray. Include a passive chute. Define a false move and a failed release from the operator's point of view.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

## Optional full chapter

Mara reaches for a mug. She lets go of the switch halfway there. The prototype finishes the reach and the team counts a success.

Start with **[the 31-slide lecture](Needs.pdf)** and keep [the lab](Lab.pdf) beside it. This chapter opens Studio II. Chapter 4 taught us how much motion a record could establish. Here an accurate record still leaves room for disagreement about what the machine should do.

Allow about four hours in two sittings. A pencil is enough. All positions, timing limits and event histories are synthetic. No purchase, account, hardware or test on a person is needed.

## First sitting · Make a test out of a request

| Slides | Do before reading on |
|---|---|
| 1–5 | Write your first interpretation of the release. Identify a different interpretation that would make sense to somebody else. |
| 6–9 | On lab page 1, draw the desk and derive a tolerance. Open [Desk.html](Desk.html) locally to try a wider page and an uncertain placement. |
| 10–14 | Give a deadline a start and an end. Sketch a command pulse that a sampled display would miss. |
| 15–18 | Distinguish PASS, OPEN and FAIL. Check the timing controls in the second half of the offline experiment. |

## Second sitting · Review the build

1. Stop at slide 19 and mark lab page 2. Use the old score and the revised criteria on the very same movement records.
2. Read slides 20–25. Revise the sentence you wrote at the start. Preserve the reason for the change.
3. Use slides 26–28 and lab page 3 to [commission a comparison](Brief.md). Keep the last page and the extra file out of the first review.
4. Open lab page 4 when your predictions are on paper. Then compare with [one worked review and its marking guide](Review.md).
5. Finish slides 29–31. Take two competing briefs to Chapter 6. Keep the evidence that would make you withdraw each one.

## Optional replay

The first command uses the [public records](public.csv). The second reads the [reviewer's cases](challenge.csv). Run them from this directory with Python 3. The [script](review.py) uses the standard library. To try your own inputs, copy the public file under another name.

```console
python review.py
python review.py --challenge
python review.py --file my_trials.csv
```

Read the [record definitions](Brief.md#the-record) before editing a row. Download the HTML file before opening it. All controls work offline.

[Next chapter · Form, Function and Structure](../Chapter06/README.md)

[Reading guide](../Readings.md) · [Studio I project](../Chapter04/Project.md) · [Course map](../README.md)

## Photographs and sources

The Metropolitan Museum of Art designates the two collection images as public domain. The objects illustrate why a handle can matter more than the centre of a bowl. Neither is a scale model of the exercise.

- Slide 1, [mug.jpg](mug.jpg). [Mug](https://www.metmuseum.org/art/collection/search/5291), American, 1800–1830, 20.109.8. Gift of Robert Macauley Jackson, 1920.
- Slide 2 · [A hand reaches for a cup of coffee](https://commons.wikimedia.org/wiki/File:A_hand_reaches_for_a_cup_of_coffee.jpg) by [Nenad Stojković (Shixart1985)](https://commons.wikimedia.org/wiki/User:Shixart1985), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) (via Wikimedia Commons). [Included copy](reach.png) at presentation resolution. The hand and the handle are on different sides. Choose what counts as completing a reach.
- Slide 4, [porcelain.png](porcelain.png). [Cup with handle](https://www.metmuseum.org/art/collection/search/194893), possibly Sèvres Manufactory, 22.45.20. Joint Bequest of Harriet K. and Grace Wilkes, 1922.

[Lecture source](Needs.tex) · [Lab source](Lab.tex). Keep the photographs in the chapter directory when rebuilding.
