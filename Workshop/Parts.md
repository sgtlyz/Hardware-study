# Feasibility and purchasing gates

**Buying for the single-arm course?** Use [the combined list](../SO101/Parts.md). These prices cover the earlier tilt and speed bench alone. Its B items remain required. The IMU, QT cable and C harness are optional for the SO-101 project. Do not add both totals.

Prices in US dollars are planning figures for one rig. Board figures are catalog snapshots. The ranges are allowances for one-off purchases, spare material and local variation. Verify the exact board revision, availability and cart total before ordering. A listing is no promise of stock.

| Stage | Quantity and specification | USD | Basis |
|---|---|---:|---|
| A | 1 [ESP32 Feather V2 with headers, 5900](https://www.adafruit.com/product/5900) | 20.95 | [US catalog](https://www.digikey.com/en/products/detail/adafruit-industries-llc/5900/22596421) |
| A | 1 [LSM6DSOX breakout, 4438](https://www.adafruit.com/product/4438) | 11.95 | Catalog |
| A | 1 [200 mm STEMMA QT cable, 4401](https://www.adafruit.com/product/4401) | 1.25 | Catalog |
| A | USB-C data cable, breadboard, jumpers, 10 kΩ × 6 and 4.7 kΩ × 1 (1%), card, tape, fasteners, angle scale and fit stock | 8–18 | Allowance assuming some reused material |
| B | 1 [100.37:1 LP 6 V motor, 5113](https://www.pololu.com/product/5113) with side encoder, 1 [six-wire cable, 4762](https://www.pololu.com/product/4762), 1 [extended bracket pair, 1089](https://www.pololu.com/product/1089) | 25–40 + 2–5 + 5–8 | Allowances. Confirm side exit and fastener clearance. Cable sold separately. |
| B | 1 [Adafruit DRV8833, 3297](https://www.adafruit.com/product/3297) | 5.95 | Catalog. Requires assembly. |
| B | 1 maintained DC master disconnect, 1 momentary normally open two-pole hold switch, 1 normally open start button, terminal strip, insulated wire, strain relief, solder, rigid base and fixed transparent cover | 15–30 | Allowance with shop offcuts. Rate master for DC switching above supply limits. Use low-level contacts for logic. |
| C | Keyed four-way plug and socket with mating pigtails, perfboard, insulated standoffs, labels and revised cradle | 5–18 | Allowance. Use pre-crimped leads where possible. |

| Purchase gate | Additional | Cumulative |
|---|---:|---:|
| A · after the opening exercises | 42.15–52.15 | 42.15–52.15 |
| B · after a successful fit and facility check | 52.95–88.95 | 95.10–141.10 |
| C · after count and release checks | 5–18 | 100.10–159.10 |

Set aside about **$100–160 in materials**, before tax and shipping. Instrument purchases, a new CAD license, paid machining, reorders and a fabricated PCB are excluded from this legacy estimate. The separate [V2 allowance](../SO101/Parts.md) covers the motor board exercise. If consumables or a proper guard exceed the allowance, reprice the project. Reuse hardware across sessions. Stage A needs no encoder or separate absolute angle sensor. The protractor provides an independent reference. The motor encoder measures another shaft.

## Check the room before buying stage B

Arrange an approved low-voltage bench with a technician or experienced supervisor, regulated current-limited supply, multimeter, two-channel oscilloscope, solder station with extraction, clamps and guard material. Bring a computer and camera capable of resolving a shaft mark. If access fails, continue with A and the host replay. Leave powered acceptance open.

At Michigan, [Fabrication Underground](https://www.dc.umich.edu/about-the-dc/dmc/ground-connections/fabrication-studio/) lists an [electronics bench](https://www.dc.umich.edu/about-the-dc/dmc/ground-connections/fabrication-studio/fs-electronics-workbench/) with a supply, meter, scope and soldering equipment. Confirm training, open hours, actual availability, project permission and material charges. A full-scale cut coupon can substitute for a printed fit check. Use an entitled SOLIDWORKS installation for the CAD exercise or record your equivalent constraints in another parametric tool.

## Verify the exact hardware

- Match the [Feather V2 pinout and board photographs](https://learn.adafruit.com/adafruit-esp32-feather-v2/pinouts). The bare-header 5400 requires soldering. Other ESP32 boards need new pin and startup checks. Use the board's QT connector. Its switched rail is enabled by the Arduino board support.
- Check the [IMU examples](https://learn.adafruit.com/lsm6dsox-and-ism330dhc-6-dof-imu/arduino) and [Arduino-ESP32 LEDC API](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/ledc.html). The drive sketch uses pin-based calls in the 3.x core.
- Read the [encoder diagram and color table](https://www.pololu.com/product/5113) and [motor ratings](https://www.pololu.com/product/5113/specs). At 6 V the quoted unloaded speed is 130 rpm and the unloaded current is 40 mA. The extrapolated stall current is 360 mA. Those values do not predict performance at the lower lab voltage. Never force a stall.
- Check [Adafruit's sleep, fault and current sense circuit](https://learn.adafruit.com/adafruit-drv8833-dc-stepper-motor-driver-breakout-board/pinouts) against the [TI data sheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf). Stock 0.2 Ω sensing sets roughly 1 A, above this motor's stall current. Leave the sense resistors intact. The supply limit is a second constraint on input current and cannot establish safe winding current. Review local bypass and bulk capacitance with the supervisor for the actual leads. Use short leads and inspect the supply rail before longer runs.
- Use the linked manufacturers' photos to identify the actual boards and plug orientation. The earlier classroom photographs show related devices. Use part numbers and continuity to resolve ambiguity.

[Build guide](Guide.pdf) · [Workshop](README.md)

Use the [KiCad 9 getting started guide](https://docs.kicad.org/9.0/en/getting_started_in_kicad/getting_started_in_kicad.html) for schematic capture, footprint assignment, ERC and board checks.

The [custom driver](../MotorBoard/Driver/README.md) uses KiCad 10. Keep a separate project for the earlier four-wire exercise.
