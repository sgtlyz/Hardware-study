"""Four-coin arm. Time in seconds, angular quantities in radians, internal units SI."""
import argparse
import csv
import math
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
G = 9.81
MARK = math.asin(3.5 / 100)
X = {"B": 75.0, "C": 112.5, "H": 150.0}
HEADER = "source,setup,trial,point,r_mm,fps,release_lo,release_hi,event,frame_lo,frame_hi".split(",")


class Model(NamedTuple):
    k_mm: float
    static_mm: float
    sliding_mm: float
    j0_mm2: float


MODELS = {"P": Model(30, 3, 2, 12000), "Q": Model(26, 3, 1, 6000)}


def settings(point, r, model):
    if point not in X or not 20 <= r <= 80:
        raise ValueError("Expected B, C or H, rear radius 20 to 80 mm")
    k, f, c, j0 = model
    if not all(map(math.isfinite, model)) or not 0 <= c <= f or j0 < 0:
        raise ValueError("Use finite values with 0 <= c <= f and J0 >= 0")
    x = X[point]
    # d is the signed gravity arm for DOWN, opposite Chapter 09's z-K.
    return (k + x - 3*r)*1e-3, (j0 + x*x + 3*r*r)*1e-6, f*1e-3, c*1e-3


def prediction(point, r, model, angle=MARK, panels=64):
    """First downward crossing. Free motion from level, no push, no stop, dry friction."""
    if not 0 < angle <= math.pi/2 or not isinstance(panels, int) or panels < 2 or panels % 2:
        raise ValueError("Angle in (0, pi/2], even positive Simpson panel count")
    d, j, f, c = settings(point, r, model)
    motion = "hold" if abs(d) <= f else ("up" if d < 0 else "down")
    out = dict(d=d, j=j, motion=motion, t=None, speed=None, approx=None)
    if motion != "down":
        return out
    # Above the first turning angle the free-descent expression is invalid.
    # An exact zero at the target needs a separate turning-point treatment.
    q = d*math.sin(angle) - c*angle
    if q <= 0:
        raise ValueError("Requested angle reaches or exceeds the turning point")
    out["speed"] = math.sqrt(2*G*q/j)
    out["approx"] = math.sqrt(2*angle*j/(G*(d-c)))
    # s = angle*u^2 removes the 1/sqrt(s) singularity at the release.
    def height(u):
        s = angle*u*u
        sinc = math.sin(s)/s if s else 1.
        return math.sqrt(2*angle*j/(G*(d*sinc-c)))
    total = height(0) + height(1)
    total += sum((4 if i % 2 else 2)*height(i/panels) for i in range(1, panels))
    out["t"] = total/(3*panels)
    return out


def budget(point, r, model, angle=MARK, mass_g=2.5, recovery=0.):
    """Joules. Fraction of arrival kinetic energy stored and returned on the lift."""
    if not math.isfinite(mass_g) or mass_g <= 0 or not 0 <= recovery <= 1:
        raise ValueError("Positive coin mass and a recovery fraction in [0, 1] required")
    p = prediction(point, r, model, angle)
    if p["t"] is None:
        raise ValueError("No free descent to the line")
    m = mass_g/1000
    drop = m*G*p["d"]*math.sin(angle)
    drag = m*G*model.sliding_mm*1e-3*angle
    arrival = .5*m*p["j"]*p["speed"]**2
    return dict(drop=drop, drag_each_way=drag, arrival=arrival,
                catch_loss=(1-recovery)*arrival, lift=drop+drag,
                recovered=recovery*arrival, fresh=drop+drag-recovery*arrival)


def read(path):
    """Reject partial intervals, invented frame boundaries and duplicate trials."""
    result = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh, strict=True)
        if reader.fieldnames != HEADER:
            raise ValueError("Expected " + ",".join(HEADER))
        for row in reader:
            try:
                if None in row or None in row.values():
                    raise ValueError("Column count")
                source, setup, trial, pt, r, rate, a, b, event, lo, hi = (row[k] for k in HEADER)
                key = source, setup, trial
                if (key in result or source not in ("synthetic", "observed") or
                        not setup.strip() or not trial.strip()):
                    raise ValueError("Source, setup or trial identity")
                r, rate = float(r), float(rate)
                settings(pt, r, MODELS["P"])
                if not math.isfinite(rate) or rate <= 0:
                    raise ValueError("Frame rate")
                a, b = int(a), int(b)
                if not 0 <= a <= b:
                    raise ValueError("Release bracket")
                if event == "hit" and b <= int(lo) <= int(hi):
                    window = ((int(lo)-b)/rate, (int(hi)-a)/rate)
                elif event == "clear" and not lo and int(hi) > b:
                    window = ((int(hi)-b)/rate, math.inf)
                elif event == "missing" and not lo and not hi:
                    window = None
                else:
                    raise ValueError("Event fields")
                result[key] = (pt, r, event, window)
            except ValueError as e:
                raise ValueError(f"Line {reader.line_num}: {e}") from e
    if not result:
        raise ValueError("No trial records")
    return result


def verdict(t, event, window):
    if event == "missing":
        return "OPEN"
    if event == "clear":
        return "FAIL" if t is not None and t <= window[0] else "NOT EXCLUDED"
    if event == "hit":
        return "INSIDE" if t is not None and window[0] <= t <= window[1] else "FAIL"
    raise ValueError("Unknown event")


def replay(records):
    for key, (pt, r, event, w) in records.items():
        limits = "open" if w is None else (
            f">{w[0]:.5f} s" if event == "clear" else f"[{w[0]:.5f}, {w[1]:.5f}] s")
        print(*key, f"{pt}{r:g}", event, limits)
        for name, model in MODELS.items():
            p = prediction(pt, r, model)
            t = p["t"]
            answer = p["motion"] if t is None else f"{t:.5f} s"
            print(" ", name, answer, verdict(t, event, w))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--file", type=Path, help="A completed frame record")
    choice.add_argument("--reveal", action="store_true", help="Open the reserved record")
    parser.add_argument("--recovery", type=float, default=0., help="Fraction of arrival energy reused")
    parser.add_argument("--mass-g", type=float, default=2.5, help="Mass of one coin in grams")
    args = parser.parse_args()
    try:
        data = read(args.file or HERE/("challenge.csv" if args.reveal else "public.csv"))
        costs = budget("B", 30, MODELS["P"], mass_g=args.mass_g, recovery=args.recovery)
        replay(data)
        print("Illustration P, B30, microjoules. No loss beyond sliding and capture.")
        print(" ".join(f"{key}={value*1e6:.4f}" for key, value in costs.items()))
        wide = prediction("B", 30, MODELS["P"], math.pi/2)
        print(f"Virtual 90 degrees, B30, P: {wide['t']:.5f} s vs constant {wide['approx']:.5f} s")
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
