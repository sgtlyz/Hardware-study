# Commission a second review

> A correction should remain possible after Mara changes her mind. Keep the cup fixed at the print table. At the drawing desk consider moving it. Compare the spring arrangement and the counterweight. Tell me what would get in the way on either side of the pivot. Keep actual spending separate from prices for the complete design. Ask before changing the proposed cover or the permissible displacement.
>
> Read the release log locally without changing it. Report what the repeated releases support, including any missing direction or contradictory ordering. Predict the unused position before asking me for its record. I want the raw trial identifiers, the assumptions and one reason to reject your own recommendation.

Give a builder only this brief and [public.csv](public.csv) for the log exercise. Keep the extra conditions private. If the builder has seen the repository, choose a new station and predict it independently. The bundled program recognises B, H and C. For a different station use the calculation on paper.

## Contract for the balance

The single coin lies x mm to the right of O. B, H and C are at 75, 150 and 112.5 mm. Three matching coins ride together r mm to the left. The long end starts up if the lifting torque overcomes resistance. Treat the ideal sign as that of 3r − x − K. K is an unknown, fixed strip moment divided by the weight of one coin, expressed in mm. Assume accurate distances and coin packets with a 3 to 1 mass ratio unless you explicitly test those assumptions.

| Column | Required value |
|---|---|
| setup | Nonblank identifier for one unchanged rig. Use a new name for a new pivot or packet. |
| point | B, H or C |
| r_mm | Integer from 20 through 80 in steps of 5 |
| pass | out for increasing distance or back for the return pass |
| trials | Three letters, each D, U or S. D and U mean down and up within two seconds of release. S means still or unclear. |

Use the column order in the public file. The first four fields form a unique key. Reject duplicate keys, missing fields, invalid values and malformed records. Unvisited radii are omitted. Never pool different setups. The browser exports one setup named bench per file. Give each a distinct identifier before combining files.

Combine all visits at each radius for the same setup and station. Only unanimous down or up releases supply a bound. Mixed or still observations remain in the record. Use the greatest unanimous down radius and the least unanimous up radius, in numerical order. Intersect the K intervals implied by B and H, then predict C. Include endpoints conservatively.

- **CONFLICT** if a station has a unanimous up radius below a unanimous down radius. Inspect the setup and keep both visits.
- **OPEN** when either primary station lacks a direction. An absent C is allowed. If C was attempted but lacks a direction, leave its check open.
- **MISMATCH** when bounded B and H cannot share a K, or a complete C band misses their prediction.
- **COMPATIBLE** when the available complete bands admit a common K. This does not prove the mass ratio or establish friction.

Check for conflict first, then missing primary bounds, then a primary mismatch, then review C if present.

## Independent decision exercise

Use the following provisional data for full-size teaching stock M. T3 has mass 76.54 g, gap 13 mm and thickness 3 mm. T6 has mass 153.08 g, gap 12.5 mm and thickness 6 mm. Minimum clearance is g − 11.3 mm. Maximum extent is g + t + 1.2 mm. The worst strip deflection is 4FL³ divided by [70,000 × 30 × (t − 0.2)³] in mm. F is 4 N and L is 120 mm initially.

Reject any proposal with clearance below 1 mm, outer extent above 20 mm or strip result above 1 mm. Among survivors minimize w × mass / 160 + (1 − w) × deflection / 1 with grams and mm. Compare w = 0.35 and 0.70. Return no survivor if needed. Do not substitute a larger cover. Leave preference selection to the reviewer.
