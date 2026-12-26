"""Paper replay for Chapter 23. This program cannot control equipment or grant permission."""
import argparse
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"(?:[HNFPL]|X[AB]|[YCG][1-9][0-9]{0,3}|V[1-9][0-9]{0,3}[AB]:[0-9]{1,4})")
STAGES = ("hold", "reviewed", "willing", "signed")


def order(w):
    """Receipt 100 +/- 2, last observed commit w +/- 3. Equality violates the rule."""
    lo, hi = w - 105, w - 95
    return lo, hi, "before" if hi < 0 else "late" if lo >= 0 else "open"


def replay(record):
    """Return the entire ledger. Each space separates one tick."""
    events = record.split()
    if not events or events[0] != "H" or len(events) > 500:
        raise ValueError("Begin with H and use 1 to 500 ticks.")
    epoch, config, stage = 0, "A", 0
    log = []
    for tick, raw in enumerate(events, 1):
        fields = raw.split("+")
        if not all(TOKEN.fullmatch(v) for v in fields):
            raise ValueError(f"Unknown event at tick {tick}: {raw}")
        t = fields[0]
        if len(fields) > 1:
            if len(fields) != 2 or sorted(x[0] for x in fields) not in (["G","H"], ["G","N"]):
                raise ValueError("Only a stop or refusal may share a tick with a request.")
            t = next(x for x in fields if x in ("H", "N"))
        result = "-"
        if t in ("H", "N", "F", "XA", "XB"):
            epoch += 1
            stage = 0
            if t.startswith("X"):
                config = t[1]
            why = {"H":"halt", "N":"declined", "F":"new adverse evidence"}.get(t, "setup changed")
            if len(fields) == 2:
                result = "block"
                why += " has priority"
        elif t in ("P", "L"):
            why = "limited pass only" if t == "P" else "logger repair only"
        elif t[0] == "V":
            label, stamp = t[1:].split(":")
            if label != str(epoch) + config:
                why = "wrong review or setup"
            else:
                lo, hi, timing = order(int(stamp))
                why = f"{timing} [{lo},{hi}] ms"
                if timing == "before":
                    stage = 1  # A replacement report needs fresh decisions.
                else:
                    epoch += 1
                    stage = 0
                    why += ", reopen"
        else:
            current = int(t[1:]) == epoch
            if t[0] == "G":
                if current and stage == 3:
                    result, why = "start", "one fictional run, authority spent"
                    epoch += 1
                    stage = 0
                else:
                    result = "block"
                    why = "stale request" if not current else "missing authority"
            elif not current:
                why = "stale decision"
            elif (t[0], stage) in (("Y", 1), ("C", 2)):
                stage += 1
                why = "fresh opt-in" if stage == 2 else "chair signed"
            else:
                why = "out of order"
        log.append((tick, raw, f"{epoch}{config}", STAGES[stage], result, why))
    return log


def read_cases(path):
    cases = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != ["case", "events"]:
            raise ValueError("Expected case,events.")
        for row in rows:
            if len(row) != 2 or not re.fullmatch(r"[a-z][a-z0-9_]{0,30}", row[0]) or row[0] in cases:
                raise ValueError(f"Bad or duplicate record on line {rows.line_num}.")
            cases[row[0]] = replay(row[1])
    if not cases:
        raise ValueError("No cases.")
    return cases


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    choice = ap.add_mutually_exclusive_group()
    choice.add_argument("--file", type=Path)
    choice.add_argument("--reveal", action="store_true", help="open the separate trial")
    choice.add_argument("--events", help="one quoted record")
    ap.add_argument("--case")
    ap.add_argument("--trace", action="store_true")
    opt = ap.parse_args()
    try:
        if opt.events is not None:
            cases = {"custom": replay(opt.events)}
        else:
            path = opt.file or HERE / ("challenge.csv" if opt.reveal else "practice.csv")
            cases = read_cases(path)
        if opt.case is not None and opt.case not in cases:
            raise ValueError("Unknown case.")
        print("Paper simulation only. No hardware or human authorization.")
        for name, log in cases.items():
            if opt.case is not None and opt.case != name:
                continue
            calls = [str(t) + "=" + a for t, _, _, _, a, _ in log if a != "-"]
            print(name, " ".join(calls) or "no request", "|", *log[-1][2:4])
            if opt.trace:
                for entry in log:
                    print("  ", *entry, sep="\t")
    except (ValueError, OSError, csv.Error) as e:
        ap.error(str(e))


if __name__ == "__main__":
    main()
