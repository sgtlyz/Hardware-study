"""Public geometry, adapter and boundary checks. No access to a reviewer's trial."""
from copy import deepcopy
from decimal import Decimal, ROUND_FLOOR, localcontext
from pathlib import Path
import json
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
engine = runpy.run_path(str(ROOT / "clearance.py"))
host = runpy.run_path(str(ROOT / "adapter.py"))


def require(ok, why):
    if not ok:
        raise AssertionError(why)


def check():
    cases = engine["decode"]((ROOT / "cases.json").read_text(encoding="utf8"))
    ref = {"A": ("OPEN", -289), "B": ("COVERED", 970), "C": ("COVERED", 611)}
    for name, expected in ref.items():
        out = engine["bound"](cases[name])
        require((out["finding"], out["gap_floor_hundredths_mm"]) == expected, name)
    n = 0
    with localcontext() as ctx:
        ctx.prec = 45
        for run in range(1, 43):
            for extra in range(13):
                length = run + extra
                for edge in (2, 6, 7, 9, 15, 21, 27, 34):
                    d = dict(cases["B"], run_min_mm=run, length_max_mm=length, edge_min_mm=edge)
                    reach = (Decimal(length)**2 / 4 - Decimal(run)**2 / 4).sqrt()
                    true_gap = Decimal(edge) - Decimal("2.5") - reach
                    got = engine["bound"](d)
                    require((got["finding"] == "COVERED") == (true_gap >= 5), str(d))
                    require(got["gap_floor_hundredths_mm"] ==
                            int((100 * true_gap).to_integral_value(rounding=ROUND_FLOOR)), "floor")
                    n += 1
    tie = dict(cases["A"], run_min_mm=6, length_max_mm=10, width_max_mm=2, edge_min_mm=11)
    require(engine["bound"](tie)["finding"] == "COVERED", "equality belongs to covered")
    require(engine["bound"](dict(tie, edge_min_mm=1))["finding"] == "OPEN", "sign before squaring")
    for invalid in ({}, dict(tie, required_mm=False), dict(tie, run_min_mm=11),
                    dict(tie, width_max_mm=0), dict(tie, edge_min_mm=12.0), dict(tie, file="abc")):
        try:
            engine["bound"](invalid)
        except ValueError:
            continue
        raise AssertionError("accepted invalid arguments")
    try:
        engine["decode"]('{"a":1,"a":2}')
    except ValueError:
        pass
    else:
        raise AssertionError("duplicate")
    cmd = [sys.executable, "-B", str(ROOT / "adapter.py"), "--case", "B", "--trace"]
    for allowed in (False, True):
        record = json.loads(subprocess.check_output(cmd + (["--allow"] if allowed else []), timeout=25))
        sent = [e["request"] for e in record["events"]]
        require([s["method"] for s in sent] ==
                ["server/discover", "tools/list"] + ["tools/call"] * int(allowed), "grants")
        require(all("arguments" not in s["params"] for s in sent[:2]), "disclosure")
        if allowed:
            out = record["events"][-1]["reply"]["result"]["structuredContent"]
            require(out["gap_floor_hundredths_mm"] == 970 and out["finding"] == "COVERED", "wire")
    q = host["client"]["request"]("r", "tools/call", name="move", arguments=tie)
    require(host["rpc"](q)["error"]["code"] == -32602, "actuation")
    q["params"]["name"] = "bound_span"
    q["params"]["arguments"] = {}
    require(host["rpc"](q)["result"]["isError"] is True, "malformed input")

    def stale(msg):
        reply = deepcopy(host["rpc"](msg))
        if msg["method"] == "tools/call":
            reply["id"] = "stale"
        return reply

    try:
        host["exercise"](tie, True, stale)
    except ValueError as e:
        require("DISCARD" in str(e), "wrong failure")
    else:
        raise AssertionError("old id attached")
    for asset in ["Project.md", "StudioReview.md", "Bench.html", "Build.pdf", "Trial.pdf",
                  "span-review/SKILL.md", "Log.csv", "Handoff.md", "Review.md"]:
        require((ROOT / asset).is_file(), asset)
    print(f"Chapter 27 checked {n} span bounds, three designs, edge cases and local MCP grants.")


if __name__ == "__main__":
    check()
