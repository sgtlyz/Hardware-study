"""Read the synthetic reach records. Standard Python 3. No hardware calls.

Use python review.py for the published comparison. Add --challenge for the
reviewer's file, or --file FILE for your own rows in the published format.
"""
import argparse
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLUMNS = "trial controller request x_mm release_ms off_ms restart_ms logged_to_ms".split()
T = 2000
HANDLE = 300
SLOT_TOL = 10
X_ERROR = 2
DEADLINE = 80
R_ERROR = 3
F_ERROR = 2


def verdict(lower, upper, limit):
    """Inclusive upper limit, with bounded measurement errors."""
    if upper <= limit:
        return "PASS"
    return "FAIL" if lower > limit else "OPEN"


def combine(statuses):
    if "FAIL" in statuses:
        return "FAIL"
    if "OPEN" in statuses or "PASS" not in statuses:
        return "OPEN"
    return "PASS"


def integer(row, field, optional=False):
    value = row[field].strip()
    if optional and not value:
        return None
    if not value.isascii() or not value.isdecimal():
        raise ValueError(f"Expected nonnegative integer in {field}")
    return int(value)


def evaluate(row):
    """Events are ordered by the logger. Clock limits affect delay, not event order."""
    if set(row) != set(COLUMNS) or None in row.values():
        raise ValueError("Malformed row")
    if not row["trial"].strip() or not row["controller"].strip():
        raise ValueError("Missing trial or controller")
    x = integer(row, "x_mm")
    end = integer(row, "logged_to_ms")
    r, f, again = [integer(row, k, True) for k in ("release_ms", "off_ms", "restart_ms")]
    if end > T:
        raise ValueError("Coverage extends beyond this exercise")
    error = abs(x - HANDLE)
    result = dict(old=int(error <= SLOT_TOL), R1="-", R2="-", R3="-")
    if row["request"] == "reach":
        if any(v is not None for v in (r, f, again)):
            raise ValueError("A sustained script has no release history")
        low, high = max(0, error-X_ERROR), error+X_ERROR
        result.update(R1=verdict(low, high, SLOT_TOL), evidence=f"error [{low},{high}] mm")
    elif row["request"] == "release":
        if r is None or r > end:
            raise ValueError("Release missing or beyond recorded coverage")
        if f is None:
            if again is not None:
                raise ValueError("Restart without a first off event")
            # No transition in the recorded prefix. Coverage is exact and inclusive.
            late = end >= r + R_ERROR + DEADLINE
            result.update(R2="FAIL" if late else "OPEN", R3="OPEN",
                          evidence=f"no off event through {end} ms")
        else:
            if not r <= f <= end or (again is not None and not f < again <= end):
                raise ValueError("Inconsistent event order or coverage")
            delta = f-r
            margin = R_ERROR + F_ERROR
            low, high = max(0, delta-margin), delta+margin
            restart = "FAIL" if again is not None else ("PASS" if end == T else "OPEN")
            note = f"restart {again} ms" if again is not None else f"quiet through {end} ms"
            result.update(R2=verdict(low, high, DEADLINE), R3=restart,
                          evidence=f"delay [{low},{high}] ms, {note}")
    else:
        raise ValueError("Unknown request")
    result["overall"] = combine([result[k] for k in ("R1", "R2", "R3")])
    return result


def read(path):
    path = Path(path)
    seen = set()
    rows = []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        records = csv.DictReader(stream)
        if records.fieldnames != COLUMNS:
            raise ValueError("Use the header from public.csv")
        for i, row in enumerate(records, 2):
            try:
                result = evaluate(row)
                key = row["controller"], row["trial"]
                if key in seen:
                    raise ValueError("Duplicate trial for this controller")
                seen.add(key)
                rows.append((row, result))
            except ValueError as error:
                raise ValueError(f"{path.name}, line {i}: {error}") from error
    if not rows:
        raise ValueError("No observations")
    return rows


def report(rows):
    print("Synthetic records. Old = nominal arrival. A dash means the clause does not apply.")
    print("Trial  Candidate   Old   R1    R2    R3    Overall   Evidence")
    for row, v in rows:
        print(f"{row['trial']:<7}{row['controller']:<12}{v['old']:<6}"
              f"{v['R1']:<6}{v['R2']:<6}{v['R3']:<6}{v['overall']:<10}{v['evidence']}")
    for controller in sorted({r["controller"] for r, _ in rows}):
        group = [(r, v) for r, v in rows if r["controller"] == controller]
        old = sum(v["old"] for _, v in group)
        print(f"\n{controller}: old arrivals {old}/{len(group)}")
        for mode in ("reach", "release"):
            outcomes = [v["overall"] for r, v in group if r["request"] == mode]
            totals = "  ".join(f"{s} {outcomes.count(s)}" for s in ("PASS", "OPEN", "FAIL"))
            print(f"  {mode:8} " + (totals if outcomes else "UNTESTED"))
    print("Only the listed runs were checked. Force and wearer intent are unobserved.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--challenge", action="store_true")
    group.add_argument("--file", type=Path)
    args = parser.parse_args()
    path = args.file or HERE / ("challenge.csv" if args.challenge else "public.csv")
    try:
        report(read(path))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
