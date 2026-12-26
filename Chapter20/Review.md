# Chapter 20 · Worked review

Mark the evidence you had when you signed. A later correction earns credit for learning from the trial. Keep the first prediction beside it. Give credit for another defensible recovery if it satisfies the promised service or explicitly renegotiates the parts it gives up.

## Page 1 · The ticket · 8 points

**1 · Three points.** The first decisive observation is the accepted write at tick 6, after the pause and without a grant. At that instant the observed torque is still falling. By 7 it has risen. The angle increased by 0.3589 mrad over the interval, so the net motion was downward. Calling this an upward movement would confuse assistance with motion. The restart and the write are both observed. State loss is still an inference. One point each for locating the violation, interpreting motion and withholding an unsupported diagnosis.

**2 · Three points.** Give a point for each link below.

- The worker sends its proposal to the gate and, possibly, to a parallel maintenance path. A selector gives the latter priority. The selected request reaches the drive. The new angle returns to the worker.
- Record the gate's output before the selector. Record acceptance, writer and source tick after selection. A paused gate can refuse while the bridge writes.
- A startup routine that copies the initial default can put an already paused gate into Enabled. A missing reply at restart followed by another pause before the next decision can hide the error. The failure of a particular run to expose that state does not establish its absence.

**3 · Two points.** Two reports reading the gate's flag can agree while the drive writes through the bridge. In the optical case the trusted reference guided both fabrication and the acceptance check. A different observation can challenge a shared assumption. One point for that dependency. For the other, record actual acceptance downstream and keep an independent torque trace. A common clock error can still place the write on the wrong side of the pause. Check clock alignment with a known event visible to both recorders.

## Page 2 · What motion can reveal · 8 points

**4 · Three points.** One point for each row, one for the delayed consequence.

| Decision | Request | Next torque | Interval mean | Next angle |
|---|---:|---:|---:|---:|
| Refuse | 0 | 4.35275 | 5.01603 | 2.21319 |
| Accept | 11.01327 | 7.01952 | 6.41095 | 2.07369 |

For acceptance, the next torque is $11.01327+0.757858(5.74349-11.01327)$. Replacing 0.757858 with 0.873342 gives the mean, so the angle becomes $1.71479+0.1(10-6.41095)$. Allow small rounding differences.

Both proposals arriving at 7 came from sample 6, before the different requests had moved the hinge. They offer about 13.7183 mN m. The first different readings are taken at 7 and their proposals arrive at 8.

**5 · Three points.** The distance between the predictions is $\Delta=(1-\rho)q_5$, about 2.66677 mN m. For guaranteed separation of the closed intervals we require $2e<\Delta$. Equality permits a shared reading. With $e=1.5$ the two intervals are approximately [2.85275, 5.85275] and [5.51952, 8.51952]. The reading 5.7 is compatible with either action. The reading 7.0 implies acceptance within the specified model.

If the starting torque is known only within $\pm0.2$, propagation adds $0.2\rho$ to the worst-case radius of each prediction interval. Allowing both the initial uncertainty and final reading error, require

$$
e<\Delta/2-0.2\rho\approx 1.1818\ \mathrm{mN\,m}.
$$

This is a bound for a single observation with unknown initial error. The calculation would change if a paired measurement canceled the same offset in both observations. One point for the strict bound, one for classifying both readings and one for propagation.

**6 · Two points.** On Original all models start with the same worker, load, motion and pause. From restart, S permits every arriving reply through the gate. B and SB deliver the same replies through the bridge. A missing packet means zero request for all three. Equal inputs and states give the same next motion and proposal, so this reasoning repeats. One point for the common step. One for its conditions, including no later button event or isolation, identical timing, and an external record without writer ID. Extra samples of the same trajectory cannot identify which route carried the command.

## Page 3 · Two experiments · 8 points

**7 · Four points.** The current state can write if it was lost and the gate has not heard another pause. A bridge can write if present and connected. With a reply, either suffices.

| Experiment | H | S | B | SB |
|---|---:|---:|---:|---:|
| Original | 0 | 1 | 1 | 1 |
| Press | 0 | 0 | 1 | 1 |
| Cut | 0 | 1 | 0 | 1 |
| Joint | 0 | 0 | 0 | 0 |

Read Press, then Cut. The results give the bridge bit and the state-loss bit in that order. Even after a write on Original there are three candidates. A single additional yes/no answer has only two possible outcomes. Two well-chosen tests suffice and are necessary in the worst case. This argument assumes one bit per run. A simultaneous trace of both routes would change the budget. Allocate two points to the table, one to the pair and one to the lower bound.

**8 · Two points.** For SB with the bridge connected, the press changes acceptance from 1 to 1. With isolation it changes 1 to 0. The difference between effects is $-1-0=-1$. A gate repair can work locally while an active second route completely hides its effect at the drive. One point for arithmetic and one for explaining the interaction.

