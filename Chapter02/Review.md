# One defensible review

## Paper replay

Cover the last column while you work. Each line represents a separate pair of installations. The independent reference change is known in this constructed exercise. It is available to the reviewer only. All entries are in degrees.

| Run | Endpoint Mon → Tue | Fixed block Mon → Tue | Reference change |
|---|---|---|---|
| R1 | 73 → 77 | 43 → 47 | 0 |
| R2 | 73 → 77 | 43 → 43 | +4 |
| R3 | 77 → 77 | 47 → 43 | +4 |
| R4 | 73 → 77 | 45 → 45 | 0 |
| R5 | 75 → 79 | 45 → missing | +4 |
| R6 | 76 → 76 | 46 → 46 | 0 |

For each row, write down Tuesday’s endpoint minus Monday’s. Then subtract the change observed at the fixed block. If a required reading is missing, write “repeat”. Try flagging estimated gains of at least 2°. Compare the two lists with the reference column. Try 5°.

---

## What I thought I was measuring

I first chose C. Its average absolute error is about 1.33°, against 2° for K. I had silently assumed that an instrument better at reporting individual angles would also be better at measuring a change.

Look down the columns on the case sheet. K always reads 2° high on these trials. If that offset survives tomorrow’s installation, subtracting Monday’s reading cancels it. At 75°, C reads 73°, 75° and 77°. Merely moving from installation I to III produces the entire effect the designer hopes to see. The largest spread is 0° for K and 4° for C. Both meet the old 5° limit.

I would try K first for changes across installations. Three installations give me a reason to test that choice. They do not guarantee stable offsets on the fourth. For absolute clearance near a tight limit I would revisit the choice.

## The inference

A 75° hinge with a −2° error reads 73°. On Tuesday it could reach 79° with the same error, or stay at 75° while the error moves to +2°. Both display 77°. In the first account, the 45° block would read 43° twice. In the second it would read 43° and 47°, **if each installation adds the same offset throughout the swing**.

I can sign “The displayed endpoint increased by 4° after the stop and the mounting both changed.” I would withdraw even that sentence if the log turned out to pair two different fixtures. I cannot yet attribute the increase to the new stop.

## What the rule buys us

| Run | Endpoint only | With block | What happened at 2° |
|---|---|---|---|
| R1 | +4, flag | 0, skip | The check removes a false flag. |
| R2 | +4, flag | +4, flag | Both catch the gain. |
| R3 | 0, skip | +4, flag | A shift hid a real gain. |
| R4 | +4, flag | +4, flag | Both flag an unchanged hinge. |
| R5 | +4, flag | Open, repeat | Tuesday’s block check is missing. |
| R6 | 0, skip | 0, skip | Both skip a stationary endpoint. |

The first rule gives two false flags and one miss. The second gives one false flag, no misses among the five resolved cases and one open case. At 5°, both rules miss R2 and R3. The first also misses R5. The second still leaves R5 open. These six deliberately chosen examples tell us nothing about failure rates in a shop.

R4 is possible if the error is zero at the block but changes from −2° to +2° near the endpoint. R2 and R4 have identical *corrected gains*. Every threshold on that number treats them alike. Their raw block readings do differ. To close that loophole, imagine another real gain of 75° to 79° with the same endpoint errors of −2° on both days and zero error at the block. It shares **all four displayed readings** with R4. No rule that sees only those four readings can separate the two histories without further assumptions.

I would ask the technician to compare the old and new stops against an independent scale near the endpoint under the same load, holding the sensor installation fixed. If the old setup cannot be reproduced, I would leave the historical causal claim open. A new paired trial could still guide the next design.

## Checking the correction on pages 3–4

For R3, Monday’s endpoint corrects to 77 − 47 + 45 = 75°. Tuesday’s corrects to 77 − 43 + 45 = 79°. The four-degree change comes entirely from our assumption that the block shift also occurred at the endpoint.

Let the remaining errors be δ₁ and δ₂. The reported change exceeds the true change by δ₂ − δ₁. If each error lies between −u and +u, the most extreme pair has opposite signs.

| Bound on each day | Possible true change given +4° corrected | What I would sign |
|---|---|---|
| 1° | +2° to +6° | The arm went farther, conditional on the bound. |
| 2° | 0° to +8° | No increase is still possible. |

I would look for checks against a separate reference near the endpoint across fresh installations, including uncertainty in that reference. A handful of good trials cannot establish an unconditional worst-case bound. A claim about the stop causing the increase needs a comparison that isolates the stop.

### My extra check

