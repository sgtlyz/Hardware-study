# A commission for Project 01

> I need a support that can change direction without striking the post or the proposed cover. Keep the pivot, hand position and spring anchor where they are. Give me two revisions I can still edit. Show where each would fail, including changes that would make it harder for Mara to turn a page. Flag any requirement you want to change. Leave that decision with us.
>
> Start with a read-only calculation that takes one row per test. Preserve signs, units and the individual results. I want to see when a pose clears even though the design fails elsewhere. Keep the bending fixture and the working assembly separate.

Send this brief and [public.csv](public.csv) only. Ask for a local script, one force sketch and a table you can reproduce. Keep a new case under your control. If the builder has repository access, choose new values after the implementation is returned. No access to CAD files, hardware or a network service is needed for this calculation.

## Geometry and limits

In the front view rotate the blank about O at the origin. In link coordinates the rectangle runs from −10 to 310 mm along its length and ±15 mm across. Three 8 mm holes have centres at 0, 150 and 300 mm along its axis. A cylindrical post of radius 8 mm sits at A = (150, 200) mm. Its depth is 0 through 10 mm. The link starts at face gap g and ends at g + t. Check for overlap, contact or separation at the requested nominal pose. Separately consider the full 0–90° sweep.

Allow ±0.4 mm on gap, ±0.3 on post height, ±0.2 on thickness and ±0.6 on running position toward or away from the plate. Keep at least 1 mm post clearance through the full sweep. The far face may reach 20 mm from the plate. Use the worst permitted combination for each check. The 0.6 mm allowance is hypothetical. No additional displacement from the strip fixture belongs in this stack.

Separately clamp a strip spanning L millimetres to the tip load. The force acts normal to its broad face. Use a rectangular section 30 mm wide, linear elasticity, small displacement and a fixed root. Ignore the bores for bending. Use the true nominal volume including the bores for mass. Maximum tip deflection is 1 mm at the thinnest allowed section. Stock M has modulus 70,000 MPa and density 2.70 g/cm³. Stock P has modulus 2,500 MPa and density 1.20 g/cm³. Both are fictional. Flag a predicted displacement above 5% of span for further review. Use the flag as a prompt to check the assumptions.

## Cases

Use exactly these columns, in order. Each row starts afresh. Numerical entries must be finite. Ranges are inclusive.

| Field | Values |
|---|---|
| case | Unique nonblank label |
| stock | M or P |
| t_mm | Nominal thickness from 2 to 10 |
| gap_mm | Nominal face spacing from 2 to 18 |
| angle_deg | Angle above horizontal from 0 to 90 |
| force_N | Transverse strip load from 0 to 8 |
| span_mm | Exposed strip from 50 to 130 |

For each case report nominal pose, mass, nominal root stress, nominal and worst tip displacement, minimum signed post gap and maximum extent. KEEP means all three classroom limits hold, including equality. Compare before rounding. Show the separate reasons for REVISE. A negative gap is a positioning deficit. It does not measure overlap volume.

Return one reason to reject a solution even if it passes all three screens. State what evidence would change your view.
