"""Independent replay of the Studio I teaching record. Read-only, standard library."""
import argparse
import csv
from math import cos, isfinite, pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUPPLY = 3.30
LIMIT = 0.0002  # degrees. Only file rounding plus the stated ideal model.
CANDIDATES = (8, 42)


def decode(voltage):
    """Recover the sensor position for the stated 100 kOhm track and load."""
    if not (0 <= voltage <= SUPPLY):
        raise ValueError("Voltage outside the teaching model.")
    y = voltage / SUPPLY
    return 180 * (2*y) / (1-y+sqrt((1-y)**2+4*y*y))


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def predict(freq, ms):
    return 90 + 2*cos(2*pi*freq*ms/1000)


def assess(records):
    """Keep controls separate from the trial. Refuse to infer an absent calibration."""
    if [r["kind"] for r in records[:2]] != ["reference45", "check70"]:
        raise ValueError("Repeat. Both reference and independent check are required.")
    offset = decode(float(records[0]["voltage_V"])) - 45
    check = decode(float(records[1]["voltage_V"])) - offset
    if abs(check-70) > LIMIT:
        raise ValueError("Repeat. The independent check failed.")
    series = []
    for row in records[2:]:
        if row["kind"] != "motion":
            raise ValueError("Unexpected record type.")
        t, v = float(row["time_ms"]), float(row["voltage_V"])
        if not isfinite(t) or t < 0:
            raise ValueError("Invalid timestamp.")
        series.append((t, v, decode(v)-offset))
    if not series or len({t for t, _, _ in series}) != len(series):
        raise ValueError("Need distinct motion samples.")
    peak = {f: max(abs(q-predict(f,t)) for t, _, q in series) for f in CANDIDATES}
    return offset, check, series, peak


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reveal", action="store_true", help="Include the independent 10 ms reading.")
    args = parser.parse_args()
    rows = read("fixture.csv")
    if args.reveal:
        rows += read("extra.csv")
    try:
        offset, check, series, peak = assess(rows)
    except (KeyError, ValueError) as error:
        parser.error(str(error))
    print("Synthetic trial. Equal track and load. Assume a fixed offset and settled readings.")
    print(f"Offset {offset:.6f} deg. Independent check {check:.6f} deg.")
    print("Time (ms)   raw (V)    angle (deg)    residual at 8 Hz    residual at 42 Hz")
    for t, v, q in series:
        print(f"{t:9g}   {v:.6f}   {q:12.6f}    {q-predict(8,t):16.6f}    {q-predict(42,t):17.6f}")
    keep = [f for f in CANDIDATES if peak[f] <= LIMIT]
    print("Candidates consistent with this record (Hz)", keep)
    print("The decision applies only to these two models. No wearer intent is inferred.")


if __name__ == "__main__":
    main()
