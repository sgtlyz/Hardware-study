"""One withdrawal demand. Synthetic data, no devices. Run with Python 3."""
import argparse
import csv
import math
import re
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
FIELDS = ["mix", "load_mNm", "base_ms", "delay_ms", "weight"]
DESIGNS = {"Fast": 80, "Stock": 100}
LIMIT_A = 5.0  # mN m
LIMIT_X = 5.0  # mrad of downward travel since pause
EPS = 1e-10


class Point(NamedTuple):
    load: int
    base: int
    delay: int
    weight: int


class Response(NamedTuple):
    torque: float
    travel: float
    status: str


def response(load, half, delay=0, time=100):
    """Torque and accumulated travel from an initially balanced hinge."""
    if not (0 <= load <= 40 and 0 < half <= 400 and 0 <= delay <= 100 and 0 <= time <= 100):
        raise ValueError("Check the physical input range")
    h = max(0, time-delay)
    lam = math.log(2)/half
    a = load*math.exp(-lam*h)
    x = load*(h+math.expm1(-lam*h)/lam)/200
    bad = []
    if a > LIMIT_A+EPS:
        bad.append("effort")
    if x > LIMIT_X+EPS:
        bad.append("travel")
    return Response(a, x, "+".join(bad) or "pass")


def worst(max_load, low, high, percent, max_delay=0):
    """Separate maxima over a box, with delay ranging from zero to max_delay."""
    if not (1 <= low <= high <= 200 and 1 <= percent <= 200):
        raise ValueError("Invalid box or scale")
    a = response(max_load, high*percent/100, max_delay).torque
    x = response(max_load, low*percent/100, 0).travel
    return a, x, a <= LIMIT_A+EPS and x <= LIMIT_X+EPS


def integer(s, lower, upper):
    if not re.fullmatch(r"[0-9]{1,7}", s) or not lower <= int(s) <= upper:
        raise ValueError(f"Expected integer in [{lower},{upper}], got {s!r}")
    return int(s)


def table(path, fields):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != fields:
            raise ValueError("Check header in " + str(path))
        count = 0
        for row in rows:
            if len(row)!=len(fields) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,19}",row[0]):
                raise ValueError(f"Invalid row at {path} line {rows.line_num}")
            count += 1
            yield row
        if not count:
            raise ValueError("Empty input")


def read(path):
    groups, seen = {}, set()
    for name,d,t,lag,n in table(path,FIELDS):
        point = Point(integer(d,0,40),integer(t,1,200),integer(lag,0,100),integer(n,0,1000000))
        key = (name, *point[:3])
        if key in seen:
            raise ValueError("Combine duplicate conditions")
        seen.add(key)
        groups.setdefault(name,[]).append(point)
    if any(not sum(r.weight for r in rows) for rows in groups.values()):
        raise ValueError("Each mix needs positive total weight")
    return groups


def score(rows, percent):
    """Weights describe use, not the number of independent replications."""
    if not 1 <= percent <= 200:
        raise ValueError("Scale must be 1 to 200 percent")
    results = [response(r.load,r.base*percent/100,r.delay) for r in rows]
    n = sum(r.weight for r in rows)
    if n<=0:
        raise ValueError("No use weight")
    passes = sum(r.weight for r,v in zip(rows,results) if v.status=="pass")
    return passes,n,results


def bounds(starts, early, passed, failed, missing):
    if min(starts,early,passed,failed,missing)<0 or starts!=early+passed+failed+missing:
        raise ValueError("Inconsistent ledger")
    eligible = starts-early
    known = passed+failed
    rate = passed/known if known else None
    return (eligible, known, rate, passed/eligible if eligible else None,
            (passed+missing)/eligible if eligible else None)


def ledger(path):
    result = {}
    for name,*values in table(path,["design","starts","early","pass","fail","missing"]):
        if name in result:
            raise ValueError("Duplicate design")
        result[name] = bounds(*(integer(v,0,1000000) for v in values))
    return result


def upper_zero(n):
    """Exact one-sided 95% upper failure bound for n iid demands, zero failures."""
    if not 1 <= n <= 1000000:
        raise ValueError("Use 1 to 1000000 completed trials")
    return -math.expm1(math.log(.05)/n)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file",type=Path,default=HERE/"practice.csv")
    cli.add_argument("--scale",type=int,help="Add a design with half-time as a percent of base")
    cli.add_argument("--box",type=int,nargs=4,metavar=("DMAX","TMIN","TMAX","MAX_DELAY"),
                     default=[20,45,55,0])
    cli.add_argument("--zero",type=int,help="Separate hypothetical iid experiment with no failures")
    cli.add_argument("--trace",action="store_true")
    cli.add_argument("--reveal",action="store_true",help="Read the separate trial after signing")
    args = cli.parse_args()
    designs = DESIGNS.copy()
    if args.scale is not None:
        designs["Custom"] = args.scale
    try:
        print("Simulated 100 ms demand / torque in mN m / travel in mrad")
        d,lo,hi,delay = args.box
        print("Box maxima (possibly at different conditions)",args.box)
        for design,percent in designs.items():
            a,x,ok = worst(d,lo,hi,percent,delay)
            print(f"{design:7} {percent:3}%   effort {a:.5f}   travel {x:.5f}   robust {ok}")
        paths = [args.file]
        if args.reveal:
            paths.append(HERE/"challenge.csv")
        for path in paths:
            for name,rows in read(path).items():
                for design,percent in designs.items():
                    passed,n,values = score(rows,percent)
                    print(f"{name:20} {design:7} {passed}/{n} use weight   {passed/n:.2%}")
                    if args.trace:
                        print("  load   base  delay  weight   half    effort    travel   result")
                        for r,v in zip(rows,values):
                            print(f" {r.load:5} {r.base:6} {r.delay:6} {r.weight:7} "
                                  f"{r.base*percent/100:7.2f} {v.torque:9.5f} {v.travel:9.5f}   {v.status}")
        if args.zero is not None:
            print(f"Independent zero-failure example / n={args.zero} / 95% upper failure bound "
                  f"{upper_zero(args.zero):.6%}")
        if args.reveal:
            print("Separate synthetic audit / missing outcomes left unresolved")
            fmt = lambda v: "undefined" if v is None else f"{v:.3%}"
            for name,(eligible,known,rate,lower,upper) in ledger(HERE/"ledger.csv").items():
                print(f"{name:7} eligible {eligible}, observed {known}, observed pass {fmt(rate)}, "
                      f"eligible pass range [{fmt(lower)}, {fmt(upper)}]")
    except (ValueError,csv.Error,OSError) as exc:
        cli.error(str(exc))


if __name__=="__main__":
    main()
