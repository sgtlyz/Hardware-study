# Chapter 19 · Worked review

Use this after the trial. Give credit for a different decision if its author can name the contract it satisfies, show where it conflicts with Mara's request and keep that conflict visible. A change to the agreement needs Mara's approval. Mark the reasoning that was on record before the trial separately from later corrections.

## Page 1 · A button at the shelf · 8 points

**1 · Three points.** One point for each of the following links in the argument.

- An angle reading goes to a worker that proposes effort. The proposal returns with a source tick to the local gate. The drive acts on the gate's request and moves the hinge. That motion changes the next reading.
- Mara can reach the gate locally. The gate can refuse every proposal. The worker may continue calculating but has no other route to the drive. A competing writer would defeat the argument.
- A separate observer reads the delivered effort. A copy of the outgoing command would tell us very little about a slow drive.

**2 · Two points.** If the mug is hanging over the edge of the shelf, holding height for a moment might let Mara move it sideways. That would require the support to keep carrying the load. Once the mug has touched down, the same upward correction can lift it away again. The shelf can take the mug's weight only after contact. Who carries the arm is a separate question. Ask Mara to describe what should happen if she presses pause just before contact. Give a point for the competing tasks and a point for identifying the load paths and eliciting a choice.

**3 · Three points.** One example, a point for each line and one for evidence of support.

> 80 ms — Pause received. New corrections blocked. Last output 10 mN m.
>
> 100 ms — Corrections still blocked. Output reading unavailable. Press resume to request help again.

Provide a local way to repeat the pause, flag an unexpected restart and retain its timestamp for review. A display claiming a pause should use acknowledgment from the gate. It should show a disagreement if the monitor sees a subsequent write. To claim that the shelf carries the mug, look for contact reaction sufficient to balance its weight and check its motion. Zero command establishes neither reaction nor rest.

## Page 2 · Two branches after a press · 8 points

**4 · Two points.** The initial angle is 1.25 mrad. The arriving 10 mN m agrees with the torque already delivered and balances the load. No motion means the new sample proposes 10 again. Reapply the same argument through tick 3. At 80 ms the gate sees sample 3 and a pause. One point for the equilibrium, one for identifying the packet.

**5 · Four points.** With time measured in ms, let $\lambda=\ln 2/H$ and $b=20\lambda$. Then

$$
\bar a_k=\frac{1}{20}\int_0^{20}\left[u+(a_k-u)e^{-\lambda t}\right]\,dt
=u+(a_k-u)\frac{1-e^{-b}}{b}.
$$

For a strictly falling response the mean lies above the endpoint. Using the endpoint throughout makes the fall in support look larger and the hinge move too far.

| Interval | Request | Start | Mean | End | Next angle |
|---|---:|---:|---:|---:|---:|
| 4, pause | 0 | 10 | 8.7334 | 7.5786 | 1.3767 |
| 5, refuse | 0 | 7.5786 | 6.6187 | 5.7435 | 1.7148 |
| 5, accept | 10 | 7.5786 | 7.8853 | 8.1649 | 1.5881 |

Both histories send $8x_5=11.0133$ for tick 6. Their decisions at 5 affect the motion **after** that observation. Award one point for the integral, one for interval 4, one for the two branches and one for the outgoing proposal. Accept rounding from the worksheet.

**6 · Two points.** After 100 ms of zero request, the slow response has halved twice to 2.5 mN m. An ideal drive delivers zero throughout the pause. Its angle after sixteen unassisted intervals is $1.25+16(0.1)(10)=17.25$ mrad. The slow response keeps helping as it decays and finishes at 13.6860. One point for effort, one for the motion and its cause.

## Page 3 · Memory and service · 8 points

**7 · Two points.** Run *nominal* and *hold*. Only the latter sees a pause at 4. At 5 there is no new local input in either run, and both replies from sample 4 carry 10. The operator expects different decisions. A function of the current buttons and that reply must give the same answer twice. It needs at least one bit of history to distinguish the modes. This argument makes no claim about the memory needed for an arbitrary network.

Set load and bias to zero. Tap writes zero on ticks 5–19 of *hold*. Fresh refuses. Every angle and torque is zero in both runs. A missing decision record cannot be reconstructed from those curves. One point for each construction.

**8 · Three points.** On *return* the reply at 10 is absent. Lock is already closed, so it records H. The other gates are open and record M. The old reply never reaches any gate.

| Gate | 4 | 5 | 9 | 10 | 11 | 12 | Blocked / old / lost |
|---|---|---|---|---|---|---|---|
| Tap | H | W | W | M | W | W | 5 / 0 / 0 |
| Lock | H | H | H | H | H | H | 0 / 0 / 9 |
| Latch | H | H | H | M | W | W | 0 / 0 / 0 |
| Fresh | H | H | H | M | W | W | 0 / 0 / 0 |

One point for the actions, one for the counts. For the third, PR at 4 leaves permission withdrawn at 5. A repeat at 7 leaves the check at 9, or 180 ms. Moving it to 12 would let repeated requests postpone the check indefinitely.

