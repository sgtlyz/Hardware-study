# 17 · Worked review

Open this after recording the trial. Keep the initial decision beside the revised one. Give credit for a defensible refusal or a narrower claim when the evidence warrants it. Score each page out of eight. The matrix argument at the end is optional.

## Page 1 · The request

**1 · The interruption path · 3 points.** One point for a closed path, one for the gate and load, one for the meaning of the interruption.

The hinge angle determines the sensor reading. The controller turns that reading into a limited request. A delayed reply reaches the local gate, which decides what torque acts on the hinge until the next change. The resulting motion changes the next reading. Draw the load as another input to the hinge. Draw pause directly into the gate. The gate must own the last write and remember the pause, even if the worker sends another reply.

Mara asked for the correction to cease. We have assigned that request the observable meaning $u=0$. Her words leave open how the load will be carried afterward. If she meant “hold me here,” we would need to go back to her before designing the test.

**2 · A unit check · 3 points.** Allow one point each for the discarded dynamics, conversion and numerical result.

With a constant net torque the velocity transient in $J\ddot x+b\dot x=u+d$ decays on the time scale $J/b$. Neglecting it is plausible only when the changes we care about are slow on that scale. Near a reversal or a very short pulse the prediction of an immediate velocity change deserves scrutiny. No value of $J$ was measured here.

Convert torque to N m, time to seconds, then radians to milliradians. For the reduced drag model,

$$
\Delta x_{\rm mrad}=1000\,\frac{u+d}{1000}\frac{\Delta t_{\rm ms}}{1000}\frac{1}{0.20}
=\frac{(u+d)\Delta t_{\rm ms}}{200}.
$$

A net 10 mN m over 20 ms adds 1 mrad. At a 100 mm radius this is about 0.10 mm of travel.

**3 · The cheaper design · 2 points.** One for the table and one for the prior knowledge.

| Command from the start | Final angle at +10 | Final angle at −10 |
|---|---:|---:|
| 0 | +20 | −20 |
| −10 | 0 | −40 |

A constant, known disturbance can be canceled in this model without measuring angle. Betting on a positive disturbance doubles the error if it changes sign. The preset calculation assumes immediate application. The four delayed plans all start with zero applied torque.

## Page 2 · Two commands

**4 · Hand replay · 3 points.** One point per run and one for locating the first divergence.

| Run | k | x | Old hold | Request | x at switch | Next x |
|---|---:|---:|---:|---:|---:|---:|
| A | 0 | 0 | 0 | 0 | 0.6000 | 1.0000 |
| A | 1 | 1 | 0 | −8 | 1.6000 | 1.6800 |
| A | 2 | 1.68 | −8 | −13.44 | 1.8000 | 1.6624 |
| B | 0 | 0 | 0 | 0 | 1.0000 | 1.0000 |
| B | 1 | 1 | 0 | −8 | 2.0000 | 2.0000 |
| B | 2 | 2 | −8 | −16 | 2.2000 | 2.2000 |

At 32 ms both marks are at 1.6. Immediately afterward A moves at $2/200$ mrad per ms and B at $10/200$. The first sample that distinguishes them is at 40 ms. At 52 ms A turns back, so a check confined to 40 and 60 ms misses its peak.

**5 · A false pass · 3 points.** One per angle and one for rejecting the sampled claim.

$$
\begin{aligned}
x(332)&\simeq2.71584+(12/200)(10+6.22793)=3.68952,\\
x(340)&\simeq3.68952+(8/200)(10-38.02171)=2.56865.
\end{aligned}
$$

The unrounded replay gives 3.68951 and 2.56864. Both surrounding samples are inside. For this model the position is linear along each segment. Its absolute value reaches a maximum at an endpoint, so keeping the switches and pauses as well as the samples is sufficient. A plant with inertia could have an interior turning point.

**6 · Gate order · 2 points.** One for carry and expiry, one for pause and drift.

B leaves $q_k$ as the next hold. L and X both leave zero. The L packet still turns up and must be discarded. At 92 ms the local pause clears the old hold and blocks the incoming request. With $u(92)=0$, $x(400)=1.12608+308(10)/200=16.52608$ mrad. The mark can move while the gate does exactly what Mara asked.

## Page 3 · Limits of the argument

**7 · Offset · 2 points.** One for the two equilibria and one for the consequence of integral action.

At rest the unsaturated command balances the load. Thus $0=d-K(x_*+\beta)$ and $x_*=d/K-\beta$. The true angles are 1.25 and 2.25 mrad, respectively. Both readings are 1.25. A stable controller with integral action that succeeds in driving the reading to zero would give $x_*=-\beta$, here 0 or 1 mrad. An integrator that keeps accumulating while the command is pinned at its limit may keep the drive pushing in the wrong direction after the error reverses. This is windup. Adding a state requires a new analysis.

