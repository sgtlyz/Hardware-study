# 21 · Robustness and Reliability

[Week 11](../SO101/Study.md#week-11) · [Review 5](../SO101/Reviews.md#review-5) · [Station log](../SO101/Handoff.md)

Take the locator out and put it back. Compare the new cluster with the five measurements you saved in week 4.

**Semester reading** · [14](Reliability.pdf#page=14) · [36–39](Reliability.pdf#page=36)

<details>
<summary>Optional practice with an assistant</summary>

**After the tray is remounted · [Slides 36–41](Reliability.pdf#page=36) · [Lab page 6](Lab.pdf#page=6)** · Pause at 39

Commission a repeatability test. Remount the tray locator. Keep every approach, missed pick and refusal. Report spread separately from systematic placement error.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

## Optional full chapter

The repair holds. Mara presses pause and no new command reaches the drive. Her mug is still a few centimetres from the shelf.

One engineer wants the support to fade faster. A second points out that the mug has to go somewhere in the meantime. They agree to watch the next tenth of a second together. One will read the torque at the end. The other will measure how far the hinge has moved.

You will work out how much room those two demands leave a designer. Then the shop will send you a schedule of use. Keep the same two designs on the table. By the end you should be able to say which claim you would sign, who is most likely to notice its weakness, and which missing record you would ask for first.

Start with [Reliability.pdf](Reliability.pdf) and [Lab.pdf](Lab.pdf). The printed route needs a pencil and a calculator. All hinge records are synthetic. The two limits are teaching assumptions. This exercise involves no purchase, connected device or test on a person.

## Two sittings, about four hours

| Time | Read and do | Keep |
|---|---|---|
| 20 min | Slides 1–5 and lab page 1 | A counted demand and a sketch of the handover |
| 40 min | Slides 6–10 and page 2 | Two edges of a passing interval |
| 45 min | Slides 11–16 and page 3 | A pair of counterexamples and a proof about all constant multipliers |
| 25 min | Slides 17–18 and the first part of question 10 | Two forecasts before slide 19 |
| 40 min | Slides 19–27 and the rest of page 4 | A claim with a denominator, a reason to reconsider it and a signature |
| 50 min | [Trial.pdf](Trial.pdf) and page 5 | Three predictions, the audit and a revised decision |
| 20 min | Slides 28–35 and [Review.md](Review.md) | A mark out of 40 and two tests for Chapter 22 |

**Stop at slide 27.** Sign page 4 before opening the trial. Cover everything below the red line while you predict. Complete page 5 before continuing to slide 28. Keep the first decision visible even if you change your mind.

## Returning after a break

In [Chapter 20](../Chapter20/README.md) the local gate could remember a pause even as the software restarted. Here we grant it that property. Only a pause that lasts at least 100 ms gives us the full observation. A return at exactly the deadline comes immediately after we read the instruments.

Our hinge starts in balance. At pause the drive receives a request for zero. In the first model its torque begins to decay immediately. An upward torque still helps carry the load, so a quicker withdrawal leaves more downward motion. The viscous hinge model from [Chapter 17](../Chapter17/README.md) lets you calculate that motion by integrating the unbalanced torque. Slide 8 shows the integration. The table on page 2 gives you the decay factors if you prefer to start with arithmetic.

## The offline bench

After extracting the archive, open [Bench.html](Bench.html) in a browser. It contains its own data and works offline. Record any result you want to keep before closing it.

1. Start with **49 ms** and **51 ms**. Read the Stock row. Then try a lighter load. The graph's horizontal axis is the actual half-time. Its two curves divide unlike physical quantities by their respective limits.
2. Choose **47–53 ms** in the second section. The load slider changes the single run above. This section still considers every load from 16 through 20. The delay slider now sets the largest allowed lag, including every smaller one.
3. Predict the morning scores on paper before checking the third section. There the response law stays fixed. Move just the pairing slider. Save a table of four joint weights that would make you reconsider your choice.
4. In the last section, keep the number of passes fixed and change how many verdicts were lost. The separate foldout on zero failures uses a fresh, hypothetical experiment.

## Send the job to a builder

Give a person or an AI assistant only [Brief.md](Brief.md) and [practice.csv](practice.csv) in a fresh folder. Keep the trial, your signature and the supplied solution outside it. Ask the builder for the exact conditions behind a failure. Pick one row and reproduce the motion by hand before accepting the comparison.

The reference [reliability.py](reliability.py) uses the Python 3 standard library. From this chapter's directory run

```sh
python reliability.py --trace
python reliability.py --scale 94 --box 20 47 53 0
python reliability.py --zero 30
```

The four box arguments are maximum load, lowest and highest stock half-times, and maximum onset delay. They affect only the worst-case calculation. The CSV rows have their own times and weights. Use `--file copy.csv` to try your own schedule.

After completing page 5, run `python reliability.py --reveal --scale 94 --box 20 47 53 10 --trace`. The [second schedule and timing cases](challenge.csv) and the [audit ledger](ledger.csv) answer separate questions. The audit has no measured load or response time. Keep it separate from the schedule.

## Reading and image credits

The [reading guide](../Readings.md#21--robustness-and-reliability) pairs Stanford's notes on uncertain data with Penn State's treatment of sampling and NIST's discussion of reliability and binomial limits.

- Slide 1 shows three main parachutes in the [U.S. Army account of the 2018 Orion test at Yuma](https://www.army.mil/article/211599/final_nasa_orion_test_at_yuma_proving_ground_a_rousing_success), [local preview](orion.png). Slide 2 describes a different event, [NASA's deliberate two-main test](https://www.nasa.gov/missions/artemis/orion/nasas-orion-lands-safely-on-two-of-three-parachutes-in-test/).
- Slide 3 · [Hands holding a cup of coffee in Quebec City](https://commons.wikimedia.org/wiki/File:Hands_holding_a_cup_of_coffee%2C_Quebec_City.jpg) by Wilfredo Rodríguez (Wilfredor), [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) (via Wikimedia Commons). [Included copy](grip.jpg) at presentation resolution. The hands must take up any load the support sheds before the cup meets the shelf.
- Slide 6 · [Solenoid valve on a pneumatic actuator](https://commons.wikimedia.org/wiki/File:Solenoid_valve_on_an_on-off_pneumatic_valve_actuator.jpg) by Pierre.hamelin, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (via Wikimedia Commons). [Included copy](valve.jpg) at presentation resolution. Separate the electrical command from the first mechanical response. The decay curve is a classroom assumption.

Carry one falsifiable requirement and one open question about Mara's task into [Chapter 22 · Verification and Validation](../Chapter22/README.md).

[Chapter 20](../Chapter20/README.md) · [Lecture source](Reliability.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
