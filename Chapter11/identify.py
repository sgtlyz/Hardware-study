"""Audit the three recorder hypotheses. Run from a fresh zero state on each file."""
import argparse
import csv
import math
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
HEADER = "source,installation,run,t_ms,reference_deg,prior_deg,reading_deg".split(",")
CANDIDATES = ("gain", "lag", "history")
RMSE_LIMIT = 0.10
PEAK_LIMIT = 0.15


class Row(NamedTuple):
    ms: int
    x: float
    prior: object  # None means the recorder retained its own last prediction.
    y: float


class Model(NamedTuple):
    name: str
    gain: float
    memory: float


def read(path):
    keys, rows = set(), []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != HEADER:
            raise ValueError("Expected " + ",".join(HEADER))
        for item in reader:
            try:
                if None in item or None in item.values():
                    raise ValueError("column count")
                src, mount, run, ms, x, p, y = (item[f] for f in HEADER)
                if src not in ("synthetic", "observed") or not mount.strip() or not run.strip():
                    raise ValueError("source, installation or run")
                keys.add((src, mount, run))
                if len(keys) > 1:
                    raise ValueError("one uninterrupted run per file")
                if int(ms) != 20*(len(rows)+1):
                    raise ValueError("expected 20 ms ticks starting at 20")
                prior = None if p == "self" else float(p)
                row = Row(int(ms), float(x), prior, float(y))
                if not all(math.isfinite(t) for t in (row.x, row.y, prior or 0)):
                    raise ValueError("nonfinite signal")
                rows.append(row)
            except ValueError as exc:
                raise ValueError(f"{path}, line {reader.line_num}: {exc}") from exc
    if not rows:
        raise ValueError("Empty record")
    return keys.pop(), rows


def predict(model, rows):
    """A free-running predictor. Never read row.y, including on self rows."""
    name, g, h = model
    if name not in CANDIDATES or not math.isfinite(g) or not 0 <= h < 1:
        raise ValueError("Invalid model")
    if name == "gain" and h != 0:
        raise ValueError("Static gain has no memory")
    state = 0.
    for row in rows:
        p = row.prior if name == "history" and row.prior is not None else state
        state = (1-h)*g*row.x + h*p
        yield state


def residuals(model, rows):
    return [row.y-v for row,v in zip(rows, predict(model,rows))]


def scores(errors):
    if not errors or not all(map(math.isfinite, errors)):
        raise ValueError("Expected finite errors")
    return math.sqrt(sum(e*e for e in errors)/len(errors)), max(map(abs,errors))


def meets(pair):
    return pair[0] <= RMSE_LIMIT and pair[1] <= PEAK_LIMIT


def fit(name, rows):
    """Profile out the gain on the specified coefficient grid; minimize raw SSE."""
    options = []
    for i in (range(96) if name != "gain" else [0]):
        h = i/100
        zero = list(predict(Model(name,0,h), rows))
        unit = list(predict(Model(name,1,h), rows))
        a = [u-b for u,b in zip(unit,zero)]
        denom = sum(v*v for v in a)
        if denom == 0:
            raise ValueError("No input variation that can identify a gain")
        g = sum(v*(r.y-b) for v,r,b in zip(a,rows,zero))/denom
        model = Model(name,g,h)
        options.append((sum(e*e for e in residuals(model,rows)),i,model))
    return min(options)[2]


def select(training, selection):
    (src, mount, run), learn = training
    (src2, mount2, run2), compare = selection
    if (src,mount)!=(src2,mount2) or run==run2:
        raise ValueError("Use a different selection run on the same installation and source")
    fitted = [fit(name, learn) for name in CANDIDATES]
    ranked = sorted(fitted, key=lambda m:scores(residuals(m, compare))[0])
    # Stable order gives the first candidate in CANDIDATES an exact tie.
    return fitted, ranked[0]


def heldout(model, training, selection, final):
    src, mount, run = final[0]
    if src!=training[0][0] or mount==training[0][1] or run in (training[0][2],selection[0][2]):
        raise ValueError("Use a fresh installation and run with the same source type")
    return scores(residuals(model,final[1]))


def groups(model, rows):
    result = {}
    for row,e in zip(rows,residuals(model,rows)):
        result.setdefault(row.prior,[]).append(e)
    return {p:sum(v)/len(v) for p,v in result.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=HERE, help="Directory with staged CSV files")
    parser.add_argument("--reveal", action="store_true", help="Score the locked winner on challenge.csv")
    parser.add_argument("--trace", action="store_true", help="Print predictions and residuals on selection")
    args = parser.parse_args()
    try:
        print(f"Target in degrees: RMSE <= {RMSE_LIMIT:.2f} AND max |error| <= {PEAK_LIMIT:.2f}")
        training = read(args.folder/"fit.csv")
        selection = read(args.folder/"select.csv")
        fitted, winner = select(training,selection)
        print("Source, installation and runs:",training[0],selection[0])
        for model in fitted:
            print(f"{model.name:8s} g={model.gain:.6f} h={model.memory:.2f}",end="")
            for label,rows in (("fit",training[1]),("selection",selection[1])):
                rmse,peak = scores(residuals(model,rows))
                print(f" | {label} RMSE {rmse:.5f} peak {peak:.5f}",end="")
            print()
            print("  Selection mean residuals:", {
                ("self" if p is None else str(p)):round(v,5)
                for p,v in groups(model,selection[1]).items()})
        if args.trace:
            rows = selection[1]
            print("Selection: ms prior observed  prediction and residual per model (gain, lag, history)")
            for row,*preds in zip(rows,*(predict(m,rows) for m in fitted)):
                print(row.ms, "self" if row.prior is None else row.prior, row.y,
                      " ".join(f"{v:+.5f} {row.y-v:+.5f}" for v in preds))
        print("Locked for review:",winner.name)
        if args.reveal:
            final = read(args.folder/"challenge.csv")
            result = heldout(winner,training,selection,final)
            print("Final",final[0],f"RMSE {result[0]:.5f} peak {result[1]:.5f}",
                  "PASS" if meets(result) else "FAIL")
            for row,e in zip(final[1],residuals(winner,final[1])):
                print(f"{row.ms:3d} ms residual {e:+.5f} degrees")
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
