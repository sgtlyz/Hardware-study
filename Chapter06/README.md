# 06 · Form, Function and Structure

**[SO-101](../SO101/README.md) · Build and calibrate one follower**

Have the assistant trace weight and cable loads through the five axes and gripper. Check each interface against the follower assembly and photograph the first printed fit coupon.

Keep 06-axis with the assistant's [brief and reply](../Workshop/motion-review/SKILL.md), your independent check and the decision. [Studio 2](../SO101/Reviews.md#review-2) gives the physical evidence to bring.

**The fixture and the arm · [Slides 34–43](Structure.pdf#page=34) · [Lab page 5](Lab.pdf#page=5)**

Follow the load from the jaw to the table. Work out why a narrower bearing pair can see a much larger force than the cube weighs. Pause on slide 41 and try the last lab page before reading the solution.

Leave a spring lamp unplugged overnight. In the morning the shade is still where you left it. That is a lovely feature in a lamp. Mara has just let go of a switch to change the direction of a reach, and we need to decide how much of that persistence she would want in an arm support.

Open the **[43-slide lecture](Structure.pdf)** and the [four-page lab](Lab.pdf). Allow about four hours in two sittings. You can do the whole chapter with paper, a ruler and a calculator. The fixture and the records are fictional. Keep the exercise off the body.

## First sitting · Sketch the reach

| Slides | Work to do before going on |
|---|---|
| 1–6 | On lab page 1 mark the point where the reach changes. Draw a plan view of each desk. Turn to the side view for the bench calculation. |
| 7–10 | Try to draw the same outward detour on both mechanisms. Decide whether you will hold the radius or let the slider find its own position. |
| 11–17 | Start page 2. Draw the force diagram twice, first for the arm and then for the sliding piece. Check the pin force at the level pose. |
| 18–21 | Predict the sign at vertical before you look at slide 20. If you have not used derivatives, compare the spring energy at nearby angles instead. |

## Second sitting · Review a design

1. Work through slides 22–27 and finish page 2. Open [Stand.html](Stand.html) locally and vary the load. Find a pose where the spring helps lift but the tip has run out of inward travel.
2. Read slides 28–31. Use [the commission](Brief.md) and [the public cases](public.csv) with page 3. Keep a case for yourself. The page includes a candidate to review without an assistant.
3. Open page 4 and [the additional cases](challenge.csv) after writing your prediction. Compare your decision with [one worked review](Review.md). Revise a specific sentence in your original brief.
4. Take slides 32–33 to the next review. Send the two attachment loads separately, with the drawing that shows where each acts.

## Optional replay

Save the HTML file locally before opening it. It works offline. For a second implementation run the [Python model](model.py) from this directory with Python 3 and the standard library. For the last command, first save your own copy of the public cases as my_cases.csv.

```console
python model.py
python model.py --challenge
python model.py --file my_cases.csv
```

A dash in the reduction column means the tips do not share a position or the requested point is blocked. Read the [input definitions](Brief.md#the-file) before changing a row.

[Next chapter · Materials and Physical Constraints](../Chapter07/README.md)

[Previous chapter](../Chapter05/README.md) · [Reading guide](../Readings.md) · [Course map](../README.md)

## Photographs and sources

- Slide 1, [lamp.jpg](lamp.jpg). [Anglepoise Type 1227](https://commons.wikimedia.org/wiki/File:Type_1227_desk_lamp,_Anglepoise,_designed_by_George_Carwardine,_manufactured_by_Herbert_Terry_and_Sons,_1935_-_Design_Museum,_Kensington_-_London_-_DSC01571.jpg), design by George Carwardine, photograph by Daderot at the Design Museum, London. [CC0](https://creativecommons.org/publicdomain/zero/1.0/).
- Slide 32, [base.png](base.png). [Anglepoise desk lamp](https://commons.wikimedia.org/wiki/File:Anglepoise1227.jpg), photograph by CATMANUM, 2006. Released into the public domain by the photographer.
- The two lamp photographs illustrate how springs connect to a frame. The dimensions and computed forces belong to the classroom example.
- Slide 33 · [Metal door hinge](https://commons.wikimedia.org/wiki/File:Metal_door_hinge.jpg) by Santeri Viinamäki, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](joint.jpg) at presentation resolution. Locate the pin axis and the fasteners that transfer load to the frame.

[Lecture source](Structure.tex) · [Lab source](Lab.tex). Keep all three photographs beside the lecture source when compiling.
