"""Two independent records for a simulated 100 ms demand. Python 3, offline."""
import argparse
import csv
import re
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
FIELDS = "case,end_ms,a_uNm,q0_urad,qend_urad,speed_um_per_ms,frames_ms_um".split(",")
LIMIT = 5000  # micro newton metres or microradians, according to channel
MARK = 900    # micrometres


class Run(NamedTuple):
    name: str
    end: int
    torque: int
    q0: int
    qend: int
    speed: object
    frames: tuple


def expected(a, d):
    """Exact, timely values for testing a Boolean implementation."""
    return a <= LIMIT and d <= LIMIT


def candidate(a, d):
    """Intentionally flawed display logic, kept separate from the evidence."""
    return (a+50)//100 <= 50 and (d+50)//100 <= 50


def channel(value):
    if value+100 <= LIMIT:
        return "pass"
    if value-100 > LIMIT:
        return "fail"
    return "open"


def verify(end, a, q0, qend):
    if end != 100:
        return "off-time"
    checks = (channel(a), channel(qend-q0))
    if "fail" in checks:
        return "fail"
    return "open" if "open" in checks else "pass"


def clearance(frames, speed):
    """Return status, observed maximum and tight peak bound on the given class.

    Exact camera samples with arbitrary continuous interpolation when speed is
    absent. A supplied speed bounds absolute displacement change per ms.
    """
    if len(frames)<2 or frames[0]!=(0,0) or frames[-1][0]!=100:
        raise ValueError("Track must start at (0,0) and end at 100 ms")
    if speed is not None and speed < 0:
        raise ValueError("Negative speed bound")
    peak = max(y for _,y in frames)
    upper = None
    for (t,y),(u,z) in zip(frames,frames[1:]):
        if t>=u:
            raise ValueError("Frame times must increase")
        if speed is None:
            continue
        reach = speed*(u-t)
        if abs(z-y)>reach:
            return "conflict",peak,None
        bound = (y+z+reach)/2
        upper = bound if upper is None else max(upper,bound)
    if peak>MARK:
        return "crossed",peak,upper
    if upper is not None and upper<=MARK:
        return "clear",peak,upper
    return "open",peak,upper


def number(s,low=0,high=1000000):
    if not re.fullmatch(r"-?[0-9]{1,7}",s) or not low<=int(s)<=high:
        raise ValueError(f"Invalid integer {s!r} for [{low}, {high}]")
    return int(s)


def read(path):
    rows = {}
    with Path(path).open(encoding="utf-8-sig",newline="") as stream:
        data = csv.reader(stream,strict=True)
        if next(data,None) != FIELDS:
            raise ValueError("Check CSV header")
        for line in data:
            if len(line)!=7:
                raise ValueError(f"Check field count on line {data.line_num}")
            name,t,a,b,c,v,f = line
            if not re.fullmatch(r"[a-z][a-z0-9_-]{0,19}",name) or name in rows:
                raise ValueError("Use a unique case name")
            speed = None if v=="?" else number(v)
            frames = []
            for pair in f.split("|"):
                time,y = pair.split(":")
                frames.append((number(time,0,100),number(y,-1000000)))
            clearance(frames,speed)
            rows[name] = Run(name,number(t,1,1000),number(a),number(b,-1000000),
                             number(c,-1000000),speed,tuple(frames))
    if not rows:
        raise ValueError("No runs")
    return rows


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file",type=Path,default=HERE/"practice.csv")
    cli.add_argument("--case",help="Select one case by name")
    cli.add_argument("--trace",action="store_true",help="Show channel intervals and camera gaps")
    cli.add_argument("--unbounded",action="store_true",help="Withdraw the speed assumption")
    cli.add_argument("--reveal",action="store_true",help="Read the independent trial after signing")
    cli.add_argument("--probe",type=int,nargs=2,metavar=("A","D"),help="Exact values in micro units")
    args = cli.parse_args()
    if args.probe is not None:
        a,d = args.probe
        print("Exact input / reference",expected(a,d),"/ candidate",candidate(a,d))
        return
    try:
        cases = read(args.file)
        if args.reveal:
            trial = read(HERE/"challenge.csv")
            if set(cases).intersection(trial):
                raise ValueError("Duplicate case across files")
            cases.update(trial)
        if args.case:
            if args.case not in cases:
                raise ValueError("Unknown case")
            cases = {args.case:cases[args.case]}
        print("Instrument units: uN m, urad. Camera: um. Open means unresolved.")
        for r in cases.values():
            v = None if args.unbounded else r.speed
            decision = verify(r.end,r.torque,r.q0,r.qend)
            state,peak,upper = clearance(r.frames,v)
            top = "-" if upper is None else f"{upper:g}"
            print(f"{r.name:12} spec {decision:9} line {state:9} observed {peak}  upper {top}")
            if args.trace:
                a,d = r.torque,r.qend-r.q0
                print(f"  at {r.end} ms   A [{a-100},{a+100}]   D [{d-100},{d+100}]")
                for (t,y),(u,z) in zip(r.frames,r.frames[1:]):
                    ceiling = "unbounded" if v is None else (
                        "conflict" if abs(y-z)>v*(u-t) else f"{(y+z+v*(u-t))/2:g}")
                    print(f"  [{t},{u}] ms   {y} -> {z}   upper {ceiling}")
        print("Check the task card separately. No release decision is automatic.")
    except (ValueError,OSError,csv.Error) as exc:
        cli.error(str(exc))


if __name__=="__main__":
    main()
