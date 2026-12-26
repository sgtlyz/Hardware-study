# 18 · Worked review

Keep your signed page 4 beside the trial sheet. Each page is worth eight points. A well-supported refusal can earn the same credit as a proposal. The optional CAD check and the integral on slide 25 carry no additional points.

## Page 1 · Who supplies the effort?

**1 · The fixture · 3 points.** One for directions, one for the balance and one for what the angle record leaves open.

Take upward rotation as positive. Draw the drive in that direction, the opposing load in the other direction and a signed reaction from the fixture. With inertia and drag neglected, $\tau+\tau_f-D=0$. Measure $\tau_f$ alongside angle. If the drive supplies nothing, the fixture supplies $D$ and the path still looks perfect. With an uncertain load we would need its own measurement too. In a moving physical assembly, accelerating the arm and overcoming friction could also contribute to fixture effort.

**2 · The disconnected rehearsal · 3 points.** Give one point each for speed, work by half and total with units.

The angular speed is $(5\pi/180)/0.05=1.74533$ rad/s. Four steps give $\pi/9$ radians in each half. Fixture torque is +28 then +36 mN m. Its two contributions are $28\pi/9=9.77384$ mJ and $36\pi/9=12.56637$ mJ, for **22.34021 mJ**. An angle in degrees would overstate the work by $180/\pi$.

**3 · Authority · 2 points.** One for distinguishing command and output, one for naming the load path.

At 200 ms the local gate can require every subsequent request to be zero. A log of gate writes can establish what it requested. A force or torque measurement downstream would establish how much assistance remains. In this model the fixture continues to enforce the path. On a wearable system, claiming the same outcome would require an identified support and evidence of the actual load transfer.

## Page 2 · Two reductions

**4 · Current and voltage · 3 points.** One point for the equations and one per row.

At an ideal reduction $G$, motor speed is $G\omega$ and joint torque in mN m is $10Gi$. Thus $i_r=r/(10G)$ and $i_V=(1.6-0.010G\omega)/4$. Take the least of the request, 0.20 A and nonnegative voltage headroom. The following values apply during the moving portion of *full*.

| Drive | Back emf (V) | Requested (A) | Voltage ceiling (A) | Accepted (A) | Delivered (mN m) |
|---|---:|---:|---:|---:|---:|
| M20 | 0.34907 | 0.26000 | 0.31273 | 0.20000 | 40 |
| M40 | 0.69813 | 0.13000 | 0.22547 | 0.13000 | 52 |

The current limit binds on M20. On M40 the request itself sets the current. The motion ends at 200 ms but the drive must continue supporting the load.

**5 · Torque–speed envelope · 2 points.** One for both curves, one for the corner and crossing.

On the plotted interval $0\le\omega\le4$, M20 supplies at most 40. M40 supplies at most $\min(80,160-40\omega)$, in mN m. Draw M40 flat to 2 rad/s and then down to zero at 4 rad/s. The curves cross at 3 rad/s. The break in slope occurs where the current limit and the voltage ceiling are equal.

**6 · Holding · 3 points.** One each for work, winding heat and the consequence of inertia.

The angle does not change, so joint work is zero. M20 needs 0.20 A, M40 needs 0.10 A. Over 0.2 s the losses $Ri^2t$ are 32 mJ and 8 mJ. The apparent rotor inertia is $G^2J_m$ because the rotor stores $\tfrac12J_m(G\omega)^2$. It is four times as large for M40. Heating is only one cost. Moving the disabled drive through a reversal may take more effort. This comparison does not predict temperature or total supply energy.

## Page 3 · Leverage and pressure

**7 · The moment arm · 3 points.** One for the derivation, one for the slope and one for the force and ceilings.

A vertical force acts at horizontal distance $20\cos\theta$ mm from the hinge. Equivalently $F\,dy=\tau\,d\theta$, so $\tau=F\,dy/d\theta$ with $\theta$ in radians. The centered slope is $(10.3008-9.6962)/(2\pi/180)=17.3205$ mm, consistent with $20\cos30^\circ$. Using degrees in the denominator gives the wrong units for a moment arm.

At the gauge ceiling $F=160(20)/1000=3.2$ N. The two torque ceilings are 64 and 32 mN m. With a pressurized return chamber subtract its gauge pressure times its effective area, allowing for rod area. The sign of the force depends on which side pushes in the direction of positive travel.

**8 · The fifth interval · 3 points.** One for the target, one for the endpoint state and one for the counterexample.

$$
p_c=\frac{36}{0.4\cos20^\circ}=95.776,\quad
p_1=\frac{71.538+95.776}{2}=83.657\ \mathrm{kPa}.
$$

The torque starts at 26.890 and ends at 30.328 mN m. The fixture supplies +5.672 at the endpoint, inside the limit. Immediately after the load step it supplied +9.110. The endpoint test can miss a discrepancy lasting part of a step. If continuous assistance matters, add that requirement before the next trial.

**9 · No visible motion · 2 points.** One for the sequence and one for the inference.

The initial pressure is 100 kPa and the new target is zero. Air torque at 200, 250, 300 and 350 ms is 40, 20, 10 and 5 mN m. It first reaches 5 after 150 ms. At the required 100 ms it is still twice the allowance. The fixture replaces the disappearing torque at a fixed angle. Every entry in the joint work column is zero.

