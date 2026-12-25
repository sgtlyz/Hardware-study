# Worked review · The pin we almost replaced

Open this after you have recorded the six predictions on [the trial sheet](Trial.pdf). Every reference value below belongs to the synthetic study.

## Page 1 · Keeping the reversal in the right experiment

**1.** Take clockwise motion as positive. The speed changes sign, so the change in angular velocity is −30°/s = −π/6 rad/s. Over 0.002 s the mean angular acceleration is −261.799 rad/s². Multiplying by each fixed inertia gives −13.303 mN m at B30 and −28.520 mN m at H55. Angular impulse equals the change in $I\omega$. Kinetic energy depends on $\omega^2$. Equal endpoint energies allow the system to slow down and speed up again in the opposite direction.

**2.** Even granting the pin its maximum magnitude throughout the reversal,

$$
|\bar\tau| \leq 0.0025(9.81)(0.015+0.003)
=0.00044145\ \mathrm{N\,m}.
$$

The B30 requirement is about 30 times that bound. Near level even the sign is wrong for the proposed passive explanation. The file is a useful way of making the preview software miss a turn. I would withdraw the inference that a freely moving arm with this inertia and pin could produce the prescribed turn. A hand guiding a pencil or an impact introduces an external impulse. Nothing here establishes how a person draws.

**3.** The 15 mm gravity arm exceeds the assumed 3 mm breakaway limit. After motion begins use 2 mm of sliding resistance. At level the net moment divided by inertia gives angular acceleration $9810(d-2)/J$ in rad/s². From rest, multiply by $0.080^2/2$ for the angle, then by 100 mm for the small-angle drop.

| Layout | d (mm) | J (mm²) | P (mm) | Inspect |
|---|---:|---:|---:|---|
| B30 | 15 | 20325 | 2.007852 | Yes |
| H55 | 15 | 43575 | 0.936537 | No |

Multiplying J by $0.0025\times10^{-6}$ converts it to the inertia in kg m² for this mass assumption. Forward Euler advances position using the old speeds $0, a h, \ldots,(N-1)a h$. Their sum times $h$ gives $a h^2N(N-1)/2$, a fraction $1-1/N$ of the analytical result. For B30 we need $N \ge P/(P-1.90)$, so **19 steps** suffice. The values at 18 and 19 are about 1.8963 and 1.9022 mm. This tests one numerical decision on a known equation. It leaves the resistance law open.

## Page 2 · What four releases teach

**4.** In the requested order the residuals **target minus P** are −0.0635, −0.1645, −0.2724 and −0.3290 mm. The model consistently travels too far. Extra joint resistance and an early camera frame could both produce that pattern. A systematic radius error is another candidate.

**5.** Minimize the sum of squared vertical errors. Setting the derivative with respect to the intercept to zero makes the residuals sum to zero. Hence $a=\bar y-b\bar d$, so the fitted line contains the mean point. Substitute it before differentiating with respect to the slope.

$$
b=\frac{\sum_i(d_i-\bar d)(y_i-\bar y)}{\sum_i(d_i-\bar d)^2}
=\frac{18.751275}{132.75}=0.1412525424.
$$

The means are 14.25 mm and 1.695225 mm. The intercept is −0.317623729 mm and the slope is dimensionless. The intercept extrapolates beyond the moving branch. I would give it no interpretation as a pin parameter.

**6.** For G the derivative is $-2\sum P_i(y_i-\gamma P_i)$. The positive second derivative $2\sum P_i^2$ makes the stationary point a minimum. Using unrounded P gives

$$
\gamma=\frac{\sum P_i y_i}{\sum P_i^2}
=\frac{15.88187594}{17.83320346}=0.8905789682.
$$

The squared length units cancel. Another useful reading of this formula is a weighted average of the individual ratios $y_i/P_i$, with weights proportional to $P_i^2$. The large drops have more influence.

**7.** L gives 1.80116 mm twice. G gives 1.78815 mm at B30 and 0.83406 mm at H55. All four calls are below the line. For a predictor receiving station coordinate x as well, add $0.01(x-75)$ mm with x entered numerically in mm. Every B prediction stays fixed and every H prediction moves up by 0.75 mm. Even perfect B data would leave that term undetermined. A measurement at H with the same d as one B case would test this extension.

