"""Replay a prescribed hinge trajectory. Offline teaching model, no hardware I/O."""
import argparse
import csv
import math
from pathlib import Path
import re
from typing import NamedTuple, Optional

HERE = Path(__file__).resolve().parent
FIELDS = "case,start_deg,step_deg,moves,first_mNm,last_mNm,pause_k".split(",")
PLANS = ("none", "M20", "M40", "air")
H = 0.050
B = math.log(2.0)


class Run(NamedTuple):
    name: str
    start: int
    step: int
    moves: int
    first: int
    last: int
    pause: Optional[int]


class Step(NamedTuple):
    k: int
    q0: float        # degrees
    q1: float
    load: float      # opposing magnitude in mN m
    request: float   # after the local gate
    target: float    # accepted current (A) or pressure target (kPa gauge)
    p0: float        # chamber gauge pressure, or zero for a motor
    p1: float
    tau0: float      # right limit at start, mN m
    tau1: float      # left limit at end
    drive: float     # mJ
    fixture: float   # signed mJ
    copper: float    # mJ, motor only


class Result(NamedTuple):
    error: float
    residual: Optional[float]
    drive: float
    fixture: float
    load_work: float
    copper: float
    passed: bool
    rows: list


def read(path):
    def integer(s, hi):
        if not re.fullmatch(r"[0-9]{1,2}", s) or int(s) > hi:
            raise ValueError(f"Expected an integer from 0 to {hi}")
        return int(s)

    seen, cases = set(), []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for row in rows:
            try:
                name, q, d, n, a, b, pause = row
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,19}", name) or name in seen:
                    raise ValueError("Invalid or duplicate case")
                seen.add(name)
                r = Run(name, integer(q,80), integer(d,10), integer(n,8),
                        integer(a,80), integer(b,80), None if pause=="-" else integer(pause,6))
                if r.start+r.step*r.moves > 80:
                    raise ValueError("Final angle exceeds 80 degrees")
                cases.append(r)
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if not cases:
        raise ValueError("No cases")
    return cases


def air_work(q, delta, p0, target):
    """Exact integral of 0.4 p cos(theta) dtheta in mJ. Angles here in radians."""
    if delta == 0:
        return 0.0
    def primitive(s):
        a = q+delta*s
        return 2**(-s)*(-B*math.cos(a)+delta*math.sin(a))/(B*B+delta*delta)
    return 0.4*(target*(math.sin(q+delta)-math.sin(q))
                + (p0-target)*delta*(primitive(1)-primitive(0)))


def simulate(run, plan):
    if plan not in ("air", "none") and not re.fullmatch(r"M(?:[12][0-9]|3[0-9]|40)", plan):
        raise ValueError("Use none, air, or a motor ratio from M10 to M40")
    rows = []
    pressure = min(160, run.first/(0.4*math.cos(math.radians(run.start)))) if plan=="air" else 0.
    for k in range(8):
        q0 = run.start+run.step*min(k, run.moves)
        q1 = run.start+run.step*min(k+1, run.moves)
        q, delta = math.radians(q0), math.radians(q1-q0)
        load = run.first if k < 4 else run.last
        request = 0 if run.pause is not None and k >= run.pause else load
        p0 = pressure
        target = start = end = work = heat = 0.
        if plan=="air":
            target = min(160., request/(0.4*math.cos(q)))
            pressure = (p0+target)/2
            start = 0.4*p0*math.cos(q)
            end = 0.4*pressure*math.cos(q+delta)
            work = air_work(q, delta, p0, target)
        elif plan!="none":
            ratio = int(plan[1:])
            headroom = max(0., (1.6-0.01*ratio*delta/H)/4)
            target = min(request/(10*ratio), 0.2, headroom)
            start = end = 10*ratio*target
            work = end*delta
            heat = 1000*4*target*target*H
        rows.append(Step(k,q0,q1,load,request,target,p0,pressure,start,end,work,
                         0. if abs(load*delta-work)<1e-12 else load*delta-work,heat))
    pause = run.pause
    error = max((abs(r.load-r.tau1) for r in rows[:pause]), default=0.)
    residual = None if pause is None else rows[pause+1].tau1
    passed = error <= 6+1e-10 and (residual is None or residual <= 5+1e-10)
    return Result(error,residual,math.fsum(r.drive for r in rows),math.fsum(r.fixture for r in rows),
                  math.fsum(r.load*math.radians(r.q1-r.q0) for r in rows),
                  math.fsum(r.copper for r in rows),passed,rows)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file", type=Path, help="Replace the public CSV")
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--plan", choices=PLANS)
    group.add_argument("--gear", type=int, choices=range(10,41), help="Explore an integer gear ratio")
    cli.add_argument("--trace", action="store_true")
    cli.add_argument("--reveal", action="store_true", help="Add the reviewer's second workload")
    args = cli.parse_args()
    if args.gear is not None:
        args.plan = f"M{args.gear}"
    paths = [args.file or HERE/"practice.csv"]
    if args.reveal:
        paths.append(HERE/"challenge.csv")
    for path in paths:
        try:
            cases = read(path)
        except (OSError,ValueError,csv.Error) as exc:
            cli.error(str(exc))
        print(path.name, "/ simulated torques in mN m, work in mJ")
        print("case                 plan     E      R100     drive   fixture      load    copper   test")
        for case in cases:
            for plan in ([args.plan] if args.plan else PLANS):
                z = simulate(case, plan)
                residual = "-" if z.residual is None else f"{z.residual:.4f}"
                error = "-" if case.pause==0 else f"{z.error:.4f}"
                heat = f"{z.copper:.4f}" if plan.startswith("M") else "-"
                print(f"{case.name:20} {plan:4} {error:>8} {residual:>8} {z.drive:9.4f}"
                      f" {z.fixture:9.4f} {z.load_work:9.4f} {heat:>9}   {'pass' if z.passed else 'fail'}")
                if args.trace:
                    print(" k  deg0 deg1  load  gate   target     p0      p1    tau0    tau1   drive   fixture")
                    print(" target in A for motor or kPa gauge for air, p0 and p1 only apply to air")
                    for r in z.rows:
                        print(f" {r.k}  {r.q0:4} {r.q1:4}  {r.load:4}  {r.request:4} {r.target:8.4f}"
                              f" {r.p0:7.3f} {r.p1:7.3f} {r.tau0:7.3f} {r.tau1:7.3f}"
                              f" {r.drive:7.3f} {r.fixture:9.4f}")


if __name__ == "__main__":
    main()
