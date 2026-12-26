"""Offline Studio IV replay. Torque, time and angle in mN m, ms and mrad."""
import argparse
import csv
import math
import re
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
H, N = 20, 20
FIELDS = "case,load_mNm,bias_mrad,half_ms,pause,resume,missing".split(",")
POLICIES = ("tap", "lock", "latch", "fresh")


class Run(NamedTuple):
    name: str
    load: int
    bias: int
    half: int
    pause: tuple
    resume: tuple
    missing: tuple


class Row(NamedTuple):
    tick: int
    x: float
    reading: float
    sample: float       # newly computed proposal for next tick
    available: bool
    incoming: float     # value scheduled from tick k-1, even when missing
    event: str
    paused: bool        # operator's reference state
    grant: int
    decision: str
    accepted: bool
    error: str
    command: float
    before: float
    after: float
    average: float
    end_x: float


class Result(NamedTuple):
    blocked: int        # writes while the operator has withdrawn permission
    old: int            # writes based on samples before the latest grant
    lost: int           # available, authorized replies refused
    mean: float
    final: float
    checks: tuple       # pause start, outcome, observed torque or None
    rows: list


def read(path):
    def number(s, low, high):
        if not re.fullmatch(r"-?[0-9]{1,3}", s) or not low <= int(s) <= high:
            raise ValueError(f"Expected integer in [{low},{high}]")
        return int(s)

    def times(s, low=0):
        if s == "-":
            return ()
        out = tuple(number(v,low,N-1) for v in s.split("+"))
        if tuple(sorted(set(out))) != out:
            raise ValueError("Tick lists must be strictly increasing")
        return out

    cases, seen = [], set()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        lines = csv.reader(stream, strict=True)
        if next(lines,None) != FIELDS:
            raise ValueError("Check header")
        for row in lines:
            try:
                name,d,b,h,p,r,x = row
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,19}", name) or name in seen:
                    raise ValueError("Bad or duplicate case name")
                seen.add(name)
                cases.append(Run(name,number(d,0,40),number(b,-5,5),number(h,0,200),
                                 times(p),times(r),times(x,1)))
            except ValueError as exc:
                raise ValueError(f"{path}, line {lines.line_num}: {exc}") from exc
    if not cases:
        raise ValueError("Empty workload")
    return cases


def advance(x, torque, command, load, half):
    """One exact step for constant request, with a separate ideal-drive case."""
    if half:
        b = math.log(2)*H/half
        after = command+(torque-command)*math.exp(-b)
        average = command+(torque-command)*(-math.expm1(-b))/b
    else:
        after = average = command
    return x+H*(load-average)/200, after, average


def simulate(case, policy):
    if policy not in POLICIES:
        raise ValueError("Unknown policy")
    # Start balanced with an unbiased preparation sample from tick -1.
    x, torque, incoming = case.load/8, float(case.load), float(case.load)
    paused, grant, pending = False, -1, None
    locked, enabled, since = False, True, -1
    rows, checks = [], []
    for k in range(N+1):
        # Measure at the left limit, before any new local action at the same time.
        if pending is not None and k==pending+5:
            checks.append((pending,"ok" if torque<=5+1e-10 else "high",torque))
            pending = None
        if k==N:
            break
        stop, restart = k in case.pause, k in case.resume
        present = k not in case.missing
        event = "PR" if stop and restart else "P" if stop else "R" if restart else "-"
        # Independent reviewer. A repeated pause does not reset the deadline.
        if stop:
            if not paused:
                pending = k
            paused = True
        elif restart and paused:
            if pending is not None:
                checks.append((pending,"short",None))
                pending = None
            paused, grant = False, k

        # Gate policies see local events and the sample index on the arriving reply.
        if stop:
            locked, enabled = True, False
        elif restart and not enabled:
            enabled, since = True, k
        if policy=="tap":
            allowed = not stop
        elif policy=="lock":
            allowed = not locked
        else:
            allowed = enabled
        if not allowed:
            decision = "hold"
        elif not present:
            decision = "miss"
        elif policy=="fresh" and k-1 < since:
            decision = "wait"
        else:
            decision = "write"
        accepted = decision=="write"
        if accepted and paused:
            error = "blocked"
        elif accepted and k-1<grant:
            error = "old"
        elif not accepted and present and not paused and k-1>=grant:
            error = "lost"
        else:
            error = "-"
        command = incoming if accepted else 0.
        reading = x+case.bias
        sample = min(40.,max(0.,8*reading))
        end_x, end_torque, mean_torque = advance(x,torque,command,case.load,case.half)
        rows.append(Row(k,x,reading,sample,present,incoming,event,paused,grant,decision,
                        accepted,error,command,torque,end_torque,mean_torque,end_x))
        x, torque, incoming = end_x, end_torque, sample
    if pending is not None:
        checks.append((pending,"open",None))
    counts = [sum(row.error==e for row in rows) for e in ("blocked","old","lost")]
    return Result(*counts,math.fsum(abs(row.end_x) for row in rows)/N,x,tuple(checks),rows)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file",type=Path,help="Use your own CSV instead of practice")
    cli.add_argument("--policy",choices=POLICIES)
    cli.add_argument("--trace",action="store_true")
    cli.add_argument("--reveal",action="store_true",help="Include the reviewer's cases")
    args = cli.parse_args()
    paths = [args.file or HERE/"practice.csv"]
    if args.reveal:
        paths.append(HERE/"challenge.csv")
    for path in paths:
        try:
            cases = read(path)
        except (OSError,ValueError,csv.Error) as exc:
            cli.error(str(exc))
        print(path.name,"/ simulated, angle in mrad, torque in mN m")
        print("case                 policy blocked old lost   mean      final    pause tick, check and torque")
        for r in cases:
            for p in ([args.policy] if args.policy else POLICIES):
                z = simulate(r,p)
                checks = " ".join(f"{i}:{status}"+(f"({v:.4f})" if v is not None else "")
                                  for i,status,v in z.checks)
                print(f"{r.name:20} {p:6} {z.blocked:4} {z.old:4} {z.lost:4}"
                      f" {z.mean:9.4f} {z.final:9.4f}   {checks or '-'}")
                if args.trace:
                    print(" k ev mode  grant  source incoming  gate  audit    cmd   torque0 torque1       x   reading  sent   next x")
                    for a in z.rows:
                        value = f"{a.incoming:.3f}" if a.available else "-"
                        state = "pause" if a.paused else "allow"
                        print(f"{a.tick:2} {a.event:2} {state} {a.grant:4} {a.tick-1:7} {value:>8}"
                              f" {a.decision:5} {a.error:7} {a.command:6.2f} {a.before:8.4f}"
                              f" {a.after:7.3f} {a.x:8.4f} {a.reading:8.4f} {a.sample:6.2f} {a.end_x:8.4f}")


if __name__=="__main__":
    main()