## Page 4 · A decision on the public data

**10 · Inspect the report · 4 points.** One for counts, one for the split in *reach*, one for fixture work and one for relating it to pause.

| Plan | Passed | First failure |
|---|---:|---|
| Disconnected | 0/6 | *shelf*, no assistance |
| M20 | 5/6 | *full*, current ceiling |
| M40 | 6/6 | None on this set |
| Air | 2/6 | *shelf*, pressure lag |

At the end of the last moving interval in *reach*, the air torque is $0.4(141.8935)\cos60^\circ=28.3787$ mN m. At fixed pose a long wait could raise it to 32. Of the 9.6213 shortfall, 3.6213 comes from the remaining pressure gap and 6 from the settled ceiling. A long wait cannot recover the missing leverage.

In *handoff* the total remains 22.3402 mJ. The fixture contributes about 12.566 mJ with M40 and 9.682 mJ with air. Minimizing fixture work alone would favor air out of these two. Yet its residual is 6.195 mN m, above the limit of 5. Continuing to push after an interruption reduced the fixture's work.

**11 · A claim worth keeping on file · 4 points.** One for a choice with scope, one for a cost, one for the load recipient and one for an alternative and falsifier.

> I would carry M40 into another simulation at speeds up to 1.74533 rad/s on the six recorded cases. I accept increased reflected inertia for this test. An independently imposed faster motion or measured torque persisting after interruption could change my choice. The fixture still carries the remaining load. For a single stationary pose I would test a passive prop and check how it clears the next movement.

A refusal is defensible if the intended task requires a continuous torque limit or an identified way to support the load after pause. State which new evidence would allow a decision.

## Page 5 · The second appointment

**12 · Speed reverses the ranking · 3 points.** One for the fast motor result, one for the comparison and one for the feasible gear range with justification.

At 3.49066 rad/s, M40 has 1.39626 V of back emf. The remaining 0.20374 V supports 0.050934 A and 20.3737 mN m. The gap from 48 is 27.6263. M20 can still deliver 40, leaving a gap of 8. Air starts with 120 kPa and reaches 45.453 at the second endpoint. Only air passes *dash*. On *rush*, reducing demand to 36 lets M20 pass. M40 is still voltage-limited.

For any allowed motor ratio the fast ceiling is the lesser of $2G$ and

$$
\tau_V=4G-0.025\omega G^2=4G-0.08726646G^2.
$$

The maximum of the quadratic is 45.8366. No ratio gives the exact 48 at this speed. To fit the 6 mN m tolerance require $\tau_V\ge42$. Solving gives approximately $16.288\le G\le29.549$. Current capacity on *full* also demands $2G\ge46$, or $G\ge23$. In that intersection the slower motion still permits the full current. The integer candidates are **23 through 29**. At 24, the slow ceiling is 48 and the fast ceiling is 45.7345. This covers *full* with error 4 and *dash* with error 2.2655. Check the remaining cases too.

| Drive | dash | rush | high | unload | early | quiet | Passed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Disconnected | 48 | 36 | 48 | 48 | 0 | 0 | 2/6 |
| M20 | 8 | 0 | 8 | 8 | 0 | 0 | 3/6 |
| M40 | 27.626 | 15.626 | 0 | 0 | 0 | 0 | 4/6 |
| Air | 2.547 | 5.794 | 16 | 16.016 | 9.848 | 0 | 3/6 |
| M24, revised | 2.265 | 0 | 0 | 0 | 0 | 0 | 6/6 |

All entries are endpoint errors except *early*, which lists residual torque. These cases informed the revision, so the last row is a replay on known data.

**13 · Leverage and stored pressure · 3 points.** One each for *high*, the force reversal and the signed work.

At $60^\circ$ the moment arm is 10 mm. A 48 mN m load requires 4.8 N or 240 kPa, beyond the model's ceiling. More settling time cannot help. A larger radius trades the additional leverage against stroke and speed.

In *unload*, chamber pressure falls to $(122.637+31.925)/2=77.281$ kPa at $25^\circ$. The torque is 28.016 mN m. Fixture torque is $12-28.016=-16.016$ mN m. Net fixture work is $20.944-24.303=-3.359$ mJ. The fixture absorbs that amount. Record signed fixture torque and angle on the same clock, then integrate over angle. The sign tells us about the transfer at the joint. It does not tell us whether any electrical energy was recovered.

**14 · An interruption at the first instant · 2 points.** One for the two limiting cases, one for a handoff with a new test.

At 100 ms the initial 100 kPa has fallen to 25. Air still supplies $0.4(25)\cos10^\circ=9.848$ mN m. The stored pressure predates the request. In *quiet* the disconnected baseline already suffices.

> I withdraw the unrestricted M40 recommendation. M24 is a candidate for a new test in which the arm reverses and the current takes time to decay. Record the command, winding current, output torque, angle and fixture reaction on one clock. Before deciding what counts as a successful pause, Mara needs to specify whether she expects the support to continue bearing the mug.

[Chapter 18](README.md) · [Reading guide](../Readings.md#18--actuation-and-physical-interaction)