**9 · Three points.** Start with Fresh and the reviewer allowed, both with grant −1. If they agree before an event, P or PR closes both, R alone while paused opens both with the same new grant, and every other input leaves both unchanged. Neither a reply nor a timeout grants permission. The write test then accepts exactly the eligible replies. The induction assumes reliable local inputs, preserved state, trustworthy sample indices and one final writer.

After a new grant at g the first eligible reply can arrive at g + 1. With at most two consecutive losses it arrives by g + 3, within 60 ms. This assumes continued sampling, no intervening pause and enough run time. Drop the three arrivals at 11, 12 and 13 after a grant at 10 to disprove the bound without the delivery assumption. A final grant at 19 also lies outside the observation window for a new write.

For a sustained zero request, $40\,2^{-100/H}\le5$ requires three halvings, so $H\le100/3$ ms. One point for each paragraph.

## Page 4 · The public decision · 8 points

**10 · Five points.** Award one point for the totals, one for tracing a row, one for evaluating the motion, and two for a discriminating edit and its predicted record.

| Gate | Blocked | Old | Lost | Clean runs out of six |
|---|---:|---:|---:|---:|
| Tap | 57 | 0 | 0 | 1 |
| Lock | 0 | 0 | 17 | 4 |
| Latch | 0 | 0 | 0 | 6 |
| Fresh | 0 | 0 | 0 | 6 |

In *twice*, Tap blocks ticks 2 and 6 but writes at 3–5 and 7–10. Lock refuses the eight eligible arrivals at 12–19. The repeat at 6 does not change the check at 7. Tap gains 4.4760 mrad of mean absolute error on *hold* relative to Fresh, at the price of fifteen unauthorized decisions. Compare tracking only among designs meeting the agreed permission and physical constraints, and only where maintaining the mark is still a goal.

The only effective public grants are at 10 in *return* and 11 in *twice*. Both arrivals are missing. Clear the drop at 10 in *return*. Latch will write sample 9 while Fresh will wait. Require source tick, grant tick and acceptance in the log. Recording request magnitude alone loses the zero-write case.

**11 · Three points.** My signed choice would be Fresh. Only an explicit R without P while paused can reopen service. It can first use the reading made at the grant. I would withdraw the recommendation if the drive accepted an earlier sample, even once. To Mara I would say “The support will stop making corrections and the arm can move down while you wait. We have yet to establish who can take its weight.” One point each for the contract, a falsifier and a candid account of cost. Lock might suit a session that must end at the first pause. It fails the promised return here.

## Page 5 · The independent trial · 8 points

**12 · Three points.** With no loss at tick 10, $q_9=28.3596$ and $q_{10}=34.6129$ mN m. The new grant is 10. Compare the two responses using the same starting torque of 1.89465.

| Gate | Decision at 10 | Request | Interval mean | Torque at 11 | Angle at 11 | Run mean |
|---|---|---:|---:|---:|---:|---:|
| Latch | Write sample 9 | 28.3596 | 5.2467 | 8.3029 | 4.8020 | 2.4338 |
| Fresh | Wait | 0 | 1.6547 | 1.4359 | 5.1611 | 2.7473 |

Both send the same proposal at 10 because both start at the same angle. Sample 11 is the first to reflect different motions and arrives at 12. Latch improves the mean by about 0.314 mrad but violates the agreement once. I retain Fresh for permission. One point for packet timing, one for the two motions and one for the verdict.

**13 · Three points.** One point for timing and censored observations, one for the high reading and bound, one for the two-episode case.

| Case | Due tick | Fresh observation and consequence |
|---|---:|---|
| clear | 9 | 2.5000, ok. Grant at 10. |
| short | 9 | Short. A grant at 7 ended the pause after 60 ms. |
| edge | 9 | Read 2.5000 first, then grant. Sample 8 is too early. Arrival 10 is missing. Write at 11. |
| slow | 9 | 10.0000, high. Starting from 20 takes two halvings to reach 5, requiring H at most 50 ms. |
| late | 22 | Open. Recording stopped at 20. Another 40 ms is needed. |
| echo | 8, 17 | 1.6487 and 4.2801, both ok. The second episode begins with 17.12055 still acting. |

In *echo* the grant at 8 follows the check. The next reply is missing. Sample 9 gets through at 10. PR at 12 begins a second pause. Only the R at 18 grants service again. At 19 sample 18 gets through. The bias changes effort and motion, while permission follows the buttons.

**14 · Two points.** Fresh meets the decision rule on all six trials. Of seven pause episodes, four meet the effort limit, one exceeds it and two have no qualifying reading. No trial establishes that a support will carry the remaining load. Credit one point for separating these judgments.

For the last point, turn one open claim into a test. My amendment would read “Report the independent torque observation, its age and any missing observation beside the gate acknowledgment.” Suppress the observation after an acknowledged pause. A display that still claims release defeats the amendment. Mara must still decide how withdrawal should work while the mug is suspended.

Take the original choice, the counterexample and the display wording to the [Studio IV review](Project.md).

[Chapter guide](README.md) · [Course map](../README.md)
