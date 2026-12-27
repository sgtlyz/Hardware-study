"""Review an operator's measured route without opening any device."""
import csv
import argparse
import runpy
from pathlib import Path

cycle = runpy.run_path(str(Path(__file__).with_name("cycle.py")))


def load(path, station, revision):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, strict=True))
    names = cycle["FIELDS"]
    if (not rows or rows[0] != ["phase",*names] or any(len(r)!=7 for r in rows)
            or [r[0] for r in rows[1:]] != ["low","high",*cycle["STEPS"]]):
        raise ValueError("use the exact Route.csv headings and phase order")
    table = {r[0]: dict(zip(names,map(float,r[1:]))) for r in rows[1:]}
    record = dict(station=station,revision=revision,low=table.pop("low"),
                  high=table.pop("high"),poses=table)
    cycle["plan"](record,station,revision)
    return record


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("station", choices=["A","B"])
    p.add_argument("revision")
    args = p.parse_args()
    try:
        record = load(args.file, args.station, args.revision)
        samples = cycle["plan"](record, args.station, args.revision)[3]
        print("PREVIEW ONLY. No clearance or identity check.",len(samples),
              "commands,",round(len(samples)*cycle["PERIOD"],2),"nominal seconds")
        print("phase," + ",".join(cycle["FIELDS"]))
        for name,q in samples:
            print(name + "," + ",".join(f"{x:.5f}" for x in q))
    except (OSError,ValueError,csv.Error) as err:
        p.error("HOLD. " + str(err))