**8 · Poles · 4 points.** One each for the delayed recurrence, characteristic polynomial, numerical comparison and strict boundary with justification.

For an on-time arrival, the old hold is $-K(x_{k-1}+\beta)$ once $k\ge1$. Weight each command by the fraction of the interval it occupies. Subtract the equilibrium to get

$$
z_{k+1}=\underbrace{[1-g(1-\alpha)]}_{a}z_k-\underbrace{g\alpha}_{c}z_{k-1},
\qquad p(\lambda)=\lambda^2-a\lambda+c.
$$

The polynomial follows by substituting $z_k=\lambda^k$. At gain 14 both discriminants are negative, so the product of the conjugates is their squared magnitude.

| Delay | a | c | Magnitude | Small deviations |
|---|---:|---:|---:|---|
| 12 ms | 0.44 | 0.84 | 0.9165 | Oscillate and decay |
| 20 ms | 1 | 1.40 | 1.1832 | Oscillate and grow |

For $g>0$ and $0.6\le\alpha\le1$, $p(1)=g>0$ and $p(-1)=2+g(2\alpha-1)>0$. Both roots inside the unit circle require $c<1$. This suffices for a conjugate pair. For real roots, the signs prevent either endpoint from lying between the roots or on one. Two roots beyond the same endpoint would have product greater than one. Hence the fixed-delay condition is $0<K<10/\alpha$. At gain 14 the boundary is $100/7$ ms. Equality does not give decay. A clipped request breaks the linear recurrence. Growing small deviations alone cannot tell us the eventual amplitude.

**9 · Order · 2 points.** One for memory and one for the additional argument.

The same angle with a different held torque leads to a different next angle. Changing the order changes the state on which each new request is based. For example, at gain 14 the alternating peak is 3.6895, against 2.2837 for the grouped run. Equal counts or even a stability calculation for each fixed delay cannot establish convergence under arbitrary switching. A single positive measure of error that contracts uniformly at every permitted step would suffice. See the extension below.

## Page 4 · The decision on the public cases

**10 · Inspect the report · 4 points.** Give one point each for the correction, totals, symmetry and mean test together, and separate pause assessment.

Replace the starred value with 3.690. The following counts require both tracking limits.

| Gain | Early | Edge | Weave | Block | Reverse | Count |
|---|---|---|---|---|---|---:|
| 0 | Both fail | Both fail | Both fail | Both fail | Both fail | 0/5 |
| 4 | Mean fails | Mean fails | Mean fails | Mean fails | Mean fails | 0/5 |
| 8 | Pass | Pass | Pass | Pass | Pass | 5/5 |
| 14 | Pass | Both fail | Peak fails | Pass | Pass | 3/5 |

With zero bias, zero initial conditions and symmetric clipping, negating the load negates every angle and command. Absolute scores stay the same. Gain 4 on *early* keeps the peak below 3 while its mean is about 2.388. All four plans pass *stop* under the local gate rule. Keep that result separate. Scoring tracking after pause could reward a controller for overruling the person.

**11 · A signed example · 4 points.** One for a supported decision, one for a cost, one for the simpler alternative, one for a falsifier with independent evidence.

> I will carry gain 8 into the next simulation. I give up about 0.529 mrad of mean accuracy on *early* compared with 14. If the load becomes known and repeatable, I will test a fixed balance first. I will withdraw the tracking claim if an independent angle trace crosses 3 mrad between updates, even once.

This decision covers the five uninterrupted rehearsals and one interruption. The tested alternatives do not exhaust the possible gains. A defensible refusal can earn full credit if it cites the unresolved requirement and the cost of waiting. Keep this version dated.

## Page 5 · The independent trial

**12 · The first lost hold · 3 points.** One for the trace, one for the failing requirement, one for the distinguishing evidence.

| Case | u on [40,60) | x at 60 | u on [60,80) | x at 80 |
|---|---:|---:|---:|---:|
| Reference | −8 | 2.2 | −16 | 1.6 |
| late | −8 | 2.2 | 0 | 3.2 |
| missing | −8 | 2.2 | 0 | 3.2 |

At 40 ms the controller requests −16. Both faults clear the hold at 60 ms. The hinge reaches 3 at 76 ms and exceeds it immediately afterward. The next reply arrives at 80 ms. The mean is only 1.4013. Log the sample identifier, arrival time and gate decision to see the rejected reply at 64 ms on *late*. The angle paths alone are identical.

