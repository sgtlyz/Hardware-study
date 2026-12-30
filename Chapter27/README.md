# 27 · Independent Capstone Project

[Week 14](../SO101/Study.md#week-14) · [Review 6](../SO101/Reviews.md#review-6) · [Station log](../SO101/Handoff.md)

Hand over the original sketch, the revised locator and the trial record. Let someone else use your rule on a new installation.

**Semester reading** · [33](Capstone.pdf#page=33) · [37–43](Capstone.pdf#page=37)

<details>
<summary>Optional practice with an assistant</summary>

**The next operator · [Slides 37–45](Capstone.pdf#page=37) · [Lab page 7](Lab.pdf#page=7)** · Pause at 43

Commission the handoff for one SO-101 follower. Give the reviewer two unseen cube placements and ambiguous scenes. Reproduce the entire cycle, defend the failures and deliver a revised fixture or brief.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

## Optional full chapter

The arm reports that it reached the tray. The film shows a cube perched on the rim. Keep both records for the reviewer.

Build something a second person can set up and challenge. For the primary project follow [one follower, one pick](../SO101/README.md), [the trial sheet](../SO101/Lab.pdf) and [review 6](../SO101/Reviews.md#review-6). Use the [same defense](StudioReview.md) for all routes.

## Alternative projects

In the following case, a technician replaces a lead and a loose loop catches the corner of the carriage. Choose the [integrated motion bench](../Workshop/Reviews.md#review-6), the [loose-lead fixture](Build.pdf), return to the tabletop arm from Chapter 8 or bring a small mechanism of your own. Leave a record of an assumption you had to change. A well-supported decision to hold a design can earn full credit.

Start with [Capstone.pdf](Capstone.pdf), [the project](Project.md) and [Lab.pdf](Lab.pdf). Budget 8–12 hours across four sittings. For the passive worked route, use paper, scrap card, a short cord, removable tape, a ruler and a pencil. Added cost is zero if these are already on hand. No model subscription, electronics, machine shop, human testing or CAD license is required. The separate paper route covers the analysis and rehearsal. Mark the physical build outstanding until you have made one.

## Passive case study

| Sitting | Work | Keep |
|---|---|---|
| 1 · Choose | Slides 1–10, [Project.md](Project.md) and lab page 1. Estimate the reach before slide 12. | Two sketches, a budget and two acceptance tests |
| 2 · Build | Slides 11–28 and lab pages 2–3. Give the [builder copy](Brief.md) to an assistant or critique the supplied example. Use [Build.pdf](Build.pdf). | Prototype, [raw log](Log.csv), checked calculation and one correction |
| 3 · Challenge | Slides 29–31. Sign lab page 4. Open [Trial.pdf](Trial.pdf) only then. Use page 5 separately for the printed case and your own remount. | Two records, one private condition and a revision |
| 4 · Defend | Slides 32–36, lab page 6 and [worked review](Review.md). Repeat the revised test. | [Handoff](Handoff.md) and [Studio VI defense](StudioReview.md) |

## Try the desk experiment

Extract the course and open [Bench.html](Bench.html) in a browser. Move the card along the track. Compare routes A, B and C. On B switch to adverse dimensions and shift cord through the guide. The drawing shows a possible V-shaped arrangement. It makes no prediction about friction, loading or which path an actual cord will take. [Build.pdf](Build.pdf) includes a full-size pattern, hand-drawing dimensions and an optional SOLIDWORKS sketch exercise.

Copy [Log.csv](Log.csv) for new observations. Use one row per position or event. Use observation_state for measured, contact, outside or unknown. Leave unreadable numeric fields blank. Put installation changes, card rotation and service events on their own rows. Keep your notes, even when they disagree with the calculation.

## One operation, two ways to run it

Use Python 3.9 or later in Chapter27. All programs use its standard library. The first command runs the local [calculation](clearance.py) on all [three examples](cases.json). The next two start the local [MCP adapter](adapter.py), first with a held operation, then with a single grant. Follow the [skill](span-review/SKILL.md) by hand or give the steps to an assistant. The host does not run a model or install a skill.

~~~text
python clearance.py
python adapter.py --case B --trace
python adapter.py --case B --allow --trace
python checks.py
~~~

The adapter uses the [Chapter 26 client](../Chapter26/client.py), including the same one-request-at-a-time stdio transport and dated 2026-07-28 revision. Keep Chapters 24–27 together. It exposes only bound_span. The client checks delivery and matching copies. The reviewer checks the argument and decision independently. No release or movement operation is available. These local examples provide no cross-client compatibility guarantee.

To work with a new span, copy one inner object from cases.json into my-span.json, without the outer case name. Run `python clearance.py --file my-span.json` or `python adapter.py --file my-span.json --allow`. Record a different result for each span. Whole-mm integer inputs from 1 to 10000 are accepted. The anchor depth may also be zero. Use a common datum.

| Field | Meaning | Conservative rounding |
|---|---|---|
| run_min_mm | Smallest horizontal separation d | Down |
| length_max_mm | Longest available length L during motion | Up |
| edge_min_mm | Least card depth H | Down |
| anchor_max_mm | Greatest anchor depth a | Up |
| width_max_mm | Largest projected width w, centred on the model line | Up |
| required_mm | Minimum required clearance R | Up |

COVERED means the bound suffices under these assumptions. OPEN leaves the guarantee unresolved. The signed floor is in hundredths of a millimetre. A negative floor does not establish contact. A missing premise, inconsistent measurement or failed service task can block handoff even when the returned bound covers the target.

## Photographs

These are distinct Wikimedia Commons previews scaled to fit. The lecture credits each creator by the image. The licenses apply to the respective photographs.

- Slide 1 · John Abella, [Prusa i3 Printer – Wiring Mess](https://commons.wikimedia.org/wiki/File:Prusa_i3_Printer_-_Wiring_Mess_(8965234358).jpg), June 4, 2013. [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). [Preview](printer.jpg). The photograph shows a build in progress.
- Slide 7 · ekd gelenkrohr GmbH, [Cable drag chain-metal](https://commons.wikimedia.org/wiki/File:Cable_drag_chain-metal.jpg), August 6, 2006. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [PNG preview](carrier.png). A closed metal carrier illustrates a different way to confine a path.
- Slide 20 · Mauro Cateb, [Metric feeler gauge](https://commons.wikimedia.org/wiki/File:Metric_feeler_gauge.jpg), November 18, 2021. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [PNG preview](gauge.png). Consider whether inserting one leaf can displace the lead.

[Reading guide](../Readings.md#27--independent-capstone-project) · [Chapter 26](../Chapter26/README.md) · [Lecture source](Capstone.tex) · [Build source](Build.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Checks](checks.py) · [Course map](../README.md)