## Page 3 · The decision on the original mounting

**8.** Switch signs here. Error now means prediction minus target. The three selection radii are 32, 30 and 28.5 mm.

| Predictor | RMSE (mm) | Largest absolute error (mm) | Wrong flags |
|---|---:|---:|---:|
| P | 0.22393 | 0.30045 | 1 |
| L | 0.00700 | 0.01096 | 0 |
| G | 0.00218 | 0.00306 | 0 |

For example, P predicts 2.00785 mm at B30 against 1.7902 mm. It would send the builder to inspect a setting below the line. G has the smallest RMSE. The three selection errors of G are about −0.00306, −0.00205 and +0.00081 mm.

**9.** Under P the height change scales with time squared. At 76 ms the prediction is $2.007852(76/80)^2=1.81209$ mm, down by 0.19577 mm. At the original 80 ms with r = 30.5 mm, d becomes 13.5 mm and J becomes 20415.75 mm². The prediction is 1.76828 mm, down by 0.23957 mm. Each change alone reverses the flag. Independently check release timing and actual centres before treating the missing travel as friction.

**10.** Compare A/B30 with A/H55 to change layout alone. Compare A/B30 with R/B30 to change mounting alone. The A/H rows probe a new layout on a familiar installation. Including those rows in the final score would answer a different question from performance after reassembly.

**11.** My signed choice is $G=0.8905789682P$ in mm. The predictions from item 7 stand. For all six R cases I require peak absolute error ≤ 0.25 mm and zero disagreements at the inclusive 1.90 mm line. A single missed inspection is sufficient to withdraw the recommendation.

## Page 4 · Open the reserved rows

**12.** Here is the report I would send to the builder. Keep the signed version attached.

| R case | Target (mm) | G (mm) | Error (mm) | Flag result |
|---|---:|---:|---:|---|
| B32 | 1.0495 | 0.94554 | −0.10396 | Correct |
| B30 | 1.9842 | 1.78815 | −0.19605 | Missed inspection |
| B28.5 | 2.7055 | 2.43871 | −0.26679 | Correct |
| H57 | 0.4939 | 0.44229 | −0.05161 | Correct |
| H55 | 0.9314 | 0.83406 | −0.09734 | Correct |
| H53.5 | 1.2679 | 1.13550 | −0.13240 | Correct |

| Model | A/H RMSE (mm) | R RMSE (mm) | R peak (mm) | R wrong flags |
|---|---:|---:|---:|---:|
| P | 0.05090 | 0.01766 | 0.03285 | 0 |
| L | 0.92767 | 0.63889 | 1.16890 | 2 |
| G | 0.05385 | 0.15816 | 0.26679 | 1 |

**G fails the transfer test.** B30 lies inside the distance tolerance but misses the inspection. B28.5 gets the flag right while exceeding the tolerance. L misses B30 and raises a false flag at H53.5. P happens to meet both requirements. Choosing P after seeing R would spend the evidence needed for its independent test. I would enter P into another comparison.

**13.** On A, B30 drops 1.7902 mm and H55 drops 0.8870 mm. Any single answer z for d = 15 must cover a gap of 0.9032 mm with two errors. By the triangle inequality the larger absolute error must reach at least 0.4516 mm. The midpoint 1.3386 mm attains that bound. A model using only d cannot meet the 0.25 mm requirement on this pair. It can still get both flags right.

**14.** At B30 the change is 1.9842 − 1.7902 = 0.1940 mm. At H55 it is 0.9314 − 0.8870 = 0.0444 mm. The difference of changes is 0.1496 mm. A common additive offset alone would cancel. A change in time origin could still matter more to the faster drop. So could a change in speed-dependent resistance. On a physical rig we would also need uncertainty estimates and repeats.

**15.** We can now inspect the [reference generator](explain.py). We chose a viscous coefficient per coin mass of 90000 mm²/s on A and 9000 mm²/s on R. All targets start at rest and level. Classical fourth-order Runge–Kutta integrates

