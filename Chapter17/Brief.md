# Commission 17 · A mark on a virtual hinge

Mara wants a mark to stay within a narrow band for 400 ms while a residual load pulls on a hinge. At any instant she can ask the mechanism to stop pushing. The load will still be there. Build a replay I can inspect to decide whether to use feedback for this task.

Use only this brief and [practice.csv](practice.csv). Keep everything offline. Return source and a short report. Do not connect to hardware, use a network service, change the input file or read other course materials. The reviewer sets the limits and decides whether to proceed.

## Separate the three jobs

1. **Plant and observer.** Start each run at zero position with zero applied command. Positive displacement is downward. The nominal weight is already balanced. Viscous drag is 0.20 N m s/rad. Ignore inertia and springs. Over an interval of length Δt ms with applied torque u and constant disturbance d in mN m, increment true angle x in mrad by Δt × (u + d) / 200. Preserve all changes in slope. The observer can see x for scoring.
2. **Controller.** Sample at 0, 20, …, 380 ms. It receives only the reading y = x + β and the fixed gain K. Request −K y, clipped to [−40, 40] mN m. K is in mN m per mrad. No access to true position, bias, load, case name or future arrivals. Compare K = 0, 4, 8 and 14 on every row. Provide an option for one integer gain from 0 through 20.
3. **Local gate.** Hold the previous command until a valid reply replaces it. Match every reply to its own sampling instant. Pause is local, immediate and permanent for that run. At a tie it wins over every arrival and clears every hold, including at 0 or 400 ms. Log any subsequent requests as hypothetical. The plant continues under the load.

| Symbol | Reply age | Gate action in that sample's 20 ms interval |
|---|---|---|
| A | 12 ms | Replace the old command after 12 ms. The new one acts for 8 ms and carries into the next interval. |
| B | 20 ms | Accept at the right boundary. The new command first acts in the next interval. |
| L | 24 ms | Use the old hold throughout the interval. Clear it at 20 ms. Discard the late reply. |
| X | Absent | Use the old hold throughout the interval. Clear it at 20 ms. |

The angle is continuous. Use the command newly in force on the right side of an event. Recompute the whole trajectory for each plan. Reusing sensor input from a different gain would remove the feedback we want to study.

## Inputs

Read a UTF-8 CSV with the exact header below. Accept a file path so the reviewer can supply new cases. Reject an empty workload, bad fields, duplicate names and extra columns. Explain the first error.

~~~text
case,load_mNm,bias_mrad,delays,pause_ms
~~~

- A case name starts with an ASCII letter followed by up to 19 ASCII letters, digits, underscores or hyphens.
- Load is an integer from −60 to 60. Bias is an integer from −5 to 5. Each stays fixed for the whole run.
- The delay string contains 1 to 20 uppercase letters from A, B, L and X. Repeat left to right, truncating to twenty intervals.
- A dash means no pause. Otherwise supply a single integer from 0 to 400 ms. Use decimal digits, at most three, with a leading minus sign only for negative values.

## Records to return

Give a command to reproduce the report. Use full precision internally. Report at least four decimal places for angles. Compare against the thresholds before rounding, allowing at most 0.0000000001 mrad for arithmetic noise.

- For each case and gain, return the maximum absolute true angle over the full trajectory, the earliest time of that peak, the maximum absolute angle on the 20 ms grid, the mean absolute angle over the twenty endpoints at 20 through 400 ms, the signed final angle and the verdict. Record time zero for an identically zero path.
- For uninterrupted runs require a full peak at most 3.00 mrad **and** mean at most 1.60 mrad. Count a run once. For an interrupted run verify only that the command is zero at and after pause. Report its tracking values separately.
- On request, include a row for each sample with its time or index, symbol, true angle, reading, limited request, previous hold, scheduled switch or deadline, angle there, next angle, next hold and decision. List every constant-torque segment with both times, applied command and endpoint angles. Make pauses inside an interval visible.
- Show a hand calculation for one boundary arrival. Find one example where a summary of the link hides something about motion. State when a fixed balance would be preferable and what knowledge it would need. Explain any stability claim separately from the finite scores.

I will check a fresh workload and decide which claims to keep. Leave the first results intact if you propose a revision.
