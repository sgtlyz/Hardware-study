"""Read one synthetic archive row at a time. Python 3. No device or archive access."""
import argparse
import csv
import json
from pathlib import Path
import re

HEADER = ["case", "setup", "unit", "t0", "t25", "t50", "t75", "t100"]
TIMES = (0, 25, 50, 75, 100)
HERE = Path(__file__).resolve().parent


def intervals(row):
    """Validate the declared export. The actual camera and datum are unobservable."""
    if not isinstance(row, (list, tuple)) or len(row) != 8 or not all(
            isinstance(s, str) for s in row):
        raise ValueError("fields")
    name, setup, unit, *values = row
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,31}", name):
        raise ValueError("case")
    if setup != "A":
        raise ValueError("setup")
    if unit != "um":
        raise ValueError("unit")
    result = []
    for time, s in zip(TIMES, values):
        if s == "?":
            result.append((0, 1200))
        elif re.fullmatch(r"0|[1-9][0-9]{0,3}", s) and int(s) <= 1200:
            result.append((max(0, int(s)-10), min(1200, int(s)+10)))
        else:
            raise ValueError("t" + str(time))
    return result


def assess(row, version="v1", builder="north"):
    """Return one independent report. v2 is the amendment discussed after the trial."""
    def refusal(reason):
        name = row[0] if isinstance(row, (list, tuple)) and row else None
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,31}", name):
            name = None
        return dict(case=name, status="REJECT", reason=reason)

    if version not in ("v1", "v2"):
        return refusal("version")
    if builder not in ("north", "west"):
        return refusal("builder")
    try:
        bands = intervals(row)
    except ValueError as exc:
        return refusal(str(exc))
    low = max(a for a, _ in bands)
    high = max(b for _, b in bands)
    result = dict(case=row[0], setup="A", version=version, slots_ms=list(TIMES),
                  peak_um=[low, high])
    if low > 900:
        witnesses = [i for i, (a, _) in enumerate(bands) if a > 900]
        i = witnesses[0]
        if builder == "west" and version == "v1":
            i = max(witnesses, key=lambda k: bands[k][0])
        result.update(status="OVER", witness_ms=TIMES[i], lower_um=bands[i][0])
    elif high <= 900:
        result.update(status="WITHIN")
    else:
        result.update(status="OPEN", lead_ms=next(t for t, (_, b) in zip(TIMES, bands) if b > 900))
    return result


def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if next(reader, None) != HEADER:
            raise ValueError("header")
        rows = list(reader)
    if not rows:
        raise ValueError("empty file")
    names = [row[0] for row in rows if row]
    if len(set(names)) != len(names):
        raise ValueError("duplicate case")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--file", type=Path, help="one specified local CSV")
    source.add_argument("--row", help="one comma-separated row without the header")
    source.add_argument("--reveal", action="store_true", help="after signing lab page 4 only")
    parser.add_argument("--version", default="v1")
    parser.add_argument("--builder", default="north")
    args = parser.parse_args()
    try:
        if args.row is not None:
            rows = [next(csv.reader([args.row], strict=True))]
        else:
            rows = read_rows(args.file or HERE / ("challenge.csv" if args.reveal else "practice.csv"))
    except (csv.Error, ValueError, OSError, StopIteration) as exc:
        parser.error("Rejected input file or CSV syntax. " + str(exc))
    for row in rows:
        print(json.dumps(assess(row, args.version, args.builder), separators=(",", ":")))


if __name__ == "__main__":
    main()