**13 · Two different repairs · 3 points.** One for the quiet case, one for bias with a test, one for the torque bound and remedy.

On *quiet* the initial +2 reading produces −16 for the last 8 ms, giving $x(20)=-0.64$. The baseline stays at zero. The gain 8 peak of 2.688 passes, while its mean of 1.9749 fails. On *zero* the reading understates positive motion by 1 mrad. The predicted equilibrium is +2.25. The first three endpoints are 1, 2.8 and 3.8 mrad. Compare the reading at a known zero and at a second known angle with an independent reference. A nearly constant discrepancy suggests offset.

On *heavy* even commanding −40 throughout leaves a net torque of at least +10. Thus $x(400)\ge400(50-40)/200=20$ mrad for every admissible controller. The actual 26.4 mrad includes the delayed start. A passive counterbalance or smaller residual load changes the feasibility calculation. No gain choice removes the lower bound with the current load and limit.

**14 · Authority and handoff · 2 points.** One for the tie, calculation and reason to honor pause. One for the revised statement and a measurable actuator assumption.

The request from 60 ms is $-8(2.2)=-17.6$. At 80 ms the pause rejects it and removes the current hold. The final angle is $1.6+320(10)/200=17.6$ mrad. Ignoring the pause would have produced a smaller final error of about 1.183 mrad. An objective based on final angle would favor the wrong action.

> Keep gain 8 for the nominal simulation and withdraw the claim under missed replies, unknown zero or overload. Next compare requested torque, accepted torque and independently observed output over time and at different hinge angles, especially after a reversal or pause.

A new policy written after seeing the trial needs fresh evidence. Keep the failed runs alongside the change.

## Optional extension · From the samples to the full path

Use $K=8$, $d=10$, $\beta=0$, $x_0=v_0=0$, no pause and a fresh valid reply at every step with arbitrary $\alpha\in[0.6,1]$. First suppose commands remain linear. Write $w_k=(z_k,z_{k-1})^T$ and

$$
A_\alpha=\begin{bmatrix}0.2+0.8\alpha&-0.8\alpha\\1&0\end{bmatrix},\qquad
Q=\begin{bmatrix}1&-0.5\\-0.5&0.8\end{bmatrix},\qquad V(w)=w^TQw.
$$

To find this particular matrix, set the top left entry to one and try $A_1^T Q A_1=0.8Q$. The bottom right equation gives $0.64=0.8Q_{22}$. The off-diagonal equation gives $-0.8(1+Q_{12})=0.8Q_{12}$. The top left equation then holds too. The determinant of $Q$ is 0.55.

At $\alpha=0.6$ direct multiplication gives

$$
Q-A_{0.6}^T Q A_{0.6}=\begin{bmatrix}0.4176&-0.4136\\-0.4136&0.5696\end{bmatrix}.
$$

Its first diagonal and determinant 0.0668 are positive. At 1 the decrease is $0.2Q$. For fixed nonzero $w$, the function $V(A_\alpha w)$ is convex in $\alpha$ because $A_\alpha w$ is affine and $Q$ is positive definite. Its value is bounded by the larger endpoint value. On the compact ellipse $V=1$ the maximum of those two continuous functions is strictly less than one. Homogeneity now gives a uniform contraction and geometric decay.

Check the assumption about clipping. Since $q_0=0$, the first interval ends at 1, so $w_1=(-0.25,-1.25)^T$ and $V(w_1)=1$. Completing the square gives

$$
V(w)=0.8(w_2-0.625w_1)^2+0.6875w_1^2
$$

where the subscripts here denote components. Thus each current sample satisfies $|x_k|\le1.25+1/\sqrt{0.6875}<2.457$ as long as $V\le1$. Even its raw request has magnitude below 20. Induction justifies the linear step and keeps the state inside the ellipse.

For a fraction $s$ of the interval before the new command acts, the centered position is $z_k-0.8s z_{k-1}$. Set $l=(1,-0.8s)^T$. Cauchy–Schwarz in the $Q$ inner product gives

$$
|l^T w|^2\le V(w)\,l^TQ^{-1}l\le\frac{0.8-0.8s+0.64s^2}{0.55}.
$$

This convex numerator is at most 0.8 on $[0,1]$. The same 2.457 mrad bound holds up to the switch. After the switch the remaining segment joins two bounded positions linearly. The first interval goes straight from 0 to 1. This proves a continuous peak bound for the stated initial condition and delay range. The bound alone does not certify the 1.60 mean requirement. An expired hold changes the update matrix, and changing the load or bias calls for a fresh check of the center and initial ellipse.

[Chapter 17](README.md) · [Reading guide](../Readings.md#17--feedback-and-control)
