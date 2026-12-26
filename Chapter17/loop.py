"""Offline, single-axis feedback exercise. No connection to hardware."""
import argparse
import csv
import math
import re
from pathlib import Path
from typing import NamedTuple, Optional

HERE = Path(__file__).resolve().parent
FIELDS = "case,load_mNm,bias_mrad,delays,pause_ms".split(",")
DELAY = {"A": 12, "B": 20, "L": 24, "X": None}
GAINS = (0, 4, 8, 14)
H, N, LIMIT = 20, 20, 40


class Run(NamedTuple):
    name: str
    load: int
    bias: int
    delays: str
    pause: Optional[int]


class Step(NamedTuple):
    k: int
    token: str
    x: float
    y: float
    request: float
    held: float
    split_ms: int
    switch_x: float
    next_x: float
    next_held: float
    event: str


class Segment(NamedTuple):
    start: int
    end: int
    command: float
    x0: float
    x1: float


class Result(NamedTuple):
    peak: float
    peak_ms: int
    sampled_peak: float
    mean: float
    final: float
    passed: bool
    rows: list
    segments: list


def read(path):
    def number(s, low, high):
        if not re.fullmatch(r"-?[0-9]{1,3}",s) or not low <= int(s) <= high:
            raise ValueError(f"Integer required in [{low}, {high}]")
        return int(s)

    out, seen = [], set()
    with Path(path).open(encoding="utf-8-sig",newline="") as stream:
        rows = csv.reader(stream,strict=True)
        if next(rows,None) != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for row in rows:
            try:
                name, load, bias, pattern, pause = row
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,19}",name) or name in seen:
                    raise ValueError("Check case names and duplicates")
                if not re.fullmatch("[ABLX]{1,20}",pattern):
                    raise ValueError("Use 1 to 20 delay symbols from ABLX")
                seen.add(name)
                out.append(Run(name,number(load,-60,60),number(bias,-5,5),pattern,
                               None if pause=="-" else number(pause,0,N*H)))
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if not out:
        raise ValueError("Empty workload")
    return out


def roots(gain, delay):
    """Local poles for one repeated delay without saturation or faults."""
    if delay not in (12,20):
        raise ValueError("Use an on-time delay of 12 or 20 ms")
    g, alpha = gain/10, delay/H
    a = 1-g*(1-alpha)
    disc = complex(a*a-4*g*alpha)**0.5
    return ((a+disc)/2,(a-disc)/2)


def simulate(run, gain):
    if type(gain) is not int or not 0 <= gain <= 20:
        raise ValueError("Use an integer gain from 0 to 20")
    x = held = 0.0
    rows, segments = [], []
    pause = run.pause if run.pause is not None else N*H+1
    for k in range(N):
        start, end = k*H, (k+1)*H
        token = run.delays[k % len(run.delays)]
        delay = DELAY[token]
        timely = delay is not None and delay <= H
        cut = start+delay if timely else end
        y = x+run.bias
        request = max(-LIMIT,min(LIMIT,-gain*y))
        # A missed command is retired at the deadline. The old hold then expires.
        new = request if timely and cut < pause else 0.0
        if start >= pause:
            held = 0.0
        x0, at_switch = x, x
        times = sorted({start,cut,end} | ({pause} if start<pause<end else set()))
        for a,b in zip(times,times[1:]):
            u = 0.0 if a >= pause else (held if a < cut else new)
            x1 = x + (b-a)*(run.load+u)/200
            segments.append(Segment(a,b,u,x,x1))
            x = x1
            if b == cut:
                at_switch = x
        future = new if end < pause else 0.0
        event = "pause" if pause <= end else ("accept" if timely else "expire")
        rows.append(Step(k,token,x0,y,request,held,cut,at_switch,x,future,event))
        held = future
    peak = max(abs(seg.x1) for seg in segments)
    peak_ms = next(seg.end for seg in segments if abs(seg.x1) >= peak-1e-10) if peak else 0
    sampled = max(abs(row.next_x) for row in rows)
    mean = math.fsum(abs(row.next_x) for row in rows)/N
    honors_pause = all(seg.command==0 for seg in segments if seg.start>=pause)
    passed = honors_pause and (run.pause is not None or (peak <= 3+1e-10 and mean <= 1.6+1e-10))
    return Result(peak,peak_ms,sampled,mean,x,passed,rows,segments)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--file",type=Path,help="Use another CSV instead of the practice rows")
    cli.add_argument("--gain",type=int,choices=range(21),help="Only show this proportional gain")
    cli.add_argument("--trace",action="store_true",help="Include state and applied torque segments")
    cli.add_argument("--reveal",action="store_true",help="Add the independent trial after signing")
    args = cli.parse_args()
    gains = GAINS if args.gain is None else [args.gain]
    paths = [args.file or HERE/"practice.csv"]
    if args.reveal:
        paths.append(HERE/"challenge.csv")
    for path in paths:
        try:
            workload = read(path)
        except (OSError,ValueError,csv.Error) as exc:
            cli.error(str(exc))
        print(path.name,"/ simulated angles in mrad, time in ms, torque in mN m")
        print("case                  K     peak     at   sample     mean     final  test")
        for run in workload:
            for k in gains:
                r = simulate(run,k)
                verdict = ("pause" if run.pause is not None else "pass") if r.passed else "fail"
                print(f"{run.name:20} {k:2} {r.peak:8.4f} {r.peak_ms:5} {r.sampled_peak:8.4f}"
                      f" {r.mean:8.4f} {r.final:9.4f}  {verdict}")
                if args.trace:
                    print(" k  link       x       y     req    held  cut  at cut   next x  carry  decision")
                    for a in r.rows:
                        print(f"{a.k:2}   {a.token} {a.x:9.4f} {a.y:7.3f} {a.request:7.3f}"
                              f" {a.held:7.3f} {a.split_ms:4} {a.switch_x:7.3f} {a.next_x:8.4f}"
                              f" {a.next_held:7.3f}  {a.event}")
                    for s in r.segments:
                        print(f"  [{s.start:3},{s.end:3})  u={s.command:8.4f}"
                              f"  x={s.x0:9.4f} to {s.x1:9.4f}")


if __name__ == "__main__":
    main()
