# Chapter 22 · Worked review

Score the work you had when you signed. Keep that page intact. The later task card can change a recommendation without making the first calculation wrong. Award full credit for other defensible task choices if the evidence and the scope of the claim are clear.

## Page 1 · References · 8 points

**1 · Two points.** One possible sequence has the rim still short of the edge, the whole base above the landing area, and the mug moving back toward Mara. A hand and the drive can carry the load on approach. A pad might share the load after contact. Nothing in a picture of the second position tells us which way she plans to move next. Give one point for showing the load path and the tracked point, one for the three intentions and a stated assumption.

**2 · Three points.** Give one point for each observation linked to its own claim. These examples use exact values. With real error bounds a decisive failure needs the whole relevant interval beyond the limit.

| Claim | Possible record | Counterexample |
|---|---|---|
| R1 | Torque reference synchronized to the local pause | 5101 µN·m at 100 ms |
| R2 | Encoder readings at pause and 100 ms | Downward change of 5101 µrad |
| C | Independent timed side view of the same mark, with drop measured from pause | A drop of 901 µm at 82 ms, even if it recovers by 100 ms |

Only C requires coverage of the entire interval. For this exercise the gate's compliance and the uninterrupted pause are given. In a larger review, keep the gate log too.

**3 · Three points.** A plate can retain screws while the handrail still obstructs the approach to the panel. At the shelf, the mark might stay high enough even though the handle collides with the cupboard wall. Another possibility is that Mara has to steady the mug with a hand she intended to use for opening the door. I would point to the second picture and ask, “What are you trying to do with your other hand here?” Award a point for access, one for a neglected part of the mug task and one for a question that lets the person disagree.

## Page 2 · Implementation · 8 points

**4 · Two points.** One point for the independent required column and one for the three variants.

| Torque | Travel | Required | Rounded | Strict | Either |
|---:|---:|---|---|---|---|
| 5000 | 5000 | Pass | Pass | Fail | Pass |
| 5001 | 4400 | Fail | Pass | Fail | Pass |
| 4400 | 5001 | Fail | Pass | Fail | Pass |
| 5050 | 4400 | Fail | Fail | Fail | Pass |
| 4400 | 4400 | Pass | Pass | Pass | Pass |

**5 · Three points.** The display accepts when $\lfloor(z+50)/100\rfloor\le50$, or $z+50<5100$. On integer inputs the hidden failures run from 5001 through 5049. With travel 4400, the cases 5001 and 5050 produce the pairs fail/fail for the correct rule, pass/fail for rounding and pass/pass for either-channel acceptance. Reversing the two channels also tests an implementation that accidentally ignores one input. One point for the range, one for the diagnostic pair and one for the reversal.

**6 · Three points.** At 100 ms after the button only 90 ms of decay have elapsed. The torque is 5.74349 mN·m and travel is 3.85805 mrad. At 110 ms the torque is 5 and travel is 4.58989. Give a point for each calculation. The late reading falls inside both numerical limits, yet it cannot decide the earlier requirement. Mark the log off-time and request a trace tied to the button. Predicting the earlier failure from the model is a separate claim. One point for preserving that distinction.

## Page 3 · Measurement decisions · 8 points

**7 · Three points.** For readings in µrad,

$$
q_{100}-q_0=(\theta_{100}-\theta_0)+(e_{100}-e_0).
$$

A constant offset cancels. Each end can err by 50 in opposite directions. Near therefore gives travel $4649\pm100$ µrad and torque $4861\pm100$ µN·m. A mounting shift of up to 80 adds directly to the worst possible travel error. The enlarged interval is $[4469,4829]$ µrad. Give one point each for cancellation, both original intervals and the changed assumption.

**8 · Three points.** For a reading $z$ the largest compatible value is $z+100$. Acceptance requires $z\le4900$. To prove a violation, even $z-100$ must exceed 5000, so the first failing integer is 5101. At 5100 equality remains possible.

| Run | Effort (µN·m) | Travel (µrad) | R1 and R2 |
|---|---|---|---|
| Near | [4761, 4961] | [4549, 4749] | Pass |
| Edge | [4850, 5050] | [4800, 5000] | Open |
| Clock | [4900, 5100] | [4490, 4690] | Off-time, both at 110 ms |
| Opposed | [5100, 5300] | [4280, 4480] | Fail |

On Edge, 4870 and 5030 are each within 80 of the indicated 4950. Only the first torque meets R1. Travel meets R2 even at its largest possible value. One point for thresholds, one for the table and one for the two possible physical outcomes.

**9 · Two points.** A reference reading of 4950 with error at most 30 yields [4920, 4980]. Intersecting it with Edge's interval gives the same smaller interval. Both requirements pass. A reading of 5110 gives [5080, 5140], disjoint from [4850, 5050]. Check synchronization, calibration and run identity. Averaging the readings would hide the contradiction. If they came from different events the torques could genuinely differ. Give one point for each branch including the common-event assumption.

