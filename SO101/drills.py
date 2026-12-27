"""Recompute the robotics lecture examples. Standard library, offline, no devices.

From the course root run python SO101/drills.py --help.
All inputs are mathematical examples. No output is a calibrated motor target.
"""
import argparse
import csv
from math import cos, sin, radians, dist, isfinite, sqrt, degrees, hypot
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
m = runpy.run_path(str(HERE / "model.py"))
camera = runpy.run_path(str(HERE / "scene.py"))
speed = runpy.run_path(str(HERE.parent / "Workshop" / "review.py"))
CPR = 12 * 100.37


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def cross(a, b):
    return [a[i-2]*b[i-1] - a[i-1]*b[i-2] for i in range(3)]


def apply(columns, v):
    return [sum(x*y for x, y in zip(row, v)) for row in zip(*columns)]


def forward(q, offset=(0., 0., 0.)):
    """Compose frames base first, independently of model.py's tip-first position."""
    if len(q) != 5 or not all(lo <= x <= hi for (lo, hi), x in zip(m['bounds'], q)):
        raise ValueError("Expected five model angles within the URDF limits")
    axes = [[1., 0., 0.], [0., 1., 0.], [0., 0., 1.]]
    origin, pivots = [0., 0., 0.], []
    for (shift, (r, p, y)), angle in zip(m["chain"], list(q) + [0.]):
        origin = add(origin, apply(axes, shift))
        # Rotate the local x,y basis of a right-handed frame about its own z.
        for axis, a in [(2, y), (1, p), (0, r), (2, angle)]:
            i, j = (axis + 1) % 3, (axis + 2) % 3
            v, w = axes[i], axes[j]
            axes[i] = [cos(a)*x + sin(a)*z for x, z in zip(v, w)]
            axes[j] = [-sin(a)*x + cos(a)*z for x, z in zip(v, w)]
        pivots.append((origin, axes[2]))
    point = add(origin, apply(axes, offset))
    return point, [cross(z, sub(point, o)) for o, z in pivots[:5]]


def check_columns(q, h=1e-5):
    point, cols = forward(q)
    assert dist(point, m["position"](q)) < 1e-10
    errors = []
    for i, (lo, hi) in enumerate(m["bounds"]):
        a, b = list(q), list(q)
        if q[i]-h >= lo:
            a[i] -= h
        if q[i]+h <= hi:
            b[i] += h
        estimate = [v/(b[i]-a[i]) for v in sub(m["position"](b), m["position"](a))]
        errors.append(dist(estimate, cols[i]))
    return point, cols, errors


def compare(target, seed, offset_mm):
    print("09 / 12 / 13   Model only. Positions in mm, Jacobian columns in mm/rad.")
    solutions = []
    for start in ([0.]*5, list(map(radians, seed))):
        q = m["solve"]([x/1000 for x in target], start)
        pt, columns, errs = check_columns(q)
        mark, _ = forward(q, [x/1000 for x in offset_mm])
        mm = lambda v: [round(1000*x, 4) for x in v]
        solutions.append((pt, mark, q))
        print("  point", mm(pt), "offset point", mm(mark), "roll (deg)", round(degrees(q[-1]), 3))
        print("  column check, worst disagreement (mm/rad)", "%.3g" % (1000 * max(errs)))
        for name, col in zip(m["JOINTS"], columns):
            print("   ", name, mm(col))
        assert dist(mm(pt), target) < .501 and max(errs) < 1e-5
    for i, label in enumerate(("frame origins", "offset points")):
        print(" ", label, "separation (mm)", round(1000*dist(solutions[0][i], solutions[1][i]), 4))
    return solutions


def motor(gain):
    """Independent implementation of the synthetic first-order plant for this one plan."""
    if not .1 <= gain <= .5:
        raise ValueError("Keep the second toy gain between 0.10 and 0.50")
    duty, exact_count, count, integral, velocity = 90, 0., 0, 0., 0.
    rows = [[0, 0, 90, 35, "RUN"]]
    for k in range(1, 51):
        velocity += .30 * ((.39 if k <= 20 else gain)*duty - velocity)
        exact_count += velocity*.04*CPR/60
        prev, count = count, int(exact_count+.5)
        measured = 60*(count-prev)/(.04*CPR)
        error = 35 - measured
        proposed = integral + 4*.04*error
        candidate = 90 + error + proposed
        if not (candidate > 140 and error > 0 or candidate < 0 and error < 0):
            integral = proposed
        duty = int(max(0, min(140, 90 + error + integral)) + .5)
        rows.append([k*40000, count, duty if k < 50 else 0, 35, "RUN" if k < 50 else "DONE"])
    return rows


