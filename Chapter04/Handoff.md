# One worked handoff · Open after the extra observation

**My recommendation.** Schedule a higher-rate independent vibration test. Under the stated assumptions the 42 Hz model survives the extra reading. The six uniform samples alone were inconclusive. The data do not identify a unique physical source.

## Recover the angle

With equal load and track, use x = 2y / (1 − y + √((1 − y)² + 4y²)). At a mechanical angle of 90° with an illustrative +2° offset, the voltage is about 1.349467 V. Multiplying its normalized reading by 180 gives only 73.607°. A constant offset in angle cannot undo this nonlinear voltage conversion.

The derivative of y with respect to x is (1 + x²) / [1 + x(1 − x)]². On [0,1] it is at least 1/1.25² = 0.64. The inverse is therefore at most 1/0.64 as sensitive in normalized units. Half a microvolt of rounding contributes at most 180 × 0.0000005 / (3.30 × 0.64) ≈ 0.000043° per decoded observation. Subtracting the reference can double that bound. The stipulated 0.0002° is conservative for this synthetic file. It says nothing about actual mounting compliance or converter precision.

## Keep the fit and the check apart

The 45° observation decodes to about 47°. Subtract the 2° offset from the independently decoded check to obtain approximately 70°. Keep the success local to that angle and installation. If the check fails, the procedure stops before comparing the motion models.

## Collect information that the program lacked

For times n/50, the phases differ by a sign and a whole number of turns. The cosines match. A common deterministic smoother maps the identical predictions to identical outputs. It cannot select the physical motion. Averaging can also remove short events that survived the clock.

At 10 ms the candidate angles are about 91.7526° and 88.2474°. The added voltage decodes, after correction, to about 88.2474°. Its residual against 8 Hz is roughly −3.5052°. The 42 Hz candidate fits.

All available times are multiples of 10 ms. A 58 Hz cosine with the same phase also agrees on that grid because 58 = 100 − 42. I would next vary the clock and investigate the analog bandwidth. Inferring intent would require a different experiment altogether.

## A fair objection

The supplied program assumes that the recorded clock is exact and that both trials share a mounting. It cannot detect a mislabeled installation. For real records I would add installation IDs, the reference uncertainty and an independently checked timestamp source. I would treat a mismatch as an unresolved comparison.
