"""One synthetic release. Timings are integer microseconds on a 50 us grid."""
import argparse
import csv
import re
from pathlib import Path
from typing import NamedTuple, Optional

HERE = Path(__file__).resolve().parent
FIELDS = "case,r_mm,up_bytes,down_bytes,offset_us,skip,pause_us".split(",")
PLANS = {"plain": (100, False), "fast": (50, False),
         "priority": (100, True), "both": (50, True)}
DROP = {"30": "1.78815", "28.5": "2.43871"}
RELEASE, DEADLINE, STEP = 2000, 22000, 50


class Case(NamedTuple):
    name: str
    radius: str
    up: int
    down: int
    offset: int
    skip: int
    pause: Optional[int]


class PathTimes(NamedTuple):
    up_start: int
    request_end: int
    pickup: int
    result: int
    down_start: int
    reply_end: int
    view: int


class Score(NamedTuple):
    time: PathTimes
    mode: str
    service: str
    mixed_age: int
    false_views: int
    lost_views: int


def read(path):
    def integer(s, lo, hi, unit=1):
        if (not re.fullmatch(r"-?[0-9]{1,5}", s) or
                not lo <= int(s) <= hi or int(s) % unit):
            raise ValueError(f"Expected integer {lo} through {hi} in steps of {unit}")
        return int(s)

    cases, seen = [], set()
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for row in rows:
            try:
                name, radius, u, d, theta, missed, pause = row
                if (not re.fullmatch("[A-Za-z][A-Za-z0-9_-]{0,19}", name) or
                        name in seen or radius not in DROP or missed not in ("0", "1")):
                    raise ValueError("Check case name, radius and skip flag")
                seen.add(name)
                cases.append(Case(name, radius, integer(u,0,200), integer(d,0,200),
                                  integer(theta,-4000,4000,STEP), int(missed),
                                  None if pause == "-" else integer(pause,2000,60000,STEP)))
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if not cases:
        raise ValueError("Empty workload")
    return cases


def ahead(q, priority):
    """A nonempty queue begins with one committed frame, possibly partly sent."""
    return 1+(q-1)%20 if priority and q else q


def timeline(c, plan, period=4000):
    if plan not in PLANS or period not in (1000,2000,4000):
        raise ValueError("Unknown plan or poll period")
    tau, priority = PLANS[plan]
    start = RELEASE+1000+tau*ahead(c.up,priority)
    end = start+12*tau
    wait = (-(end+c.offset)) % period
    pickup = end+wait+period*c.skip
    result = pickup+8000
    send = result+tau*ahead(c.down,priority)
    last = send+20*tau
    return PathTimes(start,end,pickup,result,send,last,last+1000)


def mode(c, view, t, mixed=False):
    if c.pause is not None and c.pause <= t:
        return "PAUSED"
    # The deliberately bad comparator subtracts an MCU stamp from a host clock.
    age = t-RELEASE+(c.offset if mixed else 0)
    if t < view or age > DEADLINE-RELEASE:
        return "HOLD"
    return "LOW" if c.radius == "30" else "INSPECT"


def spans(c, view, mixed=False):
    """Only candidate completion, expiry and pause can change the mode."""
    expires = DEADLINE+STEP-(c.offset if mixed else 0)
    times = sorted({0, view, expires} | ({c.pause} if c.pause is not None else set()))
    out = []
    for t in times:
        m = mode(c,view,t,mixed)
        if not out or m != out[-1][1]:
            out.append((t,m))
    return out


def score(c, plan, period=4000):
    path = timeline(c,plan,period)
    v = path.view
    show = mode(c,v,v)
    service = ("-" if c.pause is not None and c.pause <= DEADLINE else
               "yes" if v <= DEADLINE else "no")
    stop = c.pause if c.pause is not None else 60050
    def readings(last):
        return max(0,(min(last+STEP,stop)-v)//STEP)
    delta = readings(DEADLINE-c.offset)-readings(DEADLINE)
    return Score(path,show,service,v+c.offset-RELEASE,max(0,delta),max(0,-delta))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file", type=Path, help="Replace the public CSV")
    cli.add_argument("--period", choices=(4000,2000,1000), type=int, default=4000,
                     help="Host polling period in microseconds")
    cli.add_argument("--trace",action="store_true",help="Show individual stages and both display histories")
    cli.add_argument("--reveal",action="store_true",help="Also run the independent workload")
    args = cli.parse_args()
    files = [args.file or HERE/"practice.csv"]
    if args.reveal:
        files.append(HERE/"challenge.csv")
    for file in files:
        try:
            workload = read(file)
        except (OSError,ValueError,csv.Error) as exc:
            cli.error(str(exc))
        print(file.name, "/ synthetic us / poll",args.period,
              "/ false and lost count 50 us readings under the mixed clock")
        print("case                 plan        view   age  mode     service  mixed_age false lost")
        for c in workload:
            for plan in PLANS:
                s = score(c,plan,args.period)
                v = s.time.view
                print(f"{c.name:20} {plan:8} {v:7} {v-RELEASE:5}  {s.mode:8} {s.service:>4}"
                      f" {s.mixed_age:11} {s.false_views:5} {s.lost_views:4}")
                if args.trace:
                    print(" ", "  ".join(f"{k}={n}" for k,n in s.time._asdict().items()))
                    for bad in (False,True):
                        print("  mixed" if bad else "  local",
                              "  ".join(f"{t} {state}" for t,state in spans(c,v,bad)))
        for plan in PLANS:
            states = [score(c,plan,args.period).service for c in workload]
            print(plan,"served",states.count("yes"),"of",len(states)-states.count("-"))


if __name__ == "__main__":
    main()
