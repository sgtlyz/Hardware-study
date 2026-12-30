# A bottom-side LED turned the wrong way

The assembler's preview shows D2 on the correct face and at the correct center. Its cathode points toward the other end of the footprint. The purchasing spreadsheet still totals four machine placements. Counting parts will miss this error.

This is a **fictional six-position exercise**. The part codes, footprints, pad assignments and coordinates describe a paper example. Keep these CSV files out of the JLCPCB order. They are neither a motor board design nor supplier upload files.

## Try it without hardware

Run from the course root with Python 3.10 or later. The [checker](audit.py) uses the standard library, reads three local files and makes any deliberate mistakes in memory. It has no network, purchasing or device interface.

```sh
python MotorBoard/Release/audit.py
python MotorBoard/Release/audit.py --demo mirror
python MotorBoard/Release/audit.py --demo pins
python MotorBoard/Release/audit.py --self-test
python MotorBoard/Release/audit.py --shared
```

The first run reports six designators and four surface-mount placements. The next two runs deliberately return `HOLD` and exit with code 1. In the first copy D2 changed from 90° to 270°. In the second copy the proposed LED swaps anode and cathode on D1 even though the footprint name stays the same. The self-test accepts the baseline and checks that 16 altered copies fail for the expected reasons. Run `--help` to see all cases.

Before showing a classmate the answer, have them predict what will happen to R2. Its approved angle is 270° and its placement angle is −90°. These are the same rotation. Turning D2 from 90° to 270° changes its orientation by half a turn.

## Prepare a review copy of V2

Keep the original design, export files, supplier preview and dated substitution record intact. In a separate folder prepare three UTF-8 CSV tables using the exact filenames and headers below. Have someone else keep the approved reference if possible. Copying the same export to all three tables makes a shared mistake look convincing.

| File | Where each row comes from |
|---|---|
| [parts.csv](parts.csv) | Freeze one row per designator from the reviewed design, approved part list and package drawings. Record the expected position and rotation in the receiving assembler's convention. |
| [bom.csv](bom.csv) | Expand the candidate bill of materials (BOM) to one row per designator. Look up the actual proposed manufacturer part, supplier ID and pad assignments independently. Reconcile the non-assembly rows against the variant list. |
| [placement.csv](placement.csv) | Normalize the candidate component placement list (CPL) to one row per machine placement. Keep coordinates and rotation from that candidate, including any deliberate assembly adjustment. |

For each grouped BOM line, first check that the original quantity equals the number of distinct references. Keep a copy of that calculation. The checker cannot recover a missing quantity column after expansion.

| Field | Convention in these review tables |
|---|---|
| `revision`, `ref` | Use a single build and variant ID. Match by designator, independent of row order. Use uppercase references such as D1 or R12, ending in a digit. Preserve the original name mapping if you normalize references. |
| `fit` | `SMT` appears exactly once in the CPL. `HAND` reserves a separate manual operation. `DNP` means do not populate. Retain both HAND and DNP in the two review inventories and exclude them from the CPL. |
| `mpn`, `stock_id`, `footprint` | Use the complete manufacturer part number, a unique supplier item ID and the exact footprint identifier. Repeated uses of a stock ID must agree on model, footprint and pad functions. A proposed alternate needs review even when its package fits. |
| `pads` | List pad ID and function, separated by a vertical bar, for example `1=K` followed by `2=A`. Use consistent part functions across repeated parts. Include every numbered pad and any exposed pad. Compare against an independent package drawing. Row order within the field does not matter. |
| `side`, `x_mm`, `y_mm`, `deg` | Use `Top` or `Bottom`, millimetres and degrees. For HAND and DNP use a single hyphen in each pose field of parts.csv. Use plain decimal numbers with a leading digit, up to eight integer and nine fractional digits. No blank cells. |

Reconcile the origin, units, centroid definition, viewing direction, rotation sign and package zero angle **before** comparing. Use the same documented precision in both sets of coordinates. The checker compares the decimals exactly and reduces angles modulo 360°. It never guesses a bottom-side mirror or applies a universal rotation correction. An angle comparison can catch a sign reversal at 90° and miss one at 0°. Inspect the footprint in the actual assembly preview.

```sh
python MotorBoard/Release/audit.py --folder path/to/review-copy
```

An input error or first mismatch returns `HOLD` with code 1. Inspect the original records, correct the responsible source and regenerate the affected copies. A `MATCH` with code 0 means only that these tables agree.

## Make the wrong answer pass

The last command reverses the D2 cathode and anode assignments in **both** independent-looking records. It returns MATCH and code 0. Neither source now disagrees with the other. Put the cathode sketch on [worksheet 3](../Lab.pdf#page=3) beside the result and decide whether a release is justified. Keep the known bad record away from the supplier.

## What still needs a witness

For R0 verify the DRV8833PWR pin-one mark and PW land pattern. This 16-pin variant has no exposed pad. Recheck the package drawing before accepting a substitute. Trace both sense paths and inspect the decoupling locations. Check the external Feather V2 harness orientation, connector pitch, cable clearance and access to the hardware release. Keep plug-in modules out of the machine placement list unless that assembly operation is explicitly contracted.

Save a marked preview of every polarized component and a full-scale connector fit check. The program cannot see a reversed symbol, an incorrect pad assignment repeated in both files, a wrong value behind a part number, copper connectivity, an inaccessible plug or actual solder joints. Electrical checks, layout review and supervised physical commissioning each need their own evidence.