def drive(second_gain):
    path = HERE.parent / "Workshop" / "synthetic.csv"
    with path.open(encoding="utf8", newline="") as f:
        data = list(csv.reader(f))[1:]
    assert data == [list(map(str, r)) for r in motor(.32)]
    print("15 / 17 / 18 / 19   Synthetic, no actuation. All baseline rows match.")
    print("  end us   new ticks   rpm   next duty")
    for a, b in zip(data[:4], data[1:5]):
        dn = int(b[1]) - int(a[1])
        print("  %6s       %2d     %5.2f    %3s" % (b[0], dn, 60*dn/(CPR*.04), b[2]))
    scores = []
    for gain in [.32, second_gain]:
        rows = motor(gain)
        errors = [abs(60*(b[1]-a[1])/(CPR*.04)-35) for a, b in zip(rows, rows[1:]) if a[0] >= 1500000]
        result = round(sum(errors)/len(errors), 3)
        scores.append(result)
        print("  slope", gain, "final MAE (rpm)", result, "over", len(errors), "intervals")
    assert scores[0] == speed["speed"](path)["final_mae_rpm"]
    if second_gain == .28:
        assert scores == [1.582, 3.139]


def window(nred):
    """Give one small B window an exact number of red votes, using the real sampler."""
    if not 0 <= nred <= 169:
        raise ValueError("Choose 0 through 169 red pixels")
    def pixel(i, j):
        if 194 <= i <= 206 and 144 <= j <= 156:
            return (220, 40, 30) if (j-144)*13 + i-194 < nred else (240, 240, 240)
        if j < 80 or j > 220:
            return (0, 180, 0)
        return (0, 0, 225) if i > 245 else (240, 240, 240)
    windows = camera["sample"](400, 300, pixel)
    before = camera["inspect"](windows)
    windows["nw"] = "unknown"
    after = camera["inspect"](windows)
    assert before == ("B" if nred >= 136 else "HOLD") and after == "HOLD"
    print("25   B votes", nred, "of 169 / finding", before, "/ covered corner", after)


def pencil():
    print("06   Reactions (N), A then B")
    for e, b in [(40, 20), (20, 20), (40, 40)]:
        pair = (-3*e/b, 3*(1+e/b))
        assert sum(pair) == 3 and pair[1]*b == 3*(b+e)
        print("  overhang", e, "span", b, pair)
    print("09   2R exact displacements (mm)")
    for a in [radians(90), 0.]:
        dx = 120*(cos(.01)-1) + 80*(cos(a-.01)-cos(a))
        dy = 120*sin(.01) + 80*(sin(a-.01)-sin(a))
        print(" ", round(dx, 5), round(dy, 5))
    print("10   40 g moment and inertia (SI)")
    for x, y in [(.10, 0), (.20, 0), (.10, .10)]:
        print(" ", round(.04*9.81*x, 6), round(.04*hypot(x,y)**2, 6))
    pred = [1 + .01*200 + sign*.5 for sign in (1, -1)]
    assert pred == [3.5, 2.5]
    print("11   Withheld signed residuals", [round(x-y, 2) for x, y in zip([4.1, 1.9], pred)])
    K = 9/(9+3)
    print("12   Predicted position and variance with uncertain speed", 42+4*K+.08*20, (1-K)*9+.08**2*25)
    print("22   Half-span (mm), time span (s)", 10*sqrt(2), 59/30)
    print("27   P(at least 5/6) under iid p=0.8", round(6*.8**5*.2+.8**6, 6))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", choices=["all", "arm", "motor", "vision", "paper"], default="all", nargs="?")
    parser.add_argument("--xyz-mm", nargs=3, type=float, default=[280,50,120])
    parser.add_argument("--deg", nargs=5, type=float, default=[10,-20,10,5,80], help="second model seed")
    parser.add_argument("--offset-mm", nargs=3, type=float, default=[20,0,0], help="mark in gripper frame")
    parser.add_argument("--gain", type=float, default=.28, help="second toy plant slope")
    parser.add_argument("--red", type=int, default=135, help="synthetic red votes in B")
    args = parser.parse_args()
    try:
        if args.topic in ("all", "paper"):
            pencil()
        if args.topic in ("all", "arm"):
            if not all(map(isfinite, args.xyz_mm + args.deg + args.offset_mm)):
                raise ValueError("Expected finite coordinates")
            compare(args.xyz_mm, args.deg, args.offset_mm)
        if args.topic in ("all", "motor"):
            drive(args.gain)
        if args.topic in ("all", "vision"):
            window(args.red)
            if args.topic == "all":
                window(136)
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
