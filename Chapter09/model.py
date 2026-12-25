"""Review Chapter 08 releases in mm. Keep C separate until predictions are written."""
import argparse
import csv
import math
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
prior = runpy.run_path(str(HERE.parent / "Chapter08" / "review.py"))
read, X = prior["read"], prior["X"]
GRID = range(20, 81, 5)


def check(k, f):
    if not math.isfinite(k) or not math.isfinite(f) or f < 0:
        raise ValueError("Use finite lengths and a nonnegative threshold")


def predict(z, k, f):
    check(k, f)
    return "D" if z < k - f else "U" if z > k + f else "hold"


def summarize(data, stations):
    """Keep the visit strings. Only unanimous settings supply a strict inequality."""
    split = {}
    for (p, r, visit), seq in data.items():
        if p in stations:
            split.setdefault((p, r), {})[visit] = seq
    rows = []
    for (p, r), visits in sorted(split.items()):
        letters = set("".join(visits.values()))
        if letters in ({"D"}, {"U"}):
            status = next(iter(letters))
        elif {"DDD", "UUU"} <= set(visits.values()):
            status = "DISPUTED"
        else:
            status = "UNRESOLVED"
        rows.append((p, r, 3*r-X[p], visits, status))
    return rows


def bounds(rows, f):
    """Open interval conditional on f. Report conflicts without dropping visits."""
    check(0, f)
    lo = max((z + f for _, _, z, _, s in rows if s == "D"), default=-math.inf)
    hi = min((z - f for _, _, z, _, s in rows if s == "U"), default=math.inf)
    if lo >= hi:
        state = "CONFLICT"
    elif any(row[-1] == "DISPUTED" for row in rows):
        state = "DISPUTED"
    elif not math.isfinite(lo) or not math.isfinite(hi):
        state = "OPEN"
    else:
        state = "BOUNDED"
    return state, lo, hi


def compare(rows, k, f):
    check(k, f)
    failures = [p+str(r) for p, r, z, _, s in rows
                if s in ("D", "U") and predict(z, k, f) != s]
    if failures:
        return "FAIL " + ", ".join(failures)
    if any(row[-1] == "DISPUTED" for row in rows):
        return "DISPUTED"
    if not any(row[-1] in ("D", "U") for row in rows):
        return "OPEN"
    return "consistent on clear directions only"


def differences(k1, k2, f):
    tests = []
    for r in GRID:
        z = 3*r-X["C"]
        a, b = predict(z, k1, f), predict(z, k2, f)
        if a != b:
            tests.append((r, a, b))
    return tests


def ratio(j0):
    if not math.isfinite(j0) or j0 < 0:
        raise ValueError("J0 must be finite and nonnegative in mm^2")
    return math.sqrt((j0 + 150**2 + 3*55**2)/(j0 + 75**2 + 3*30**2))


def interval(release, crossing, fps):
    """Elapsed seconds from two frame brackets. A missing observation stays open."""
    if not math.isfinite(fps) or fps <= 0:
        raise ValueError("Invalid frame rate")
    if release is None or crossing is None:
        return None
    a, b = release
    c, d = crossing
    if not all(math.isfinite(t) for t in (a, b, c, d)) or not 0 <= a <= b <= c <= d:
        raise ValueError("Expected ordered, nonnegative event brackets")
    return (c-b)/fps, (d-a)/fps


def join(training, extra):
    if set(extra) - set(training):
        raise ValueError("Unmatched setup in C file")
    merged = {n: dict(data) for n, data in training.items()}
    for name, visits in extra.items():
        for key, seq in visits.items():
            if key[0] != "C" or key in merged[name]:
                raise ValueError("Expected only new C visits")
            merged[name][key] = seq
    return merged


def report(rows, ks, f):
    for p, r, z, visits, s in rows:
        print(f"{p}{r:<2}  z={z:6g}  {visits.get('out','---')} / {visits.get('back','---')}  {s}")
    for k in ks:
        print(f"K={k:g} mm   {compare(rows, k, f)}")


def show_bounds(rows, f):
    state, lo, hi = bounds(rows, f)
    print(f"{state} at f={f:g} mm. Clear directions require {lo:g} < K < {hi:g} mm.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, help="Original log, including C if already collected")
    parser.add_argument("--reveal", action="store_true", help="Score C after freezing predictions")
    parser.add_argument("--extra", type=Path, help="Separate C file for --file and --reveal")
    parser.add_argument("--k", type=float, nargs=2, default=(39., 52.), help="Two candidates, mm")
    parser.add_argument("--f", type=float, default=3., help="Shared threshold, mm")
    parser.add_argument("--j0", type=float, default=12000., help="Illustrative J0, mm^2")
    args = parser.parse_args()
    if args.extra and not (args.file and args.reveal):
        parser.error("Use --extra with --file and --reveal")
    try:
        for k in args.k:
            check(k, args.f)
        t = ratio(args.j0)
        groups = read(args.file or HERE/"public.csv")
        if args.reveal and (not args.file or args.extra):
            groups = join(groups, read(args.extra or HERE/"challenge.csv"))
        print("Input:", args.file or "synthetic spare installation")
        print("Each row shows out / back. S or mixed visits supply no bound.")
        for name, data in groups.items():
            print("\nSetup", repr(name), "training B and H")
            train = summarize(data, "BH")
            if not train:
                print("OPEN. No B or H for this setup. No test scored.")
                continue
            report(train, args.k, args.f)
            show_bounds(train, args.f)
            print("C disagreements for the proposed pair (r, first, second):",
                  differences(*args.k, args.f) or "none on this grid")
            if args.reveal:
                test = summarize(data, "C")
                if not test:
                    print("OPEN. No C visits for this setup.")
                    continue
                print("C only, original candidates")
                report(test, args.k, args.f)
                print("After review, all stations")
                show_bounds(train+test, args.f)
        print(f"\nTiming illustration only. H55/B30 for J0={args.j0:g} mm^2: {t:.4f} versus 1.")
    except (ValueError, OSError, csv.Error) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
