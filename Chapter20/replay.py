"""Chapter 20. Offline fault injection and diagnosis for a simulated hinge."""
import argparse
import csv
import math
import re
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
HEADER = "case,load_mNm,half_ms,restart,repeat,isolate,resume,drop".split(",")
HYPOTHESES = ("H", "S", "B", "SB")
REPAIRS = ("original", "gate", "lock", "rearm")
PROBES = ("original", "press", "cut", "joint")


class Case(NamedTuple):
    name: str
    load: int
    half: int
    restart: int
    repeat: int
    isolate: int
    resume: int = -1
    drop: int = -1


class Tick(NamedTuple):
    k: int
    event: str
    present: bool
    proposal: float
    gate: bool
    writer: str
    violation: str
    request: float
    before: float
    after: float
    x: float
    end: float


class Result(NamedTuple):
    bit: str
    blocked: int
    old: int
    lost: int
    effort: float
    first: int
    final: float
    rows: list


def table(path, header):
    seen = set()
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != header:
            raise ValueError("Wrong header in " + str(path))
        for row in rows:
            if (len(row) != len(header) or row[0] in seen or
                    not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,19}", row[0])):
                raise ValueError(f"{path} line {rows.line_num} has invalid fields or name")
            seen.add(row[0])
            yield row
        if not seen:
            raise ValueError("No records")


def read(path):
    def number(v, low, high):
        if not re.fullmatch("[0-9]{1,3}", v) or not low <= int(v) <= high:
            raise ValueError(f"Expected an integer from {low} to {high}, got {v!r}")
        return int(v)

    cases = []
    for name,d,h,r,p,i,g,m in table(path, HEADER):
        r = number(r,5,14)
        cases.append(Case(name,number(d,0,40),number(h,0,200),r,number(p,0,1),number(i,0,1),
                          -1 if g=="-" else number(g,max(10,r+2),18),
                          -1 if m=="-" else number(m,1,19)))
    return cases


def signature(model):
    """The drive-write bit on the tick after restart, given an arrival."""
    if model not in HYPOTHESES:
        raise ValueError("Unknown model")
    return "".join(str(int(("S" in model and not press) or ("B" in model and not cut)))
                   for press,cut in ((0,0),(1,0),(0,1),(1,1)))


def compatible(observed):
    """Keep an explicit empty set. x is no arrival, ? is a lost observation."""
    if len(observed)!=4 or any(c not in ("0","1","?","x") for c in observed):
        raise ValueError("Use four characters from 0, 1, ?, x")
    return [m for m in HYPOTHESES
            if all(v in "?x" or v==prediction for v,prediction in zip(observed,signature(m)))]


def advance(x, a, u, d, half):
    if half:
        b = 20*math.log(2)/half
        endpoint = u+(a-u)*math.exp(-b)
        average = u+(a-u)*(-math.expm1(-b))/b
    else:
        endpoint = average = u
    return x+.1*(d-average), endpoint


def run(c, model, repair="original"):
    if model not in HYPOTHESES or repair not in REPAIRS:
        raise ValueError("Unknown fault or recovery")
    rows = []
    x,a,q = c.load/8,float(c.load),float(c.load)
    enabled, since, bridge, locked = True,-1,False,False
    for k in range(20):
        restart = k==c.restart
        pause = k==4 or (c.repeat and k==c.restart+1)
        resume = k==c.resume
        present = k!=c.drop
        if restart:
            # The worker and drive retain their histories across the gate restart.
            if "S" in model:
                enabled,since = True,-1
            bridge = "B" in model and not c.isolate and repair not in ("rearm","lock")
            if repair!="original":
                enabled = False
            locked = repair=="lock"
        if pause:
            enabled = False
        elif resume and not enabled and not locked:
            enabled,since = True,k
        gate = bool(present and enabled and k-1>=since)
        writer = "bridge" if bridge and present else "gate" if gate else "-"
        write = writer!="-"
        # Independent operator record. Only one effective grant is possible here.
        withdrawn = k>=4 and (c.resume<0 or k<c.resume)
        old = k==c.resume
        violation = ("blocked" if write and withdrawn else "old" if write and old else
                     "lost" if not write and present and not withdrawn and not old else "-")
        u = q if write else 0.
        end,after = advance(x,a,u,c.load,c.half)
        event = "boot" if restart else "P" if pause else "R" if resume else "-"
        rows.append(Tick(k,event,present,q,gate,writer,violation,u,a,after,x,end))
        q = min(40.,max(0.,8*x))
        x,a = end,after
    t = rows[c.restart+1]
    bit = str(int(t.writer!="-")) if t.present else "x"
    counts = [sum(t.violation==v for t in rows) for v in ("blocked","old","lost")]
    first = next((t.k for t in rows if c.resume>=0 and t.k>c.resume and t.writer!="-"),-1)
    return Result(bit,*counts,rows[9].before,first,x,rows)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file",type=Path,default=HERE/"practice.csv")
    cli.add_argument("--model",choices=HYPOTHESES)
    cli.add_argument("--repair",choices=REPAIRS,default="original")
    cli.add_argument("--case")
    cli.add_argument("--trace",action="store_true")
    cli.add_argument("--diagnose",metavar="BITS")
    cli.add_argument("--reveal",action="store_true",help="Read the reviewer's evidence and stress cases")
    args = cli.parse_args()
    try:
        if args.diagnose is not None:
            print("Compatible",", ".join(compatible(args.diagnose)) or "none")
            return
        cases = read(args.file)
        if args.reveal:
            for unit,*bits in table(HERE/"challenge.csv",["unit",*PROBES]):
                if any(len(v)!=1 for v in bits):
                    raise ValueError("One symbol per observation")
                print(unit,"".join(bits),", ".join(compatible("".join(bits))) or "none")
            cases += read(HERE/"stress.csv")
        if args.case:
            cases = [c for c in cases if c.name==args.case]
            if len(cases)!=1:
                raise ValueError("Case absent or ambiguous")
        print("Simulated /",args.repair,"/ torque in mN m, angle in mrad")
        print("case                 model bit blocked old lost   a9    check first_valid  x20")
        for c in cases:
            for model in [args.model] if args.model else HYPOTHESES:
                z = run(c,model,args.repair)
                status = "ok" if z.effort<=5+1e-10 else "high"
                first = "-" if z.first<0 else str(z.first)
                print(f"{c.name:20} {model:4} {z.bit:3} {z.blocked:5} {z.old:4} {z.lost:4}"
                      f" {z.effort:8.4f} {status:4} {first:>6} {z.final:10.4f}")
                if args.trace:
                    print(" k event source offered  gate writer  audit       u      a0      a1       x  next_x")
                    for t in z.rows:
                        q = f"{t.proposal:.4f}" if t.present else "-"
                        print(f"{t.k:2} {t.event:5} {t.k-1:4} {q:>8} {int(t.gate):5} {t.writer:6} "
                              f"{t.violation:7} {t.request:7.3f} {t.before:7.4f} {t.after:7.4f}"
                              f" {t.x:7.4f} {t.end:7.4f}")
    except (OSError,ValueError,csv.Error) as exc:
        cli.error(str(exc))


if __name__=="__main__":
    main()
