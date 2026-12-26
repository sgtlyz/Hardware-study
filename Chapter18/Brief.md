# Commission 18 · Who supplies the torque?

Mara wants a support that can help lift a load and stop helping on request. Build me an offline comparison of drives. An ideal fixture will maintain the path even if we disconnect the drive. I want to see every contribution the fixture has to make, including any time it has to push back.

Use this brief and [practice.csv](practice.csv) alone. Return reproducible source and a short report. Work with synthetic numbers only. Do not access devices, other course materials or network services. Leave the input unchanged. I will supply a new workload and decide which design to keep.

## Rehearsal format

Read a UTF-8 CSV with this exact header. Accept a path to a different file with the same schema.

~~~text
case,start_deg,step_deg,moves,first_mNm,last_mNm,pause_k
~~~

- Start case names with an ASCII letter. Allow up to 19 more ASCII letters, digits, underscores or hyphens. Require distinct names.
- Numeric entries contain one or two decimal digits. Start angle is 0–80 degrees. Step is 0–10 degrees per moving interval. Moves is 0–8. Reject paths whose final angle exceeds 80 degrees. Each load is 0–80 mN m.
- Pause is a dash for uninterrupted motion or an index from 0 to 6. Reject empty workloads, missing or extra columns and invalid values. Report the offending row.

For intervals k = 0 through 7 of length h = 0.050 s, set the left angle to start + step × min(k, moves) in degrees and use k + 1 for the right angle. Interpolate linearly. Use radians in derivatives and work. The first load applies to intervals 0–3, the last to 4–7. The positive load magnitude D opposes lifting. With inertia and friction neglected, fixture torque equals D minus drive torque. A negative value means the fixture pushes back.

The request r equals D until pause. Starting at the pause index, r stays zero. Pause wins over a simultaneous load change. It has no authority over the fixture or external load. A command change at the right boundary belongs to the next interval.

## Plans

Run the disconnected baseline **none**, geared motor **M20**, geared motor **M40** and **air** on each row. Provide an option to test a single integer ratio G from 10 through 40. Use the same motion and load in every run. The disconnected baseline has zero drive torque.

**Motor.** Use an ideal reduction G, motor constants 0.010 N m/A and 0.010 V s/rad, winding resistance 4 ohms, current limit 0.20 A and voltage ceiling 1.6 V. Ignore inductance, gear losses and rotor inertia. For joint speed ω in rad/s, the accepted current is the least of r/(10G), 0.20 and max(0, (1.6 − 0.010Gω)/4). Torque in mN m is 10G times current throughout the interval. Accumulate copper heat in mJ as 1000 × 4 × current squared × h per interval.

**Air.** A 20 mm arm carries a pin sliding in a horizontal slot. Vertical position is 20 sin θ mm. A 20 mm² piston applies vertical force. The opposite side is at atmosphere. Use gauge pressure p in kPa. Torque in mN m is 0.4 p cos θ. At the left edge accept a target c = min(160, r/(0.4 cos θ)). Keep it until the next boundary.

Before time zero, settle the chamber to the same capped target using the first load at the starting pose, even if pause is at zero. At fraction s of an interval use p(s) = c + (p_start − c) × 2 to the power −s. Carry the actual end pressure into the next interval. Use the instantaneous angle to compute torque.

## Return enough evidence to audit

1. Give the command to reproduce each run. Include interval index, angles, load, gated request, accepted target with units, both chamber pressures for air, torque immediately after the start and just before the end, plus signed drive and fixture work. Trace command and physical output separately.
2. Integrate torque against angle in radians over each interval. Report total drive, signed fixture and opposing-load work in mJ. Check that drive plus fixture equals load work. If integrating numerically, refine until the total changes by less than 0.0001 mJ. Report winding heat for the motors only.
3. On active intervals require the maximum absolute difference between load and **end** torque to be at most 6 mN m. Leave this score blank when no interval was active. On pause runs also require zero requests from pause onward and delivered torque at most 5 mN m exactly 100 ms later. Give both scores and one verdict per run. Use unrounded values with at most 1e-10 tolerance and print at least four decimal places for summary values.
4. Show one hand calculation. Identify an assumption favoring each drive, a condition where the disconnected plan or a passive support would suffice and a measurement that could change your recommendation. Do not infer an energy winner from joint work alone.

Keep the first report intact. Revised criteria, new ratios and altered initial conditions belong in a separate comparison.
