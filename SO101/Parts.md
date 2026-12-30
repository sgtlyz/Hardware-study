# Buy in stages · one follower and one motor lab

Use [Parts.csv](Parts.csv) for the itemized list, quantities, unit ranges and timing. Prices are US planning figures checked against the [upstream one-follower list](https://github.com/TheRobotStudio/SO-ARM100/blob/141aea7bcac2744d92998e30268c413202a56f96/README.md#parts-for-one-follower-arm) and our [bench list](../Workshop/Parts.md). Add local quotations before purchase. No order has been placed.

| Purchase gate by teaching week | Additional USD | Running USD |
|---|---:|---:|
| Weeks 1–2 · after the no-cost introduction, shared electronics and divider materials | 28.95–38.95 | 28.95–38.95 |
| Weeks 3–4 · after print, camera, workstation and supply checks, one complete arm station | 149.94–194.94 | 178.89–233.89 |
| Weeks 8–10 · after securing supervised instrument access, independent motor experiment | 52.95–88.95 | **231.84–322.84** |
| Weeks 11–14 · reuse both stations, fixed camera borrowed, optional V2 review | 0 | **231.84–322.84** |
| Optional extension after review · V2 fabrication and assembly lot | 30–85 | **261.84–407.84** |

For the arm and V1 budget **$232–323** with a suitable borrowed camera or **$252–363** with a purchased webcam. Figures exclude tax, shipping, paid machining, new software licenses, instrument purchases and printing above the allowance. Quotes may differ considerably by region. A camera is required for the final visual demonstration. The borrowing assumption changes its cost only.

## A complete follower station

| Item | Quantity | USD subtotal | Check before paying |
|---|---:|---:|---|
| STS3215 C001, 7.4 V, 1:345 | 6 × 13.89 | 83.34 | All six identical. Five arm axes and one jaw. |
| Feetech-compatible USB bus board | 1 | 10.60 | Check connectors, logic and power path against the selected revision. |
| USB-C data cable pack | 1 | 7.00 | The upstream pack has two leads. Reuse a tested lead and subtract this line if appropriate. |
| Matched regulated supply | 1 | 10.00 | The upstream guide pairs this 7.4 V version with a 5 V supply. Confirm polarity, connector and adequate current rating with the board and servo vendor. |
| Table clamps | 2 | 5.00 | Measure desk thickness first. |
| Phillips driver set | 1 | 6.00 | Borrow #0 and #1 to save this line. |
| **Official follower subtotal** | | **121.94** | No leader or mixed leader gear ratios. |
| Printing | 1 lot | 10–30 | Estimate from sliced mass, price per gram, support and a small reprint. |
| Workholding and spares | 1 lot | 8–18 | Locator, fixed camera support, red and neutral foam cubes, matte blue tray, spare screws and leads. |
| Independent power isolation and guarding | 1 lot | 10–25 | Assumes access to shop stock. Price a properly rated DC disconnect and physical separation for this rig. |
| **Arm station subtotal** | | **149.94–194.94** | Borrow camera or add $20–40. |

Before checkout, inventory the servo packs against the [assembly instructions](https://huggingface.co/docs/lerobot/main/en/so101). Confirm six sets of horns and mounting hardware, M2 and M3 fasteners, a board-to-first-servo lead and five inter-servo links of suitable lengths. Price missing items explicitly. Do not assume a motor-only vendor includes them. Do not mix a 12 V set or supply into this plan. Keep the Feather, DRV8833 and the motor lab's supply entirely off the servo bus.

## What carries over

Use [bench stage A](../Workshop/Parts.md) without the $11.95 IMU and $1.25 QT lead. Keep the $20.95 Feather and $8–18 allowance, including three 10 kΩ divider resistors, three 10 kΩ pulls and one 4.7 kΩ load. Reuse that Feather in [stage B](../Workshop/Parts.md). Its $52.95–88.95 includes the encoder cable, bracket, driver, hardware stop, contacts, terminals and guard. The arm has its own isolation. The smart servos cannot replace this experiment.

The earlier tilt card and perfboard harness are optional additions of $13.20 and $5–18. Keeping both without a fabricated V2 brings the course to **$250.04–354.04** with a loan camera. If you already own the whole motion bench, add only the arm station and any missing camera. No PCB order, GPU, leader, second follower or cloud subscription is required.

## V2 spending decision

Use [the R0 parts ledger](../MotorBoard/Driver/Parts.csv) for quantities on one board. These four rows are **student spending allowances**, in USD per small trial lot, not live prices, minimums or a supplier quote. The CSV group is `board`. Start with one desired working assembly. Price the actual minimum lot and any unused bare boards together.

| Lot item | USD | Check in the itemized quote |
|---|---:|---|
| Two-layer bare boards | 5–15 | Actual panel count, thickness, finish and drills |
| SMD components and assembly | 15–45 | Setup, extended parts, minimum reels or attrition, assembly quantity |
| Five through-hole headers and mating harness materials | 8–20 | Housings, contacts, leads, insulation and strain relief |
| Insulated mounting and fit stock | 2–5 | Standoffs, screws, coupon |
| **Additional allowance** | **30–85** | Reuse the Feather, motor, approved bench, disconnect and guard |

With a fabricated V2 and a purchased camera the planning range is **$281.84–447.84**. Do not include the older tilt or service-harness options in this subtotal. Get a delivered quote with destination, currency, freight, tax, any local soldering fee, rework and wait time separately. A coupon can expire. If the cost exceeds the allocation, keep the checked design and V1. Do not delete V1 from the comparison to make the total fit.

## Facilities gate

Confirm a compatible printer or an outside quote, CAD access, camera loan, clampable table and supervised low-voltage bench. Michigan's [Electronics Workbench](https://www.dc.umich.edu/about-the-dc/dmc/ground-connections/fabrication-studio/fs-electronics-workbench/) lists a current-limited bench supply, DMM, scope and soldering tools. Check eligibility, training, scheduling, print charges and permitted powered projects locally. If the rig cannot be protected or the cost runs over, pause that purchase and use the offline cases.

[Course route](README.md) · [Sources and revisions](Sources.md)
