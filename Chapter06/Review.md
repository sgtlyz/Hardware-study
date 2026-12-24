# One review of the two arms

I started by backing the sliding arm. It gave Mara a way to change the reach and it took some of the weight. I would now keep it as a candidate for a narrower range of poses. My first sketch showed an unloaded slider halfway along its travel. I had quietly given Mara 15 mm to move inward. Gravity had already spent some of it.

## 1 · The two tables

In my plan view the hand first moves away from the page, passes the wet patch and returns toward the handle. The hand needs room to change the direction of the next few millimetres. A guide has a place too. I would welcome a straight guide for a long cut along the margin of a finished print.

Let h be the nominal handle mark and x the actual position. At the extremes we need h − 4 − 30 ≥ p + 20 and h + 4 ≤ 240. Thus p + 54 ≤ h ≤ 236, all in millimetres.

- With the small page, every mark from 224 to 236 works in this one-dimensional test. At 230 the extreme clearances are 26 and 34 mm.
- With the wider page we would need h ≥ 239 and h ≤ 236. I would ask whether the cup may change sides. If Mara needs a colleague to move it on every page turn, we have given that colleague a job.

A moving cup makes sense at the drawing desk. It would violate the fixed ring constraint at the print table.

## 2 · Two drawings and a command

At 30° on the scaled drawing, A is 3 cm right and 4 cm up. B is 3 cm from O along the link. G ends at 6 cm. C can extend to 6.2 cm for the requested shift. The radial component of weight points toward O. I expect an unrestrained slider to move inward. The bench view drops the sideways direction in which I drew the detour around the ink.

In D, the delay is 660 − 600 = 60 ms. The uncertainty gives 55–65 ms, within the 80 ms command deadline. The complete command record shows no restart through 2 s. I circled nothing. The log contains no observation of joint torque. The original final position cannot be reused for either new build.

## 3 · The force diagram

On the whole moving arm I draw the pin reaction at O, tension at B, weight and both fixture components at H. The pin reaction and Q have zero moment about O. The centering spring acts at two points on the moving assembly. Its two collinear forces cancel. Keep only the slider and one of those forces crosses the new boundary.

Tension at B points along (A − B)/d. Taking its moment about O gives T times

```text
m = [Bx (Ay − By) − By (Ax − Bx)] / d
  = (Bx Ay − By Ax) / d.
```

Write r = L + s. The angular balance is rP + Tm − rW cos θ = 0. Remove T for G. For C the radial slider balance in the interior gives Q = W sin θ + 200s. Positive Q and positive s point away from O. The table holds C at the middle of its travel.

| Angle | d (m) | T (N) | m (m) | P for G (N) | P for C (N) | Q for C (N) |
|---|---:|---:|---:|---:|---:|---:|
| 0° | 0.20000 | 6.000 | +0.15000 | 4.000 | 1.000 | 0.000 |
| 30° | 0.12661 | 2.330 | +0.11635 | 3.464 | 2.560 | 2.000 |
| arctan(4/3) | 0.10000 | 1.000 | 0 | 2.400 | 2.400 | 3.200 |
| 90° | 0.15811 | 3.906 | −0.14230 | 0.000 | 1.853 | 4.000 |

At vertical, B is directly above O and the pull has a rightward component. A clockwise moment follows without any calculation. Near vertical the spring energy increases with angle, so the spring resists an increase in angle. At alignment the line of action passes through O. Tension still loads A and B. The two equal P readings even conceal a difference in what carries the radial load.

## 4 · The inward travel that disappeared

At 0°, imposing +10 mm on G violates the length constraint. An infinite number in a force column would suggest that we had measured a material law. We have no such law. For C, Q = 200(0.010) = 2 N. P = 4 − 0.900/0.310 = 1.097 N. The lifting spring acts at the same B, while the fixture now acts farther from O.

With Q set to zero the unconstrained solution is s = −W sin θ / 200 metres. At 30° it gives −10 mm, leaving 5 mm inward. The spring torque stays at about 0.271 N m. Dividing it by 0.290 m gives a larger tangential contribution than dividing by 0.300 m. P falls from 2.560 to 2.529 N.

At 90° the formula would put the slider at −20 mm. That point does not exist on the rail. The lower stop holds the slider at −15 mm, the centering spring supplies 3 N outward and the stop adds 1 N. At the first contact angle, arcsin(3/4) ≈ 48.59°, the stop carries zero force. Further inward travel has already run out. The lifting spring changes direction only at 53.13°.

