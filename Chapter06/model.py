"""Static bench model. Positive P holds counterclockwise, Q holds outward."""
import argparse
import csv
import math
from pathlib import Path

L, B, AX, AY, K, KR, LIMIT = .300, .150, .150, .200, 50., 200., .015
FIELDS = ["case", "angle_deg", "weight_N", "mode", "offset_mm", "rest_mm"]


def solve(angle, weight, mode="held", offset=0., rest=80.):
    """Paired fixture tests. Input angles in degrees, lengths in mm and weight in N."""
    if not all(math.isfinite(x) for x in (angle, weight, rest)):
        raise ValueError("Expected finite inputs")
    if not (0 <= angle <= 90 and 0 <= weight <= 10 and 0 <= rest <= 300):
        raise ValueError("Outside the teaching range")
    if mode == "held":
        if offset is None or not -15 < offset < 15:
            raise ValueError("Use an interior offset for a prescribed test")
    elif mode != "free" or offset is not None:
        raise ValueError("A free test has no prescribed offset")
    a = math.radians(angle)
    c, u = math.cos(a), math.sin(a)
    dx, dy = AX - B*c, AY - B*u
    d = math.hypot(dx, dy)
    stretch = max(0., d - rest/1000)
    tension = K*stretch
    arm = B*(c*dy - u*dx)/d
    tau = arm*tension
    inward = weight*u
    if mode == "held":
        s = offset/1000
        q, normal, state = inward + KR*s, 0., "held"
    else:
        s = max(-LIMIT, -inward/KR)
        q, normal = 0., max(0., inward - KR*LIMIT)
        state = "lower stop" if normal > 1e-10 else (
            "touching" if abs(s + LIMIT) < 1e-12 else "free")
    # The rigid arm always stays at L. Do not move its endpoint to fit a request.
    possible = mode == "free" or offset == 0
    pg = weight*c if possible else None
    pc = weight*c - tau/(L+s)
    return dict(d=d, arm=arm, T=tension, tau=tau, U=.5*K*stretch**2,
                s=s, Q=q, N=normal, state=state, PG=pg, PC=pc,
                reduction=(pg-pc if possible and s == 0 else None))


def read(path):
    cases = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError("Expected columns " + ", ".join(FIELDS))
        for row in reader:
            key = row["case"]
            if not key.strip() or key in cases or None in row or None in row.values():
                raise ValueError(f"Malformed or duplicate case on line {reader.line_num}")
            s = row["offset_mm"]
            cases[key] = solve(float(row["angle_deg"]), float(row["weight_N"]),
                               row["mode"], float(s) if s else None,
                               float(row["rest_mm"]))
    if not cases:
        raise ValueError("No cases")
    return cases


def show(cases):
    def fmt(x):
        if x is None:
            return "   --"
        return f"{(0 if abs(x)<.0005 else x):5.3f}"
    print("G stays at s = 0. C offsets are in mm. Forces in N, torque in N m.")
    for key, r in cases.items():
        pg = "blocked" if r["PG"] is None else fmt(r["PG"])
        print(f"{key:10} G P={pg:>7}  C P={fmt(r['PC'])}  Q={fmt(r['Q'])}  "
              f"s={1000*r['s']:6.2f}  stop={fmt(r['N'])}  {r['state']}")
        print(f"           d={1000*r['d']:.2f} mm  T={fmt(r['T'])}  "
              f"arm={1000*r['arm']:.2f} mm  torque={fmt(r['tau'])}  "
              f"U={fmt(r['U'])} J  same-point reduction={fmt(r['reduction'])}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--challenge", action="store_true")
    group.add_argument("--file", type=Path)
    options = parser.parse_args()
    path = options.file or Path(__file__).with_name(
        "challenge.csv" if options.challenge else "public.csv")
    try:
        show(read(path))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