## Page 4 · Geometry and motion · 8 points

**10 · Three points.** With $D$ in mrad and length in mm, the vertical drop is $L\sin(D/1000)$. The values are about 0.8368 and 0.9762 mm. At a radius of 210 mm the 0.90 mm limit permits at most 4.28573 mrad on this small-angle branch. At load 20 the effort condition requires a half-time of at most 50 ms. Even at 50 ms the motion reaches 4.58989 mrad. Smaller half-times increase travel. Hence every constant half-time in this immediate exponential model fails at least one condition.

One possible change is a shorter reach. It could make the back of the shelf inaccessible. Another is a separate passive rest, which changes the torque balance and might obstruct a retreat. Give one point for the two drops, one for the impossibility argument and one for a proposed change with a consequence.

**11 · Three points.** Let $s$ be time since the first frame of a gap of length $T$. Moving from $y_0$ to a peak and back to $y_1$ uses distance $(U-y_0)+(U-y_1)$. At most $vT$ is available. When $|y_1-y_0|\le vT$, the resulting bound

$$
U=\frac{y_0+y_1+vT}{2}
$$

is attained by moving downward at speed $v$ for $(U-y_0)/v$ and then upward at the same speed. For $v=0$ the compatible path is constant. A straight segment also fits and needs no reversal.

- In the last sparse gap, $U=(255+837+1000)/2=1046$ µm. The peak is at $50+(1046-255)/20=89.55$ ms. Draw segments through (50,255), (89.55,1046) and (100,837). Draw a straight line between the first and last points as well. Both drawings use the same earlier segment from (0,0) to (50,255). The first crosses 900. The second stays clear.
- With (90,704) restored, the three bounds are 627.5, 879.5 and 870.5 µm. Every compatible path now stays within 900. The original sparse record was open. The restored frame supplies information about the same motion.

One point for two possible paths, one for a correct bound and peak time and one for the revised bounds and verdict.

**12 · Two points.** A possible note reads, “I accept Near for the two recorded limits and the proposed alignment check, conditional on the speed bound. I accept the same two shop readings for Far and reject its alignment result because 976 exceeds 900. If Mara has actually requested descent, I will review a different criterion. Only her explicit grant may start that action.” One point for the paired decision and one for the condition that reopens it and the owner of that choice.

## Page 5 · The second shop · 8 points

**13 · Four points.** Give one point for the instrument conclusions, one for the camera conclusions, one for diagnosing Oak and one for the two independent requests on Ash.

| Run | Effort and travel intervals in micro-units | R1 and R2 | Camera | Peak bound (µm) |
|---|---|---|---|---:|
| Elm | [4800, 5000] and [4800, 5000] | Pass | Crossed at 948 | 974 |
| Ash | [4950, 5150] and [4690, 4890] | Open | Open | 1050 |
| Pine | [5030, 5230] and [4270, 4470] | Fail | Clear | 830 |
| Oak | [4570, 4770] and [4620, 4820] at 110 ms | Off-time | Conflict | Undefined |

Oak moved 240 µm in the last 10 ms. At most 200 were permitted by the speed claim. There is no path satisfying the entire record and that bound. Inspect timestamps, scale, point identity and the evidence for the speed limit. Recover the instrument sample at 100 ms independently.

For Ash the last gap permits a peak at 89.5 ms. Ask for the frame at 90. A reading of 700 gives new bounds 880 and 870 in the split gap. The earlier gap has bound 630. This resolves clearance. A reading of 920 would show a crossing directly. Both suggestions fit the original endpoints and speed assumption. The torque still needs a better reference on that same event.

**14 · Four points.** Award one point for each of these elements.

1. **Reinterpret the path.** Elm ends at 948 and meets the proposed descent target. Pine ends at 780 and misses it. All old angle and torque records and their pause verdicts remain in the log. A hypothetical replay cannot show how a newly commanded drive would actually respond.
2. **Identify a missing observation.** Crossing a virtual line cannot show that the pad carried the weight or that a real landing was gentle. The camera also cannot tell us whether Mara wanted to release the load.
3. **Revise the brief.** Preserve the original pause interlock. Require a deliberate new grant before Lower starts and give that action its own timing and acceptance tests. Present two identical sketches over the pad, one followed by descent and one by retreat. Ask the reviewer to supply the next action. If the same observed pose admits both choices, position alone cannot authorize descent.
4. **Name the disputed decision.** One defensible proposal lets the operator or any observer halt a trial. The builder supplies corrected time records, an independent reviewer checks the affected configuration, and the operator can still decline a new run. Clarify who has final authority and how disagreement is recorded. A software fix alone cannot supply the operator's consent.

**Total · 40 points.** Keep the strongest statement you can still defend for Elm. Next to it write one sentence that the camera could never establish. Bring that pair and the restart disagreement into Chapter 23.

[Lab](Lab.pdf) · [Chapter 22](README.md) · [Course map](../README.md)