## 5 · Review the implementation

I asked for blocked positions, signed components and the contact load. I kept the acceptable effort and the required direction of escape out of the builder’s scoring rule. My private trial was a free slider at 30° carrying 8 N. The inward load is 4 N. I expect −15 mm and 1 N of stop reaction. The proposed shortcut on page 3 gives zero stop reaction and leaves a 1 N imbalance. Its fixed radius also corrupts the torque conversion. At vertical the absolute value changes the direction of the answer.

| Case | Prediction | What the case catches |
|---|---|---|
| empty | P for C = −1 N | The fixture has to push down at the level pose. |
| loaded | P for C = +3 N | A 4 N change of weight changed P by 4 N. The spring still contributes 3 N at the tip. |
| loose | T = 0, moment = 0, P for C = 2.4 N | Compare the aligned public case. The same tangential reading can accompany a slack spring or a taut one. |
| between | N ≈ 0.064 N outward, moment ≈ +0.021 N m | The spring still helps lift at 50° while the stop prevents further inward travel. |
| inward | Q = 2 − 2.4 = −0.4 N, P for C ≈ 2.523 N | C requires inward fixture force. G cannot reach the prescribed point. |

For an unseen test of your own, change a parameter that your implementation might have treated as a constant. A case that appears in this file is no longer unseen by a builder with repository access.

## 6 · What I would propose next

My original sentence was “Let the arm give way as soon as the drive turns off.” I would now ask for the direction, starting pose and excursion of one correction Mara cares about. On a dummy fixture I would reproduce that excursion, recording both force components and displacement on the command clock. Repeat the approach from either direction. A repeatable force difference beyond the instrument uncertainty would make me investigate drag and friction. A time history of motion would be needed for a claim about coast.

I would keep C for a bench comparison if Mara needs radial corrections at low angles. If she wants predictable travel along an arc and a different route around the wet patch, I would give G another look. Neither candidate has earned an on-body test from these calculations. At the drawing desk I would try the 230 mm mark first and watch a complete page turn. Mara gets to reject that arrangement if it interrupts her work.

R1 applies to uninterrupted reaches. D tests R2 and R3 for one command history. F in [the previous review](../Chapter05/Review.md) still defeats a general no-restart claim. Both mechanisms need new physical measurements. A passive desk rearrangement has no switch or drive to score.

## Loads for Chapter 07

These vectors are **forces applied to the fixed frame**, in newtons. Positive components point right and up. The loading fixture is supported separately. The origin is the pin O. The anchor is at (150, 200) mm. Static, 4 N, original springs. Hold C at s = 0 when level and leave it radially free when vertical.

| Arm and angle | At pin O | At anchor A | Internal slider contact |
|---|---|---|---|
| G, 0° | (0, 0) | absent | absent |
| C, 0° | (0, +3) | (0, −6) | none |
| G, 90° | (0, −4) | absent | absent |
| C, 90° | (+1.755, −2.765) | (−3.705, −1.235) | stop pushes 1 N up on slider |

For vertical C the fixture pushes left with about 1.950 N. Add this to the load and the spring pull at B to get the force the arm applies at O. The two frame forces sum to (−1.950, −4) N. The slider contact is internal to the moving assembly. Adding it again to the frame total would count it twice.

At the level pose the anchor load alone contributes −0.900 N m about O. Replacing both loads with a single downward force at O would erase that moment. Pass the pin and anchor locations, their attachment geometry and the sign convention to the next designer. We still need attachment areas, section dimensions, material properties, strap contact geometry and a loading history before judging failure.

## Marking guide · 40 points

| Task | Points | Evidence |
|---|---:|---|
| 1 | 6 | Detour and rival use (2), both placement intervals (3), burden on another person (1) |
| 2 | 6 | Scaled sketches and missing direction (3), inward prediction (1), deadline and limit of evidence (2) |
| 3 | 10 | Both force diagrams (3), signed moment and equilibrium (3), table (3), independent sign check (1) |
| 4 | 6 | Blocked request and two components (2), free positions (2), threshold and reaction (2) |
| 5 | 6 | Commission with reserved choice (1), prior prediction and reason to reject (2), tests and interpretation (3) |
| 6 | 6 | Revised recommendation and rival use (2), physical test and authority to reject (2), frame loads and contact accounting (2) |

A different recommendation can earn full credit. Say which part of Mara’s work it serves, report a result that would change your mind and keep the force directions checkable.
