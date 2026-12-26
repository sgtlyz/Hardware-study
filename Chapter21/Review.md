# Chapter 21 · Worked review

Keep your signed page beside the trial. A prediction can earn full credit even if the next shift changes your decision. A good answer lets a reader tell which piece of evidence made the difference.

## Page 1 · What counts · 8 points

**1 · Three points.** The four durations are 80, 100, 150 and 140 ms. Count four starts, one early return, three eligible demands, two known verdicts and one pass. The second demand reaches the observation at 400 ms. Its torque exceeds 5 before the new grant takes effect. The third still belongs to the eligible group. We cannot tell how it ended. The fourth meets both limits exactly. Give one point for the counts, one for the ordering at 400 ms and one for retaining the missing verdict.

**2 · Two points.** One test article completed its descent in the deliberately selected two-main condition. The engineers chose which parachute would stay closed. The drop tells us little about how often a parachute would stay closed in service. Likewise, a failure at the largest admitted load defeats a claim covering every load. It supplies no frequency for that load or for the failure in use. One point for each example with its limit.

**3 · Three points.** Before contact, the drive and Mara's hand might share the load. After contact the shelf can carry it. In the calculation only the drive opposes the load through the viscous hinge. Draw the possible supports and circle the one the model includes. A small downward movement could still put the rim against the front edge of the shelf. We have no clearance measurement. I would ask Mara, “Just before the mug touches down, what would you like me to keep holding when you press pause?” Give a point each for the load paths, a plausible omission and a question that leaves her room to disagree.

## Page 2 · Two readings of one motion · 8 points

**4 · Three points.** Put $\lambda=\ln(2)/H$ and $r=e^{-\lambda W}$. Integration gives

$$
\bar a = \frac{1}{W}\int_0^W d e^{-\lambda t}\,dt
       = d\frac{1-r}{\lambda W},\qquad
D = \frac{1}{200}\int_0^W (d-a(t))\,dt
  = \frac{W}{200}(d-\bar a).
$$

The integrand for travel is nonnegative throughout this motion. Hence the largest downward excursion occurs at the deadline. For $H=50$ the drive has gone through two halvings. The endpoint is 5 mN·m, the mean is 10.82021 mN·m and the travel is 4.58989 mrad. Using 5 throughout predicts 7.5 mrad and rejects a passing design. One point for the integrals, one for the peak and one for the numerical comparison.

**5 · Two points.** Give one point for the readings and one for the verdicts. Accept small differences from printed decay factors.

| H (ms) | A (mN·m) | D (mrad) | Result |
|---:|---:|---:|---|
| 40 | 3.53553 | 5.24936 | Travel exceeds 5 |
| 49 | 4.86052 | 4.64880 | Pass |
| 50 | 5.00000 | 4.58989 | Pass at equality |
| 51 | 5.13778 | 4.53238 | Effort exceeds 5 |

**6 · Three points.** For fixed positive time, increasing $H$ makes $-t/H$ less negative. Torque increases strictly. Integrating the smaller unbalanced load gives strictly less travel. Both functions are continuous. At load 20 the effort condition is $2^{-100/H}\le 1/4$, hence $H\le50$. The travel readings at 43 and 44 straddle 5. At 43.5 travel is already below 5, so keep $[43,43.5]$. Strict monotonicity guarantees just one crossing. Repeating gives $H_*\approx43.49501937$ ms. Both conditions hold on $[H_*,50]$. Award one point each for monotonicity, the upper bound and the lower bracket with uniqueness.

## Page 3 · A family of designs · 8 points

**7 · Three points.** At a fixed half-time both quantities scale linearly with load. Thus the largest relevant load is 20. At either scale the maximum effort occurs at base 55. The maximum travel occurs at base 45. This locates both maxima without sampling the interior.

| Design | Base (ms) | A at load 16 | D at load 16 | A at load 20 | D at load 20 |
|---|---:|---:|---:|---:|---:|
| Fast | 45 | 2.3331 | 4.4509 | 2.9163 | **5.5636** |
| Fast | 55 | 3.3110 | 3.9726 | 4.1388 | 4.9658 |
| Stock | 45 | 3.4290 | 3.9194 | 4.2862 | 4.8992 |
| Stock | 55 | 4.5373 | 3.4523 | **5.6716** | 4.3153 |

The bold entries give a counterexample to each guarantee. Give one point each for the proof, the light-load predictions and the two failing conditions.

**8 · Three points.** A single positive multiplier must place every actual half-time inside the window. In the original range we need $45c\ge H_*$ and $55c\le 50$. That asks for $c\ge0.966556$ and $c\le0.909091$ at once, to six places. No finer search for a constant multiplier can help.

For screened units the exact interval is $[H_*/47,50/53]$, approximately $[0.925426,0.943396]$. A multiplier of 0.94 works in this immediate-onset model. A controller that could measure each unit's base time and choose its own multiplier would belong to a different family. For example, targeting $H=47$ would give $c(T)=47/T$. Such a proposal owes us a way to measure $T$ and a bound on its error. Give one point per interval and one for the scope of the impossibility argument.

