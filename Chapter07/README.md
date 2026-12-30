# 07 · Materials and Physical Constraints

[Week 04](../SO101/Study.md#week-04) · [Review 2](../SO101/Reviews.md#review-2) · [Station log](../SO101/Handoff.md)

Design the part that puts the tray back. Its largest shift after five reseatings will matter again in weeks 7 and 11.

**Semester reading** · [22](Materials.pdf#page=22) · [36–39](Materials.pdf#page=36)

<details>
<summary>Optional practice with an assistant</summary>

**A fit you can measure · [Slides 32–41](Materials.pdf#page=32) · [Lab page 5](Lab.pdf#page=5)** · Pause at 39

Request a removable tray locator and a camera keep-out. Model the locator in SOLIDWORKS. Fit a full-size coupon beside the printed follower base. Measure drift after reclamping.

[Review procedure](../Workshop/motion-review/SKILL.md)

</details>

<details>
<summary>Optional motor board studio</summary>

**The plug and the housing · [Slides 42–44](Materials.pdf#page=42) · [Board worksheet 1](../MotorBoard/Lab.pdf#page=1)**

After the tray study, stop on slide 43. Try the [two configuration exercise](../MotorBoard/Fit/fit.md) in SOLIDWORKS or OpenSCAD. Ask an assistant for a design using the top view alone. Save the correction after revealing the underside. The dummy board is a fit lesson. Take fresh measurements for the driver.

</details>

## Optional full chapter

The arm clears the post at both ends of its travel. In the middle, it jams. Your first assembly for **Project 01 · Passive Arm Support** starts with that mistake. Keep the failed version long enough to explain why a quick review would have missed it.

Open [the 44-slide lecture](Materials.pdf) and [the illustrated SOLIDWORKS workshop](SolidWorks.pdf) side by side. Set aside about five to seven hours over two or three sittings if this is your first assembly. You will finish with an editable link, a three-part fit study, a drawing and a decision about what to try next.

## In the studio

| Stop in the lecture | Work at the desk |
|---|---|
| 1–6 | Mark the load paths on [lab page 1](Lab.pdf). Use workshop pages 1–4 to build Frame, Link and Post. Test the pitch relation and compare the part volumes. |
| 7–11 | Use workshop pages 5–6. Mate the parts, predict the first contact angle and try to reproduce the overlap. Compare the front and depth views in [Bench.html](Bench.html). |
| 12–13 | Use workshop page 7 and lab page 2. Find the complete interval of gaps that work for the original thickness. |
| 14–24 | Calculate bending in a separate fixture. Change the thickness configuration. Compare the mass of the part with the assumption in [Chapter 06](../Chapter06/Review.md). |
| 25–29 | Work on the two contact maps. Keep a case to yourself before you [commission a calculation](Brief.md). |
| 30–31 | Open lab page 4 and [the worked review](Review.md). Use workshop page 8 to make a drawing and a Pack and Go archive. Take two candidates to Chapter 08. |

## Parts for the first assembly

All dimensions are in mm. Each STEP describes a single nominal solid. Each DXF contains a flat outline and any bores. Select millimetres when importing DXF. The editable feature history, T3 configuration, mates and drawing are exercises in the workshop. No native SOLIDWORKS documents or macros are required to start.

| Part | 3D reference | Sketch | Thickness or depth | Expected volume (mm³) |
|---|---|---|---:|---:|
| Frame | [Frame.step](cad/Frame.step) | [Frame.dxf](cad/Frame.dxf) | 6 | 272,996.814 |
| Link T6 | [Link.step](cad/Link.step) | [Link.dxf](cad/Link.dxf) | 6 | 56,695.221 |
| Post | [Post.step](cad/Post.step) | [Post.dxf](cad/Post.dxf) | 10 | 2,010.619 |

The procedure follows SOLIDWORKS desktop 2025 help. The geometry was generated independently. Checks cover the source dimensions, STEP references, paired edges, face loops and expected volumes. Opening these files and solving the mates in SOLIDWORKS remain checks for the workstation. Record your actual version and results in [the build record](BuildRecord.md).

A licensed SOLIDWORKS desktop installation is needed for the native CAD tasks. The paper lab, interactive experiment and Python replay work offline without a paid subscription. No Simulation add-in, printer, hardware purchase or on-body test is needed. The post is a space reservation. This model omits the fasteners, pivot bearing, spring, strap, moving slider and cover. It is unsuitable as a fabrication release.

## Replay and reproducibility

Save [Bench.html](Bench.html) locally and open it in a browser. The angle changes the nominal pose. The three checks below it apply to the whole sweep and a separate bending fixture. Start with [public.csv](public.csv). Reserve [challenge.csv](challenge.csv) for the reviewer. From this directory run the following commands with Python 3. The last one creates a fresh directory for the neutral geometry.

```console
python screen.py
python screen.py --challenge
python cad/profiles.py --out my_reference_parts
```

The [screening calculation](screen.py) and [profile generator](cad/profiles.py) use the standard library. All material properties, allowances and limits are teaching assumptions. The comparison makes no claim about a commercial stock, printed part or human contact.

## SOLIDWORKS help by task

- **Workshop 2–3.** [Creating an extrude feature](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_creating_an_extrude_feature.htm), [linking dimensions with global variables](https://help.solidworks.com/2025/English/SolidWorks/sldworks/t_link_dimensions_use_global_variables.htm) and [dimensions in configurations](https://help.solidworks.com/2025/english/SolidWorks/sldworks/r_Dimensions_in_Configurations.htm).
- **Workshop 4.** [STEP import](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_reading_step_iges_acis_sw.htm), [DXF import](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_Importing_Drawings_into_Part_Documents.htm) and [displaying mass properties](https://help.solidworks.com/2025/English/SolidWorks/sldworks/t_displaying_mass_properites.htm).
- **Workshop 5–7.** [Concentric rotation](https://help.solidworks.com/2025/English/Solidworks/sldworks/t_assemblies_mates_concentric_lockingrotation.htm), [angle reference](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_reference_entity_for_angle_mates.htm), [collision detection](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_collision_detection_swassy.htm), [interference](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_detecting_interferences.htm) and [static clearance](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_Clearances_verifying_in_assemblies.htm).
- **Workshop 8.** [Drawing dimensions](https://help.solidworks.com/2025/english/SolidWorks/acadhelp/c_Dimensions_In_Drawings.htm) and [Pack and Go](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_Pack_and_Go_Ovw_WPDM.htm).

## Images and sources

- Slide 1 · [Euro hinge with adjustment screw](https://commons.wikimedia.org/wiki/File:Euro_hinge_4.jpg) by Dvortygirl, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](adjustment.jpg) at presentation resolution. Changing one screw setting can move the whole door relative to its frame.
- Slide 25 · [Manfrotto 410 geared tripod head](https://commons.wikimedia.org/wiki/File:Manfrotto_MA_410_Junior_geared_head.jpg) by Apie, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) (via Wikimedia Commons). [Included copy](head.jpg) at presentation resolution. Follow the load from the camera plate to the base. The classroom fit model covers only one joint.

[Next chapter · Trade-offs and Design Decisions](../Chapter08/README.md) · [Build the tabletop arm](../Chapter08/Build.pdf)

[Lecture source](Materials.tex) · [Workshop source](SolidWorks.tex) · [Lab source](Lab.tex) · [Reading guide](../Readings.md) · [Course map](../README.md)
