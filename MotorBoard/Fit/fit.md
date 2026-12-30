# A board that sits flat until the cable arrives

The green rectangle fits the base. Turn it over. A row of solder tails sits exactly where the support rail runs. At the front, a window sized for the receptacle catches the molded end of the cable.

Keep the board fixed and try two revisions of the carrier. All dimensions here are invented for a passive fit exercise. The board has no electrical function, pin map or mounting pattern. Use the dummy parts only. This exercise cannot qualify an enclosure or authorize powered use.

## Predict the first contact

Work in millimetres. The board starts at x = 0. The cable approaches along positive x, the centerline is y = 0 and the bottom of the base is z = 0. Use these bounds for the full model.

| Solid | x | y | z |
|---|---|---|---|
| Base floor | −3 to 60 | −20 to 20 | 0 to 2 |
| Front wall before cutting | −3 to −1 | −20 to 20 | 0 to 13 |
| Support rail | 3 to 57 | −3 to 3 | 2 to 5 |
| Dummy board | 0 to 60 | −20 to 20 | 5 to 6.6 |
| Molded plug envelope | −14 to 0 | −6 to 6 | 5.1 to 11.1 |
| Solder-tail envelope | 18 to 22 | −1 to 1 | 2.6 to 5 |

In revision 1, cut a centered U-shaped opening through the wall, 10 wide, starting at z = 6.1 and open above. Leave the rail continuous. In revision 2, widen the opening to 14, lower its sill to z = 4.1 and remove the rail between x = 17 and 23 down to the floor.

Predict the side gap, the gap above the sill and the clearance under the tails. Sketch a section along y = 0 and an end view looking down the cable. The section hides the side gaps. Give an assistant only the board and carrier dimensions first. Record which missing dimensions it requests before declaring a fit.

## Build the assembly in SOLIDWORKS

1. In an MMGS part, sketch the base rectangle on the XY plane and extrude 2. Add the front wall and rail with boss extrudes from the top of the floor. Merge those features. Cut the front opening through the wall only.
2. Create configurations R1 and R2. Set the opening width and sill per configuration. Suppress the rail relief in R1. In R2 cut from the top of the rail down 3, stopping at the floor.
3. Make the board, plug and solder envelope as separate rectangular parts. Fix the carrier in a new assembly. Use datum planes and distance mates to place the three proxies at the coordinates above. Keep the board underside at z = 5 in both revisions. A mate to the obstructing face could lift the whole board and hide the error.
4. Compare R1 and R2 with [Interference Detection](https://help.solidworks.com/2025/english/solidworks/sldworks/HIDD_DVE_INTERFERENCE.htm). Check carrier against plug, then carrier against tails. Exclude coincident faces when comparing volumes. Use Measure on a section to check the remaining gaps. Save an end view and a longitudinal section at the same scale for each configuration.
5. Leave the carrier fixed. Increase the plug width to 14 and then 15. Record when positive clearance disappears and when material first overlaps. Those are distinct events.

For an actual fit review, import the populated board STEP into a copy of the assembly. Mark any missing connector bodies or underside parts. Add measured cable ends, tool access and a withdrawal path. Record the common datum and check one mounting distance against the board drawing before interpreting the result.

## Reproduce it without a CAD license

Open [fit.scad](fit.scad) in OpenSCAD. Set `revision` to 1 or 2 and preview `assembly` or `section`. The preview colors distinguish the solids. An exported assembly STL fuses intersections, so keep the original components separate for inspection.

Run from this directory. The first command uses only Python. The second also requires OpenSCAD on PATH. It exports temporary meshes, subtracts each envelope from a fresh base and compares the lost volume with independent box arithmetic. It checks the nominal bounds of the three printable parts too.

```sh
python -B fit_checks.py
python -B fit_checks.py --render
```

The seven cases in [fit_checks.py](fit_checks.py) exercise the supplied dimensions. For a different design, update the independent box model and predictions before comparing meshes. The fixture dimensions and the two test gauges are editable in the SCAD source.

## Print only the section you need

The coupon keeps the entire front opening and the rail around the tails. It spans x = −3 to 26 and y = −12 to 12. The two coupons share a dummy blade and a plug gauge. On Windows the same parts are available from the Customizer. Select a part, render with F6 and export STL. A POSIX shell can run the following commands in this directory.

```sh
openscad -D 'revision=1' -D 'part="coupon"' -o /tmp/fit-R1.stl fit.scad
openscad -D 'revision=2' -D 'part="coupon"' -o /tmp/fit-R2.stl fit.scad
openscad -D 'part="blade"' -o /tmp/fit-blade.stl fit.scad
openscad -D 'part="plug"' -o /tmp/fit-plug.stl fit.scad
```

Print the two **29 × 24 × 13** coupons floor down with the same settings. Print the blade flat with the tail up, then turn it over for testing. Its 26 mm length ends flush with the rear of the coupon. Center the blade, tails down, with the overhang 2 mm inside each side edge. Check whether both ends seat without rocking. Hold it level during the test. The single rail cannot restrain roll.

Test the **14 × 12 × 6** plug gauge separately. Guide its 14 mm length through the opening with the 12 mm face width centered and the underside at z = 5.1. Use a paper end-view template with a height mark referenced to the base bottom. Record whether the gauge can enter straight. Lifting it over the sill changes the test. Stop on contact.

| Revision | Printed slot width | Measured plug width | Lower-edge gap | Blade seats | First contact or closest approach |
|---|---|---|---|---|---|
| R1 | | | | | |
| R2 | | | | | |

If no printer is available, keep the model results and leave the two physical rows open. A printed gauge tests a rectangular envelope. A flexible boot, the actual cable and the neighboring connectors still need a simultaneous dry fit.

## Check the prediction

The R1 plug intersects the 2 mm wall over a cross-sectional area of 12 × 6 − 10 × 5 = 22 mm². That gives **44 mm³**. The rail takes up the entire 4 × 2 × 2.4 tail envelope, **19.2 mm³**. The 0.6 mm gap to the floor is irrelevant while the rail blocks the tails.

R2 removes both intersections. It leaves 1 mm at each side of the plug, 1 mm above the sill, 1 mm at each end of the tail relief and 0.6 mm below the tails. A 14 mm plug gives zero geometric overlap and zero side clearance. A 15 mm plug produces 12 mm³ of interference. Use your measured variation to justify any clearance you propose for a real part.

## Two records from the workshop

- [Dominic Böttger's sensor case](https://dominic-boettger.com/blog/3d-printed-case-with-claude-code-openscad/) went through seven revisions and three prints. An underside photograph exposed pins at the intended support. Keep a photograph of each face with the dimensional drawing.
- [Robotont 3](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1406645/full) combines printed mechanics, a KiCad mainboard and outsourced surface assembly. Its [replication package](https://github.com/robotont/robotont-frobt-2024-replication-package) pins mechanical and electrical revisions together. Record the matching pair for your own handoff.
