"""Single-release scheduling study. All times are synthetic integer milliseconds."""
import argparse
import csv
import re
import runpy
from pathlib import Path
from typing import NamedTuple, Optional

HERE = Path(__file__).resolve().parent
Screen = runpy.run_path(str(HERE.parent/"Chapter14"/"screen.py"))["Screen"]
FIELDS = "case,r_mm,ready_ms,start_ms,duration_ms,pause_ms,block_ms".split(",")
RELEASE = 2
BUDGET = 20
DROPS = {"30": "1.78815", "28.5": "2.43871"}
PLANS = ("host", "split", "local", "short")


class Run(NamedTuple):
    name: str
    radius: str
    ready: int
    start: int
    duration: int
    pause: Optional[int]
    block: int


class Row(NamedTuple):
    t: int
    ideal: str
    visible: str


class Result(NamedTuple):
    arrival: int
    wrong: int
    stale: int
    missed_pause: int
    service: str
    rows: list


def parse(path):
    def number(s, lower, upper):
        if not re.fullmatch(r"[0-9]{1,4}", s) or not lower <= int(s) <= upper:
            raise ValueError(f"Expected an integer in [{lower}, {upper}]")
        return int(s)

    runs, names = [], set()
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, None) != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for line in rows:
            try:
                name,r,a,s,d,p,b = line
                if (not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]{0,19}",name)
                        or name in names or r not in DROPS):
                    raise ValueError("Use distinct case names and r_mm of 30 or 28.5")
                names.add(name)
                runs.append(Run(name,r,number(a,3,500),number(s,3,500),number(d,0,500),
                                None if p=="-" else number(p,3,500),number(b,0,4)))
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if not runs:
        raise ValueError("No runs")
    return runs


def iterations(block):
    """Synchronous fixed-priority model. Stop at the least fixed point."""
    if type(block) is not int or not 0 <= block <= 4:
        raise ValueError("Blocking must be 0 to 4 CPU ms")
    seq = [8+block]
    while True:
        w = seq[-1]
        nxt = 8+block+(w+3)//4+(w+4)//5
        if nxt == w:
            return seq
        seq.append(nxt)


def schedule(block):
    """Independently dispatch one CPU ms at a time from the common release."""
    if type(block) is not int or not 0 <= block <= 4:
        raise ValueError("Blocking must be 0 to 4 CPU ms")
    cpu = []
    remaining = [0,0,block,8]
    while remaining[3]:
        u = len(cpu)
        remaining[0] += int(u % 4 == 0)
        remaining[1] += int(u % 5 == 0)
        job = next(k for k, amount in enumerate(remaining) if amount)
        remaining[job] -= 1
        cpu.append("IFLP"[job])
    return cpu


def free_bytes(local, records, size=16):
    if type(records) is not int or records < 0 or type(size) is not int or size <= 0:
        raise ValueError("Check buffer dimensions")
    return 2048 - (640+384+256+2*64+384*int(local)+records*size)


def delivery(run, plan):
    if plan not in PLANS:
        raise ValueError("Unknown plan")
    if plan in ("local","short"):
        b = run.block if plan=="local" else min(1,run.block)
        return RELEASE + len(schedule(b))
    end = run.start + run.duration
    return end if run.start <= run.ready < end else run.ready


def replay(run, plan):
    """A frozen host holds its last pixels. Recovery catches up before its first view."""
    arrival = delivery(run, plan)
    end = run.start+run.duration
    horizon = max(RELEASE+BUDGET+1, end, arrival, run.pause or 0)+1
    screen = Screen()
    rows = []
    for t in range(horizon+1):
        batch = []
        if t == 0:
            batch.append(("mount", ["A"]))
        if t == 1:
            batch.append(("attest", []))
        if t == RELEASE:
            batch.append(("release", ["a","B",run.radius,"level"]))
        if t == arrival:
            batch.append(("reply", ["a",DROPS[run.radius],"mm","80","G1"]))
        if t == run.pause:
            batch.append(("pause", []))
        frame = screen.step(t, batch or [("tick",[])])
        expected = frame.mode
        frozen = plan == "host" and run.start <= t < end
        # Independent display implementation for this restricted one-ticket profile.
        # On recovery the pause and any completed reply are already latched.
        if frozen:
            actual = rows[-1].visible
        elif run.pause is not None and t >= run.pause:
            actual = "PAUSED"
        elif arrival <= t <= RELEASE+BUDGET:
            actual = "LOW" if run.radius == "30" else "INSPECT"
        else:
            actual = "HOLD"
        rows.append(Row(t, expected, actual))
    wrong = sum(row.ideal != row.visible for row in rows)
    stale = sum(row.visible in ("LOW","INSPECT") and row.visible != row.ideal for row in rows)
    missed = sum(row.ideal == "PAUSED" and row.visible != "PAUSED" for row in rows)
    required = run.pause is None or run.pause > RELEASE+BUDGET
    served = any(row.ideal == row.visible and row.visible in ("LOW","INSPECT")
                 for row in rows[:RELEASE+BUDGET+1])
    return Result(arrival,wrong,stale,missed,("yes" if served else "no") if required else "-",rows)


def intervals(rows):
    start = 0
    spans = []
    for i in range(1,len(rows)+1):
        if i==len(rows) or rows[i].visible != rows[start].visible:
            spans.append(f"[{start},{i}) {rows[start].visible}")
            start = i
    return "  ".join(spans)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--trace",action="store_true",help="Include visible intervals and CPU slots")
    cli.add_argument("--file",type=Path,help="Replace practice.csv with another CSV")
    cli.add_argument("--reveal",action="store_true",help="Also run the reserved workload")
    args = cli.parse_args()
    paths = [args.file or HERE/"practice.csv"]
    if args.reveal:
        paths.append(HERE/"challenge.csv")
    if args.trace:
        for b in range(5):
            print("B", b, "iteration", iterations(b), "slots", " ".join(schedule(b)))
        print("Bytes left after reserve, 32 records. Split", free_bytes(False,32),
              "local", free_bytes(True,32))
    for path in paths:
        try:
            runs = parse(path)
        except (OSError, ValueError, csv.Error) as exc:
            cli.error(str(exc))
        print(path.name, " / synthetic display, ms. Service is waived for early pause.")
        print("case                 policy   arrival wrong stale missed-pause service")
        for run in runs:
            for plan in PLANS:
                result = replay(run,plan)
                print(f"{run.name:20} {plan:7} {result.arrival:8} {result.wrong:5} "
                      f"{result.stale:5} {result.missed_pause:12} {result.service:>7}")
                if args.trace:
                    print("  "+intervals(result.rows))


if __name__ == "__main__":
    main()