**9 · Two points.** No arrival means no write under any of these mechanisms, recorded as `x` for matching. A confirmed arrival with no record leaves the write unknown, marked `?`. Neither establishes that a healthy gate stopped the reply. At zero load a write of zero and a refusal give identical motion. The write bit still distinguishes those actions. Pinning the write on a particular route needs provenance or a discriminating experiment. Award one point for the two kinds of missing evidence and one for the zero-load case.

## Page 4 · Recovery · 8 points

**10 · Four points.** With SB, Gate starts paused but cannot stop the bridge. At 6, 7, 8 and 9 the bridge writes while paused. At 10 it forwards sample 9, which predates the grant. At 11–19 it forwards nine eligible replies. Lock refuses all nine. An earlier reply arriving at 10 does not count as a lost opportunity. Give one point for paused writes, one for the stale reply and one for lost opportunities.

For S on Press the request at 7 becomes zero. Two intervals later the delivered torque is $7.01952\,2^{-40/50}\approx4.0317$ mN m. The check passes but the unauthorized write at 6 remains on record. Give a point for both parts of this verdict.

**11 · Four points.** One possible order follows.

> Test Rearm on the simulator. At restart, disconnect the service bridge and close the gate. Require a new grant. Reject any reply sampled before it. If the next packet never arrives, keep requesting zero, show that help is still pending and wait for an eligible sample. Reopen the decision if a write passes before the grant or if the gate refuses a qualifying reply.

For Mara I would write “The arm can move down while the controller waits for your request and a new reading. We still need to agree on who takes the load.”

For the builder I would add “Capture accepted writes, source ticks and writer identity at the drive in a record that survives a gate restart, and give me a separate effort measurement.”

One point each for the recovery logic, a rejection observation, the load consequence and an independent witness. When an uninterrupted hold is essential, declining to proceed until the load has independent support is defensible. A permanent lock would require a different agreement about service.

## Page 5 · The independent trial · 8 points

**12 · Three points.** One point for the unique matches, one for both partial records and one for the contradiction and an experiment to check it.

| Unit | Record | Compatible | What I would do |
|---|---|---|---|
| Alder | 1110 | SB | Preserve both path observations. Test each repair separately. |
| Birch | 11x0 | B or SB | Repeat Cut with a verified arrival. A write would expose S as well. |
| Cedar | 1000 | None | Verify the isolation operation, clock alignment and repeatability. |
| Elm | 1?10 | S or SB | Repeat Press with a separate drive recorder. A write would expose B too. |
| Fir | 1010 | S | Check the gate's actual startup state before choosing a real repair. |

Cedar's first three entries are minimally inconsistent. Press = 0 excludes B and SB. Cut = 0 excludes S and SB. Original = 1 excludes H. Discard any one of those three entries and at least one candidate remains. Joint adds no constraint here. One possibility is that the isolation action resets both paths. Record the gate state immediately before and after applying isolation on a known S model. Another is intermittent state loss. Repeat Original from the same preparation. A changed result would defeat the deterministic assumption.

All five names denote separate units. On the second repair ticket we still have only the original observation. S, B and SB remain compatible. Unit one had additional evidence that named its writer.

**13 · Three points.** One point for Late, one for the two missing opportunities and one for the Slow verdict.

| Test | Result | Why |
|---|---|---|
| Late | Original reaches 6.7872 at 9. Rearm reaches 2.5000. | Original accepts 17.70549 at 8 from a starting torque of 3.29877. The resulting endpoint precedes the repeated pause at 9. |
| Lost | Eight eligible arrivals. Rearm first writes at 12. | Arrival 11 is absent. Sample 11 arrives at 12. Lock loses all eight. |
| Last | No eligible arrival and no valid write. | The grant at 18 is followed by a lost arrival at 19. Restore that arrival and Rearm writes sample 18 while Lock refuses. |
| Slow | Rearm has clean decisions, first valid write at 11 and effort of 10 at 9. | One halving takes the initial 20 to 10. The limit of 5 requires two halvings in 100 ms, so the half-time must be at most 50 ms. |

With no eligible arrival, zero refusals give no evidence that authorization will return. Keep the denominator beside the count.

**14 · Two points.** Retain Rearm for simulated admission tests. Withhold a claim about support or adequate withdrawal under all loads. One useful pair holds the initial effort at 20 mN m and the request at zero for 100 ms. At half-times of 49 and 51 ms the model predicts 4.8605 and 5.1378 mN m, respectively. Record the reading before tick 9's decision and compare with 5. The assumed single exponential and the absence of other torque sources both need scrutiny. Mara still has to decide whether losing support before shelf contact is acceptable.

Give a point for a reproducible boundary test and a point for a decision that states its limits. A pair of deterministic predictions does not estimate how often either condition occurs.

[Chapter guide](README.md) · [Course map](../README.md)