When the two blocks stretch from 20° apart to 22° apart on the display, the scale factor is 22/20. The displayed distance from the first block is 33°. Dividing by 1.1 gives 30° of travel above 45°. The extra block paid for itself here because it let me estimate a scale factor.

The curved example is trickier. We used up both observations fitting the line. A line through two distinct points always passes through them, so a perfect fit offers no independent check on straightness. At 75°, the curved error has magnitude (75 − 45)(75 − 65)/150 = 2°.

I picked **70°** for my independent check. Both candidate hinges reach it. That matters because one of them may stop at 73°. The accurate instrument would read 70° both days. With the curved errors it would read about 69.17° and 70.83°. If I only have Tuesday’s installation, I can still compare 70° with 70.83°, provided my reference and reading precision can distinguish them. I cannot reconstruct Monday’s mounting from Tuesday’s test.

I would write down both predictions before collecting the reading. If I used the new point to fit a curve, I’d need fresh evidence to evaluate that curve. Even an exact match here would leave open other error shapes and changes with load.

### A new instruction for the assistant

> Keep the observations used for fitting separate from my independent check. Show me what each model predicts at my chosen angle before I reveal its reading. Mark estimates outside the span of the reference blocks. If the models still agree within our reading precision, tell me what extra observation you would seek.

## Where I would put the decision

Let the technician record the fixture and installation IDs, the two endpoint readings, the fixed-block values, units and times. The replay returns a proposed inspection action and the readings it used. A missing check triggers a repeat under the corrected rule. The report writer can see every flagged, skipped and open case. Giving the instrument only a green light would hide R5 from the person who can arrange a second trial.

For a private inspection list I might accept another false flag to avoid missing R3. For a public claim about the redesign, I want that independent comparison. The same observation carries different weight because people will act on it differently.

## Changing my mind about the task

If the machinist only needs clearance, I would start with a physical gauge at the tray edge under the intended load. That gives a direct answer about fit on that assembly. It cannot tell me the size of a change or locate an intermittent snag. Keeping a motion log on every unit costs time and generates records someone has to interpret. I would keep the gauge for routine work and bring back motion logging on disputed assemblies. If snags regularly escaped that arrangement, I would reopen it.

Here’s my revised request.

> Let the machinist record clearance directly. Keep the original readings on disputed assemblies and leave room to explain a snag. Show me one assembly that clears the tray but would still frustrate its user. Before we drop continuous logging, tell me how we would notice that case.

## A shared error on page 5

For the same additive reference error on both days, that term disappears. The difference of the two independent mounting errors has variance 2 × 0.4² = 0.32 square degrees. Its standard uncertainty is **0.566°**. With independent reference errors, the variance becomes 2 × (0.6² + 0.4²) = 1.04 square degrees. The standard uncertainty rises to **1.020°**.

A shared scale may drift or have angle-dependent error. Using the same piece of equipment does not by itself establish a common additive term. With a uniform model on [−1°, +1°], the standard uncertainty is 1/√3 ≈ 0.577°. The specified maximum magnitude remains 1°.

## The installation trial on page 6

The installation means are 73.5°, 75° and 76.5°. Their average is 75°. Their sample standard deviation is 1.5°. The entire range within A is only 0.2°. These statistics describe different kinds of variation. Repeating a reading without touching the straps cannot test what happens when they are refitted.

With independent, representative installation means of common variance, 1.5/√3 ≈ 0.866° estimates the standard uncertainty due to sampling in the **average of the three means**. It does not predict the spread of the next individual mean. It also carries no guarantee of coverage. The observed mean on C already lies outside that proposed interval. Only three groups inform the estimate.

I would compare both stops within each mounting and alternate or randomize their order across fresh installations. Keep the load, rest period and independent reference the same. A consistent result in both orders weakens the simple explanation that the second run always looks better. Replacing a stop might itself move the sensor. I would record a block check before and after each swap.

I would sign “With the fixture held at 75°, the three installation means ranged from 73.5° to 76.5°.” It reports what happened without promising anything about a fourth installation.

## Review your own work

- **Mechanism.** Can you predict a reading on an unfamiliar input and identify the step where your assumption enters the calculation?

- **Critique.** Can someone reconstruct two different histories from your numbers? Name the assumption that distinguishes them.
- **Reflection.** Whose idea of success did you start with? Identify a consequence that made you change or defend it.
- **Architecture.** Trace one missing observation to the person responsible for acting on it. Identify what is lost at one interface.
- **Making.** Supply a runnable result, a prediction recorded in advance, a trial the implementer never saw and a revision that another person can retest. Mark a paper-only design as awaiting implementation.

A different design can meet all four criteria. A claim about the physical device still needs physical evidence.