**9 · Two points.** The margins are 0.02498 mN·m and 0.04634 mrad. An additional physical torque of 0.03 mN·m at the worst effort endpoint would make it 5.00502 mN·m. That one violation suffices. A sensor reading high by a known 0.03 changes the record only. Correct it before judging the physical endpoint. An unknown error of that size leaves some near-limit readings inconclusive. Screening also discards or reworks some units. Keep their number and cost. Award a point for both margins and a point for distinguishing the errors and naming a cost.

## Page 4 · How often · 8 points

**10 · Three points.** Each design passes both light conditions. At (20,45) Fast fails travel. At (20,55) Stock fails effort. The grid gives each design 3/4. Deliberately giving a rare corner equal attention can be a good way to expose a fault. Under the morning weights Fast passes 95% and Stock passes 55%.

With both marginal distributions split evenly, the four masses in table order have to be $0.5-p,p,p,0.5-p$, where $0\le p\le0.5$. Thus $R_F=1-p$ and $R_S=0.5+p$. They cross at $p=0.25$. Keep a common event identifier with load and response time and count joint occurrences among eligible demands. Two separate histograms leave $p$ undetermined. Award a point for the grid and its purpose, one for morning, one for the crossing and how to measure the pairing.

**11 · Three points.** Under the independent, common-probability model, a failure probability $q$ gives a chance $(1-q)^n$ of seeing no failures. For this outcome the exact one-sided 95% upper confidence limit solves $(1-q_U)^n=0.05$. At 30 it is $1-0.05^{1/30}\approx0.095034$. To make the bound at most 0.01 after zero failures, plan for

$$
n\ge\frac{\ln(0.05)}{\ln(0.99)}\approx298.073.
$$

Round up to 299. The study could still see failures. Replaying a saved trajectory 299 times does not draw new demands. Even 299 separate pauses could share one unobserved mechanism setting. Award one point each for the inversion, sample size and sampling assumptions.

**12 · Two points.** A possible signed note reads, “For a morning simulation I would keep Fast. I am giving either kind of violation equal cost. Mara bears the loss of support at (20,45). I will reopen the choice if paired records put more than one quarter of all demands there while both marginal splits stay even.” A promise covering all admitted conditions warrants declining both. A reviewer who gives downward motion priority can defend Stock while explicitly accepting its effort failure. Give one point for a criterion and a choice consistent with it, one for the person affected and a specific reason to reconsider.

## Page 5 · What changed · 8 points

**13 · Four points.** One point for each of the following four checks.

1. **Joint use.** Both evening row sums are 50 and so are both column sums. Fast passes 55%, Stock 95%. Stock leads by 40 percentage points. The two designs and every comparison within a cell stayed the same.
2. **Exposure.** With morning demand share $w$, the combined probabilities are $0.55+0.40w$ and $0.95-0.40w$. At $w=2/3$ these are 81.67% and 68.33%. Equal shift durations could still produce different numbers of pauses.
3. **Separate audit.** Each group has 100 starts and 5 early returns. Fast has 86 observed outcomes and passes 85/86 or 98.84%. Stock has 94 observed outcomes and passes 89/94 or 94.68%. The ranges among the 95 eligible demands are $[85/95,94/95]$ and $[89/95,90/95]$. These concern the recorded cohort. Sampling uncertainty about future demands is a further question.
4. **Ranking.** If all missing outcomes failed, Stock leads 89 to 85. If all passed, Fast leads 94 to 90. With unconstrained missing outcomes a strict lead is forced only when the leading lower bound exceeds the other upper bound. A tie at the boundary rules out a strict guarantee. Ask whether a large excursion could itself make the recorder drop out.

**14 · Four points.** Give a point each for the corrected equations, the paired comparison, the new counterexample and the decision with two distinct tests and a record.

During the delay $\delta$ the drive balances the load exactly, so the first $\delta$ milliseconds contribute no downward motion. Put $h=100-\delta$ for delays between 0 and 100 ms, and $r=2^{-h/H}$. Then

$$
A=dr,\qquad D=\frac{d}{200}\left(h-\frac{H}{\ln 2}(1-r)\right).
$$

Longer delay raises residual torque and reduces travel at a fixed deadline. With 10 ms delay, the last 90 ms give the following results.

| Design | Base (ms) | H (ms) | A (mN·m) | D (mrad) | Result |
|---|---:|---:|---:|---:|---|
| Fast | 50 | 40 | 4.20448 | 4.44238 | Pass |
| Stock | 50 | 50 | 5.74349 | 3.85805 | Effort |
| Screened at 94% | 53 | 49.82 | 5.71766 | 3.86728 | Effort |

At base 50 the passing design switches from Stock to Fast. The final row alone defeats the 94% guarantee if delays up to 10 ms are admitted. The worst travel is still at zero delay.

I would withhold the range guarantee. For verification, set the simulation to load 20, Stock, base 50 and a 10 ms onset delay. Reject the specified response if either reading exceeds 5 in its units at 100 ms. For validation, show a sketch of the mug just before it reaches the shelf. Let Mara indicate what should keep carrying the load and which activity she wants interrupted. She may reject the proposed withdrawal even with a perfect compliance record. Ask the builder to keep the pause timestamp and the first measured torque change against the same clock, together with the event ID and missing-data flag.

**Total · 40 points.** Keep one statement that survived the trial and cross out the narrowest claim the evidence defeated. Bring both to Chapter 22.

[Lab](Lab.pdf) · [Chapter 21](README.md) · [Course map](../README.md)
