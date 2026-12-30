"""Compare three normalized course tables. Read only. Never a fabrication release."""
import argparse
import csv
import re
import sys
from copy import deepcopy
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
PART = "fit mpn stock_id footprint pads".split()
POSE = "side x_mm y_mm deg".split()
HEADERS = {
    "parts": ["revision", "ref", *PART, *POSE],
    "bom": ["revision", "ref", *PART],
    "placement": ["revision", "ref", "footprint", *POSE],
}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def read(folder):
    tables = {}
    for name, fields in HEADERS.items():
        path = folder / (name + ".csv")
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, strict=True)
            need(next(reader, None) == fields, f"{path.name} expected {','.join(fields)}")
            tables[name] = []
            for line, row in enumerate(reader, 2):
                need(len(row) == len(fields), f"{path.name} row {line} has the wrong width")
                tables[name].append(dict(zip(fields, row)))
    return tables


def pin_map(value, label):
    pins = {}
    for item in value.split("|"):
        number, sep, function = item.partition("=")
        need(sep and re.fullmatch(r"[A-Za-z0-9_+-]+", number)
             and function.strip() == function and function and "=" not in function,
             f"{label} malformed pad assignment {item!r}")
        need(number not in pins, f"{label} duplicate pad {number}")
        pins[number] = function
    return pins


def normalize(name, rows):
    index = {}
    stock = {}
    for line, source in enumerate(rows, 2):
        row = source.copy()
        ref = row["ref"]
        label = f"{name}.csv row {line} {ref}"
        need(all(v.strip() == v and v and v.isprintable() for v in row.values()),
             f"{label} empty field, outer whitespace or control character")
        need(re.fullmatch(r"[A-Z][A-Z0-9_]*[0-9]", ref), f"{label} invalid designator")
        need(ref not in index, f"{label} duplicate designator")
        if name != "placement":
            need(row["fit"] in ("SMT", "HAND", "DNP"), f"{label} unknown fit")
            row["pads"] = pin_map(row["pads"], label)
            key = row["stock_id"]
            identity = (row["mpn"], row["footprint"], row["pads"])
            need(stock.setdefault(key, identity) == identity, f"{label} conflicting stock_id {key}")
        if name != "bom":
            if row.get("fit", "SMT") == "SMT":
                need(row["side"] in ("Top", "Bottom"), f"{label} invalid side")
                for field in ("x_mm", "y_mm", "deg"):
                    value = row[field]
                    need(re.fullmatch(r"[+-]?[0-9]{1,8}(?:\.[0-9]{1,9})?", value),
                         f"{label} invalid decimal for {field}")
                    row[field] = Decimal(value)
                row["deg"] = (row["deg"] % 360 + 360) % 360
            else:
                need(all(row[k] == "-" for k in POSE), f"{label} unexpected HAND or DNP pose")
        index[ref] = row
    return index


def compare(expected, actual, fields, name):
    for ref in sorted(expected.keys() - actual.keys()):
        raise ValueError(f"{name} missing {ref}")
    for ref in sorted(actual.keys() - expected.keys()):
        raise ValueError(f"{name} unexpected {ref}")
    for ref in sorted(expected):
        for key in fields:
            a, b = expected[ref][key], actual[ref][key]
            need(a == b, f"{name} {ref} {key} expected {a}, got {b}")


def audit(tables):
    parts, bom, cpl = [normalize(name, tables[name]) for name in ("parts", "bom", "placement")]
    need(parts, "empty reference list")
    revisions = {r["revision"] for r in parts.values()}
    need(len(revisions) == 1, "mixed revisions in parts.csv")
    smt = {ref: r for ref, r in parts.items() if r["fit"] == "SMT"}
    need(smt, "reference has no SMT placements to audit")
    compare(parts, bom, ["revision", *PART], "BOM")
    compare(smt, cpl, ["revision", "footprint", *POSE], "CPL")
    return f"{next(iter(revisions))} / {len(parts)} designators / {len(smt)} SMT placements"


# Each case changes one record in memory. The last entry is the expected diagnostic.
CASES = {
    "missing": ("placement", "R1", "remove", "CPL missing R1"),
    "duplicate": ("placement", "R1", "copy", "duplicate designator"),
    "duplicate-bom": ("bom", "R2", "copy", "duplicate designator"),
    "quarter-turn": ("placement", "D1", {"deg": "90"}, "D1 deg"),
    "mirror": ("placement", "D2", {"deg": "270"}, "D2 deg"),
    "side": ("placement", "D2", {"side": "Top"}, "D2 side"),
    "origin": ("placement", "R2", {"x_mm": "20.99"}, "R2 x_mm"),
    "dnp": ("placement", "R2", {"ref": "R3"}, "unexpected R3"),
    "hand": ("placement", "D1", {"ref": "J1"}, "unexpected J1"),
    "substitute": ("bom", "D1", {"mpn": "DEMO-LED-Z"}, "D1 mpn"),
    "footprint": ("bom", "D2", {"footprint": "LED-B"}, "D2 footprint"),
    "pins": ("bom", "D1", {"pads": "1=A|2=K"}, "D1 pads"),
    "connector": ("bom", "J1", {"pads": "1=GND|2=3V3|3=ENC_B|4=ENC_A"}, "J1 pads"),
    "stock": ("bom", "D2", {"stock_id": "DEMO-501"}, "conflicting stock_id"),
    "wrong-revision": ("placement", "D1", {"revision": "PAPER-B"}, "D1 revision"),
    "invalid": ("placement", "D1", {"x_mm": "NaN"}, "invalid decimal"),
}


def broken(tables, case):
    copy = deepcopy(tables)
    name, ref, change, _ = CASES[case]
    rows = copy[name]
    row = next((r for r in rows if r["ref"] == ref), None)
    need(row is not None, f"restore the teaching files for this exercise (missing {ref})")
    if change == "remove":
        rows.remove(row)
    elif change == "copy":
        rows.append(row.copy())
    elif case in ("hand", "dnp"):
        rows.append({**row, **change})
    else:
        row.update(change)
    return copy


def common_error(tables):
    trial = deepcopy(tables)
    for name in ("parts", "bom"):
        for row in trial[name]:
            if row["ref"] == "D2":
                row["pads"] = "1=A|2=K"
    return trial


def self_test(tables):
    print("BASE", audit(tables))
    for case, (_, _, _, diagnostic) in CASES.items():
        try:
            audit(broken(tables, case))
        except ValueError as exc:
            need(diagnostic in str(exc), f"wrong reason for {case} ({exc})")
        else:
            raise ValueError(f"missed change in {case}")
    need(audit(common_error(tables)) == audit(tables), "Unexpected shared-error result")
    print("BLIND SPOT / both D2 pad maps are reversed, yet the records agree")
    print(f"PASS / {len(CASES)} altered copies rejected for the expected reasons")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--folder", type=Path, help="folder with all three normalized CSV files")
    options.add_argument("--demo", choices=CASES, help="corrupt a copy of the teaching data")
    options.add_argument("--shared", action="store_true", help="flip both D2 pin maps together")
    options.add_argument("--self-test", action="store_true", help="run all teaching cases")
    args = parser.parse_args()
    try:
        tables = read(args.folder or HERE)
        if args.self_test:
            self_test(tables)
        else:
            if args.shared:
                audit(tables)
                tables = common_error(tables)
                print("BLIND SPOT / D2 pins reversed in both records")
            if args.demo:
                audit(tables)
                tables = broken(tables, args.demo)
            print("MATCH /", audit(tables), "/ table agreement only")
        return 0
    except (OSError, ValueError, csv.Error) as exc:
        print("HOLD /", exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
