"""Compare three pre-release predictions. Standard library only. Lengths in mm."""
import argparse
import csv
import math
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
FIELDS = "source,mount,run,trial,station,r_mm,y80_mm".split(",")
X = {"B": 75., "H": 150.}
G = 9810.                   # mm/s^2
T = .080                    # seconds
LINE = 1.90                 # mm
LIMIT = .25                 # mm
NAMES = ("P", "L", "G")


class Row(NamedTuple):
    station: str
    radius: float
    target: float


class Fit(NamedTuple):
    intercept: float
    slope: float
    gain: float


def geometry(station, radius):
    if station not in X or not math.isfinite(radius) or not 20 <= radius <= 80:
        raise ValueError("Use station B or H and a finite packet centre from 20 to 80 mm")
    x = X[station]
    d = 30 + x - 3*radius
    j = 12000 + x*x + 3*radius**2
    if not 6 <= d <= 21:
        raise ValueError("This study only covers free downward releases with 6 <= d <= 21 mm")
    return d, j


def physical(station, radius):
    d, j = geometry(station,radius)
    return 100*.5*G*T*T*(d-2)/j


def read(path):
    """Each file can hold multiple (mount, run, station) groups. One row per radius."""
    groups, trials = {}, set()
    with Path(path).open(newline="", encoding="utf-8-sig") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for record in rows:
            try:
                if None in record or None in record.values():
                    raise ValueError("column count")
                source,mount,run,trial,station,r,y = (record[k] for k in FIELDS)
                if source != "synthetic" or not all(v and v==v.strip() for v in (mount,run,trial)):
                    raise ValueError("synthetic study only, with explicit mount, run and trial")
                row = Row(station,float(r),float(y))
                geometry(station,row.radius)
                block = groups.setdefault((mount,run,station),[])
                if trial in trials or any(v.radius==row.radius for v in block):
                    raise ValueError("duplicate trial or radius")
                if not math.isfinite(row.target) or not 0 <= row.target < 3.5:
                    raise ValueError("need a visible pre-stop target in [0,3.5) mm")
                trials.add(trial)
                block.append(row)
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if not groups:
        raise ValueError("Empty file")
    return groups


def fit(rows):
    if len(rows)<2:
        raise ValueError("Need two distinct moment arms")
    ds = [geometry(r.station,r.radius)[0] for r in rows]
    ps = [physical(r.station,r.radius) for r in rows]
    dm = sum(ds)/len(rows)
    ym = sum(r.target for r in rows)/len(rows)
    total = sum((d-dm)**2 for d in ds)
    if total == 0:
        raise ValueError("Unidentifiable slope")
    slope = sum((d-dm)*(r.target-ym) for d,r in zip(ds,rows))/total
    gain = sum(p*r.target for p,r in zip(ps,rows))/sum(p*p for p in ps)
    return Fit(ym-slope*dm,slope,gain)


def predict(model,station,radius):
    """No mount identifier, target or motion history is supplied to a predictor."""
    d,_ = geometry(station,radius)
    p = physical(station,radius)
    return {"P":p,"L":model.intercept+model.slope*d,"G":model.gain*p}


def scores(model,rows):
    if not rows:
        raise ValueError("Cannot score an empty run")
    answers = [(predict(model,r.station,r.radius),r.target) for r in rows]
    def summary(key):
        err = [v[key]-y for v,y in answers]
        wrong = sum((v[key]>=LINE)!=(y>=LINE) for v,y in answers)
        return math.sqrt(sum(e*e for e in err)/len(err)), max(map(abs,err)), wrong
    return {key:summary(key) for key in NAMES}


def passes(result):
    return result[1] <= LIMIT and result[2] == 0


def single(folder,stage):
    groups = read(folder/(stage+".csv"))
    if set(groups)!={("A",stage,"B")}:
        raise ValueError("Expected one A/B group for "+stage)
    return next(iter(groups.values()))


def prepare(folder):
    learn = single(folder,"fit")
    select = single(folder,"select")
    if {v.radius for v in learn} & {v.radius for v in select}:
        raise ValueError("Selection requires unused settings")
    model = fit(learn)
    results = scores(model,select)
    return model,learn,select,min(NAMES,key=lambda k:results[k][0])


def reserved(folder,select):
    groups = read(folder/"challenge.csv")
    if set(groups)!={("A","layout","H"), ("R","transfer","B"), ("R","transfer","H")}:
        raise ValueError("Need the A/H layout control and B and H on fresh mount R")
    arms = lambda block: sorted(geometry(r.station,r.radius)[0] for r in block)
    if any(arms(block)!=arms(select) for block in groups.values()):
        raise ValueError("Match the gravity arms in the selection block")
    return groups


def report(model,rows,label,trace):
    print(label, "/ rows",len(rows))
    if trace:
        print("station radius     ref       P       L       G")
        for r in rows:
            v = predict(model,r.station,r.radius)
            print(f"{r.station:6s} {r.radius:7.2f} {r.target:7.4f}",
                  " ".join(f"{v[k]:7.4f}" for k in NAMES))
    results = scores(model,rows)
    for name,(rms,peak,wrong) in results.items():
        print(f"  {name} RMSE {rms:.5f}  peak {peak:.5f}  wrong {wrong}")
    return results


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--folder",type=Path,default=HERE)
    cli.add_argument("--trace",action="store_true")
    cli.add_argument("--reveal",action="store_true",help="Open the layout control and fresh mount")
    args = cli.parse_args()
    try:
        model,learn,select,winner = prepare(args.folder)
        print("Synthetic study. Target displacement at 80 ms, in mm.")
        print("Fresh mount requires peak <= 0.25 mm and no missed or false 1.90 mm crossings.")
        print(f"L intercept {model.intercept:.7f}, slope {model.slope:.7f}. G gain {model.gain:.7f}")
        report(model,learn,"A/B fit",args.trace)
        report(model,select,"A/B selection",args.trace)
        print("Locked by selection RMSE:",winner)
        if args.reveal:
            fresh = []
            for (mount,run,station),rows in sorted(reserved(args.folder,select).items()):
                report(model,rows,f"{mount}/{station} {run}",args.trace)
                if mount=="R":
                    fresh.extend(rows)
            result = report(model,fresh,"R both stations",False)
            print("Locked transfer:",winner,"PASS" if passes(result[winner]) else "FAIL")
            print("Other scores are diagnostics. A revised choice needs a new trial.")
    except (ValueError,OSError,csv.Error) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
