"""Independent caller and evidence checks. Never import the producer here."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TIMES = [0, 25, 50, 75, 100]
REASONS = {"version", "fields", "case", "setup", "unit", "t0", "t25", "t50", "t75", "t100"}


def decode(text):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate member")
        return obj
    return json.loads(text, object_pairs_hook=unique)


def keys(obj, *expected):
    return type(obj) is dict and set(obj) == set(expected)


def admissible(request):
    if not keys(request, "id", "args") or type(request["id"]) is not str or not request["id"]:
        return False
    a = request["args"]
    return (keys(a, "row", "version") and type(a["version"]) is str
            and type(a["row"]) is list and all(type(s) is str for s in a["row"]))


def name_ok(s):
    return type(s) is str and bool(re.fullmatch("[A-Za-z][A-Za-z0-9_-]{0,31}", s))


def slot(s):
    return type(s) is int and s in TIMES


def position(n):
    return type(n) is int and 0 <= n <= 1200


def shape(r):
    """Check a single result in isolation, including the branch-specific field set."""
    if type(r) is not dict or type(r.get("status")) is not str:
        return False
    status = r["status"]
    if status == "REJECT":
        return (keys(r, "case", "status", "reason") and (r["case"] is None or name_ok(r["case"]))
                and type(r["reason"]) is str and r["reason"] in REASONS)
    extras = {"WITHIN": (), "OVER": ("lower_um", "witness_ms"), "OPEN": ("lead_ms",)}
    if status not in extras or not keys(r, "case", "status", "setup", "version", "slots_ms",
                                        "peak_um", *extras[status]):
        return False
    if (not name_ok(r["case"]) or r["setup"] != "A" or r["version"] not in ("v1", "v2")
            or r["slots_ms"] != TIMES or not all(slot(x) for x in r["slots_ms"])
            or type(r["peak_um"]) is not list or len(r["peak_um"]) != 2
            or not all(position(x) for x in r["peak_um"])):
        return False
    if status == "OVER":
        return position(r["lower_um"]) and slot(r["witness_ms"])
    return status != "OPEN" or slot(r["lead_ms"])


def reason(row, version):
    if version not in ("v1", "v2"):
        return "version"
    if len(row) != 8:
        return "fields"
    if not name_ok(row[0]):
        return "case"
    if row[1] != "A":
        return "setup"
    if row[2] != "um":
        return "unit"
    for t, s in zip(TIMES, row[3:]):
        if s == "?":
            continue
        if not (s.isascii() and s.isdecimal() and len(s) <= 4 and str(int(s)) == s and int(s) <= 1200):
            return "t" + str(t)
    return None


def witness_check(values, version, when, lower):
    """Check the cited observation itself. A correct global peak is insufficient."""
    i = TIMES.index(when)
    if values[i] is None or values[i] < 911 or lower != values[i] - 10:
        return "witness"
    if version == "v2" and any(v is not None and v >= 911 for v in values[:i]):
        return "earlier witness"
    return None


def meaning(args, result):
    row, version = args["row"], args["version"]
    name = row[0] if row and name_ok(row[0]) else None
    if result["case"] != name:
        return "case"
    why = reason(row, version)
    if why is not None or result["status"] == "REJECT":
        if why and result["status"] == "REJECT" and result["reason"] == why:
            return None
        return "refusal"
    if result["version"] != version:
        return "version"
    # Reduce by the largest reported number. No per-slot interval engine is called.
    values = [None if s == "?" else int(s) for s in row[3:]]
    m = max((n for n in values if n is not None), default=0)
    endpoints = [max(m-10, 0), 1200 if None in values else min(m+10, 1200)]
    if result["peak_um"] != endpoints:
        return "peak"
    expected = "OVER" if m >= 911 else "OPEN" if None in values or m >= 891 else "WITHIN"
    if result["status"] != expected:
        return "verdict"
    if expected == "OVER":
        return witness_check(values, version, result["witness_ms"], result["lower_um"])
    if expected == "OPEN":
        lead = values[TIMES.index(result["lead_ms"])]
        if lead is not None and lead <= 890:
            return "lead"
    return None


def inspect(request, reply):
    """None denotes a missing delivery in the replay. A malformed reply is discarded."""
    if not admissible(request):
        return "INVALID", "request"
    if reply is None:
        return "FAILED", "no delivery"
    if not keys(reply, "id", "result") or type(reply["id"]) is not str or not reply["id"]:
        return "DISCARD", "envelope"
    if reply["id"] != request["id"]:
        return "DISCARD", "id"
    if not shape(reply["result"]):
        return "DISCARD", "shape"
    why = meaning(request["args"], reply["result"])
    if why:
        return "DISCARD", why
    r = reply["result"]
    if r["status"] == "REJECT":
        return "DECLINED", r["reason"]
    return "ACCEPT", r["status"]


def call(request, timeout=5, runner=subprocess.run):
    if not admissible(request):
        return ("INVALID", "request"), None
    try:
        proc = runner([sys.executable, "-B", str(ROOT / "tool.py")],
                      input=json.dumps(request), text=True, capture_output=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired, UnicodeError):
        return ("FAILED", "invocation"), None
    if proc.returncode != 0:
        return ("FAILED", "exit"), None
    try:
        reply = decode(proc.stdout)
    except (ValueError, RecursionError):
        return ("DISCARD", "encoding"), None
    if reply is None:
        return ("DISCARD", "envelope"), None
    return inspect(request, reply), reply


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--live", action="store_true", help="one request on stdin, run the local tool")
    group.add_argument("--reveal", action="store_true", help="only after signing lab page 4")
    group.add_argument("--pair", action="store_true", help="inspect one request/reply pair on stdin")
    args = cli.parse_args()
    try:
        if args.live:
            decision, reply = call(decode(sys.stdin.read()))
            print(json.dumps(dict(decision=decision, delivery=reply)))
            return
        if args.pair:
            records = [decode(sys.stdin.read())]
        else:
            source = ROOT / ("challenge.json" if args.reveal else "practice.json")
            records = decode(source.read_text(encoding="utf-8"))
        for i, record in enumerate(records, 1):
            if not keys(record, "request", "reply"):
                raise ValueError("expected request and reply")
            print(i, *inspect(record["request"], record["reply"]))
    except (OSError, ValueError, RecursionError, TypeError):
        cli.error("Could not read a unique-key JSON record. No finding.")


if __name__ == "__main__":
    main()
