"""Offline, synthetic advisory display. One sorted clock, no hardware access."""
import argparse
import csv
import re
from decimal import Decimal
from itertools import groupby
from pathlib import Path
from typing import NamedTuple, Optional

HERE = Path(__file__).resolve().parent
BUDGET = 20
LINE = Decimal("1.90")
ARITY = dict(mount=1, attest=0, release=4, reply=5, tick=0, pause=0, resume=0)


class Request(NamedTuple):
    key: str
    generation: int
    station: str
    radius_mm: Decimal
    t0: int


class Frame(NamedTuple):
    t_ms: int
    generation: int
    key: str
    mode: str
    drop_mm: Optional[Decimal]
    reason: str


def decimal_token(s):
    if not re.fullmatch(r"[0-9]{1,4}(?:\.[0-9]{1,5})?", s):
        return None
    return Decimal(s)


def read(path):
    """Validate a complete trace before producing any advice."""
    seen = set()
    events = []
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != ["t_ms", "event", "detail"]:
            raise ValueError("Expected t_ms,event,detail")
        for row in rows:
            if len(row) != 3 or not re.fullmatch(r"[0-9]{1,9}", row[0]):
                raise ValueError(f"Invalid row or time at line {rows.line_num}")
            t, kind, args = int(row[0]), row[1], row[2].split()
            if (events and t < events[-1][0]) or ARITY.get(kind) != len(args):
                raise ValueError(f"Check order, event or fields at line {rows.line_num}")
            if kind in ("mount", "release", "reply"):
                if not re.fullmatch(r"[A-Za-z0-9_-]{1,20}", args[0]):
                    raise ValueError("Missing or malformed identifier")
            if kind == "release":
                if args[0] in seen:
                    raise ValueError("A release ID must never be reused in a run")
                seen.add(args[0])
            if kind == "reply" and args[0] not in seen:
                raise ValueError("Reply without earlier release")
            events.append((t, kind, args))
    if not events:
        raise ValueError("Empty trace")
    batches = []
    for t, group in groupby(events, key=lambda e: e[0]):
        batch = [(kind, args) for _, kind, args in group]
        if len(batch) > 1 and sorted(k for k, _ in batch) != ["pause", "reply"]:
            raise ValueError("Only one pause plus one reply may share a time")
        batches.append((t, batch))
    return batches


class Screen:
    """One owner of eligibility, request lifetime and the visible value."""
    def __init__(self):
        self.label = None
        self.generation = 0
        self.attested = False
        self.paused = False
        self.clear("no setup")

    def clear(self, reason):
        self.request = None
        self.drop = None
        self.reason = reason

    def handle(self, t, event, args):
        if event == "mount":
            self.generation += 1
            self.label = args[0]
            self.attested = False
            self.clear("setup changed")
        elif event == "pause":
            self.paused = True
            self.clear("interrupted")
        elif event == "resume" and self.paused:
            self.paused = False
            self.clear("need new release" if self.attested else "setup unverified")
        elif self.paused:
            return
        elif event == "attest":
            # Reviewer confirms the original synthetic A snapshot only.
            self.attested = self.label == "A"
            self.clear("need new release" if self.attested else "unsupported setup")
        elif event == "release":
            self.clear("unsupported release")
            key, station, r, start = args
            radius = decimal_token(r)
            if (self.attested and station == "B" and start == "level" and
                    radius is not None and 28 <= radius <= 33):
                self.request = Request(key, self.generation, station, radius, t)
                self.reason = "waiting for reply"
        elif event == "reply":
            key, y, unit, horizon, model = args
            req = self.request
            if not req or req.key != key or req.generation != self.generation or self.drop is not None:
                return
            drop = decimal_token(y)
            if ((unit, horizon, model) != ("mm", "80", "G1") or
                    drop is None or not 0 <= drop < Decimal("3.5")):
                self.clear("bad reply")
            else:
                self.drop = drop
                self.reason = "synthetic comparison"

    def step(self, t, batch):
        """One observable output per instant. Call with a tick for any idle read."""
        if self.request and t - self.request.t0 > BUDGET:
            self.clear("expired")
        for kind, args in sorted(batch, key=lambda item: item[0] != "pause"):
            self.handle(t, kind, args)
        key = self.request.key if self.request else "-"
        if self.paused:
            return Frame(t, self.generation, "-", "PAUSED", None, "interrupted")
        if self.drop is None:
            return Frame(t, self.generation, key, "HOLD", None, self.reason)
        return Frame(t, self.generation, key, "INSPECT" if self.drop >= LINE else "LOW",
                     self.drop, self.reason)


def replay(path):
    batches = read(path)
    screen = Screen()
    return [screen.step(t, batch) for t, batch in batches]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--trace", type=Path, help="Alternate CSV instead of practice")
    cli.add_argument("--reveal", action="store_true", help="Also open the reserved trial")
    opts = cli.parse_args()
    paths = [opts.trace or HERE/"practice.csv"]
    if opts.reveal:
        paths.append(HERE/"challenge.csv")
    for path in paths:
        try:
            frames = replay(path)
        except (OSError, csv.Error, ValueError) as exc:
            cli.error(str(exc))
        print(path.name, " / synthetic display only")
        print("  ms   gen   id   display     drop mm   reason")
        for f in frames:
            val = "-" if f.drop_mm is None else str(f.drop_mm)
            print(f"{f.t_ms:4} {f.generation:5} {f.key:4} {f.mode:9} {val:>10}   {f.reason}")


if __name__ == "__main__":
    main()