$$
J\ddot s=9810(d\cos s-2)-\beta\dot s,\qquad y=100\sin s(0.080).
$$

There are 256 equal steps and no added noise. The stored targets are rounded to four decimal places. At B30 without viscous drag this gives 2.007686 mm. Including A's drag gives 1.790235 mm. The dry small-angle shortcut accounts for about 0.00017 mm, far less than the 0.21745 mm due to changing the drag.

To see why one gain worked so well at first, replace the cosine by 1 and set $\lambda=\beta/J$ and $a_0=9810(d-2)/J$. Integrate $\dot v+\lambda v=a_0$ from rest, then integrate $v=a_0(1-e^{-\lambda t})/\lambda$ to obtain the angle. Divide by the dry angle $a_0T^2/2$.

$$
\phi(z)=2\frac{z-1+e^{-z}}{z^2},\qquad z=\beta T/J,\qquad\phi(0)=1.
$$

| Mount | B30 z | B30 factor | H55 z | H55 factor |
|---|---:|---:|---:|---:|
| A | 0.3542 | 0.8917 | 0.1652 | 0.9471 |
| R | 0.0354 | 0.9883 | 0.0165 | 0.9945 |

The fitted 0.8906 was close to the B30 factor on A. The H layout gives the same pin less time relative to the time scale $J/\beta$. Changing the mounting changes that time scale again. We know the cause here because we set the coefficient in the generator. The six residuals alone do not identify it.

## Page 5 · What I would actually send

**16.** Set frame zero to time zero. Release lies in [100, 110] ms and the target in [180, 190] ms. For monotone descent the conservative drop range is [1.72 − 0.06, 2.04 + 0.06] = **[1.66, 2.10] mm**. Both flags remain possible. Even the nearest endpoint is 0.36 mm from 1.30 mm, so the video rules out that prediction at the stated tolerance.

**17.** At zero drag the predicted 2.008 mm warrants inspection. At 120000 mm²/s the predicted 1.726 mm is below the line. Uniform sampling would describe the simulator's chosen distribution. Recovering a frequency for the builder's next installation would require evidence about how those installations vary and whether the simulated mechanisms cover them.

**18.** I would keep the straightedge for the outside edges while we test a new mounting. The guide is awkward for the latch. If repositioning the guide repeatedly lifts the page or interrupts the drawing, and a supported alternative clears the page through the same change of direction, I would reconsider. I have no evidence that 1.90 mm matches Mara's tolerance.

| Field | Example from an old study | Incoming replacement pin |
|---|---|---|
| Setup and model | A, B, x = 75 mm, r = 30 mm, G revision 1 | S, B, same nominal dimensions, changed washer |
| Start and horizon | Level and still at release, t = 0, target +80 ms | Start unconfirmed |
| Evidence | Synthetic interpolation on A/B, d = 6–21 mm, transfer failed on R | No release record for S |
| Drop and flag | 1.78815 mm down, below 1.90 mm in this study | Both unavailable |
| Receiver action | Show for comparison on A only | Invalidate the old result and request inspection |

A new brief could ask for a calibration release at B on the next mount, with a measured centre and a visible timing marker. Freeze the estimation rule before that release. Test at other B and H settings without updating it. Compare against dry P using the same information, disclose the extra calibration cost and retain an untouched installation for the final check. A simpler alternative is to restrict G to the original mounting and decline every new one.

## Marking guide · 40 points

| Lab page | Eight points on each page |
|---|---|
| 1 | Torque and impulse 3, passive bound and scope 2, geometry and Euler decision 3 |
| 2 | Residual pattern 1, line derivation 2, gain derivation 2, indistinguishable fits and a test 3 |
| 3 | Selection and flag 2, independent timing and placement checks 2, controls 2, signed rule 2 |
| 4 | Peak, flags and comparison 3, minimax argument 2, difference of changes 1, drag factors 2 |
| 5 | Time and displacement bounds 3, sensitivity and probability 2, usable handoff and alternative 3 |

Allow differences in the last digits from the printed tables. For a replay after seeing the answer, record that fact and design a fresh test. The [studio review](Project.md) has its own 20-point rubric.
