# A reach that can change direction

## The commission

> I want to know whether an arm support can give back the freedom to change course when somebody releases the switch. At the print table the cup stays put. Compare two candidate arms with the same command history. Tell me where a detour is geometrically impossible, where it takes extra force and where the available evidence leaves us guessing. At the drawing desk I can move the cup. Keep that option in your recommendation.
>
> Give me a small read-only calculation that runs locally. Keep directions in the output. Return the force at a named point, the posture, and any constraint that prevented the requested comparison. Explain how I could disprove one prediction on a bench. Leave the choice of acceptable effort and the meaning of a successful interruption with Mara and the designer.

Give the builder this page and [public.csv](public.csv) only. Reserve one case with your own prediction. If the builder already has access to the whole repository, invent a new case after receiving the model. Record the first answer before requesting revisions.

## The model boundary

Use a vertical plane with x right and y up. Measure angle counterclockwise from horizontal. The command history for both arms is Yield D. Release occurs at 600 ms, the forward command drops at 660 ms and stays off through 2,000 ms. The combined delay uncertainty is ±5 ms. For this exercise assume the drive fully disengages. The event record alone cannot establish that.

Consider only static postures after disengagement. Neglect link mass, rotation friction and structural deflection. The frame stays fixed. At H a downward weight acts in addition to the holding fixture. Report forces applied by the fixture to the arm. Positive P acts in the direction of increasing angle, positive Q points away from the pivot.

- **G** has a frictionless hinge at O and a rigid 300 mm link. The fixture supplies only P. An imposed radial detour is impossible in this model.
- **C** has the same hinge. A tip slider moves by s relative to 300 mm. A centering spring exerts −200s newtons for s in metres. Hard stops at ±15 mm can push against further travel. The lifting spring connects B, fixed 150 mm along the link, to frame anchor A at (150, 200) mm relative to O. It pulls along BA with 50 N/m times the positive extension beyond its free length. It goes slack when shorter.
- **Desk** has a movable cup. The handle must be at or below 240 mm. Leave at least 20 mm between the page edge and a coaster extending 30 mm toward the page from the handle. Allow ±4 mm of placement error. Compare page edges at 170 and 185 mm. This coordinate has a different origin from the bench radius.

## The file

Each row is an independent request. Use the column names and order below.

| Column | Meaning |
|---|---|
| case | Unique nonblank identifier |
| angle_deg | Angle above horizontal, 0 through 90 degrees |
| weight_N | Downward load, 0 through 10 N |
| mode | `held` prescribes s for C. `free` sets Q to zero and keeps the angle fixed. G always stays at 300 mm. |
| offset_mm | For held tests specify a value strictly between −15 and +15 mm. For free tests leave blank. |
| rest_mm | Free length of the lifting spring, 0 through 300 mm |

Require finite numbers. Reject a prescribed stop position because the division of radial force between the stop and the fixture is then ambiguous. With a free radius return the equilibrium position and the outward contact reaction, including a possible zero at first contact.

Report spring span, tension, signed moment arm, spring torque and energy. Report P for each feasible arm, Q for C and any contact reaction. Subtract P readings only at a common point. Give the units and one check independent of the implementation. A static solution cannot settle a question about speed after release.
