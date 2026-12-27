"""Public regression suite. The learner's reserved trial never belongs here."""
from copy import deepcopy
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
c = runpy.run_path(str(HERE / "client.py"))
s = runpy.run_path(str(HERE / "server.py"))


def expect(actual, wanted):
    if actual != wanted:
        raise AssertionError((actual, wanted))


def check():
    args = c["read"](HERE / "quay.json")
    previous = c["read"](HERE.parent / "Chapter25" / "practice.json")[0]
    skill = HERE / "alignment-review" / "SKILL.md"
    head, body = skill.read_text(encoding="utf-8").split("---\n")[1:]
    expect(head.startswith("name: " + skill.parent.name + "\ndescription: "), True)
    expect("assess_alignment" in body and (skill.parent / "references" / "slip.md").is_file(), True)
    for profile, decision, exposed, count in [
            ("observe", ["HELD", "policy"], [], 0),
            ("revoked", ["HELD", "revoked"], [c["NAME"]], 0),
            ("review", ["ACCEPT", "OVER"], [c["NAME"]], 1)]:
        r = c["run"](args, profile)
        expect(r["decision"], decision)
        expect(r["offered"], [c["NAME"]])
        expect(r["exposed"], exposed)
        expect(r["retrieval"], "unspent")
        sent = [e["request"] for e in r["events"]]
        expect([q["method"] for q in sent], ["server/discover", "tools/list"] + ["tools/call"] * count)
        expect(len({q["id"] for q in sent}), len(sent))
        expect("Quay" in json.dumps(sent), bool(count))
    good = r["events"][-1]["reply"]
    finding = good["result"]["structuredContent"]
    expect([finding[k] for k in ["peak_um", "witness_ms", "lower_um"]], [[930, 1200], 50, 904])
    for row, expected in [
            (dict(args, version="v3"), ["DECLINED", "version"]),
            (dict(args, row=["New", "A", "um", "890", "0", "0", "0", "0"]), ["ACCEPT", "WITHIN"]),
            (dict(args, row=["New", "A", "um", "890", "0", "?", "0", "0"]), ["ACCEPT", "OPEN"])]:
        expect(c["run"](row, "review")["decision"], expected)
    invalid = c["conduct"]({"row": args["row"]}, "review", None)
    expect((invalid["decision"], invalid["events"]), (["INVALID", "request"], []))

    check_reply = c["check_delivery"]
    late = previous["reply"]["result"]
    oak = previous["request"]["args"]
    expect(c["review"]["shape"](late), True)
    p1 = s["complete"]("P1", structuredContent=late, isError=False,
                       content=[dict(type="text", text=json.dumps(late))])
    expect(check_reply("P1", oak, p1), ("DISCARD", "earlier witness"))
    v1 = deepcopy(p1)
    v1["result"]["structuredContent"]["version"] = "v1"
    v1["result"]["content"][0]["text"] = json.dumps(v1["result"]["structuredContent"])
    expect(check_reply("P1", dict(oak, version="v1"), v1), ("ACCEPT", "OVER"))
    altered = deepcopy(good)
    altered["result"]["content"][0]["text"] = "{}"
    expect(check_reply(r["call_id"], args, altered), ("DISCARD", "copies"))
    altered = deepcopy(good)
    altered["result"]["resultType"] = "unknown"
    expect(check_reply(r["call_id"], args, altered), ("DISCARD", "result type"))
    del altered["result"]["resultType"]
    expect(check_reply(r["call_id"], args, altered), ("ACCEPT", "OVER"))

    def missing(msg):
        if msg["method"] == "tools/call":
            saved.append(s["handle"](msg))
            return None
        return s["handle"](msg)

    saved = []
    first = c["conduct"](args, "review", missing)
    second = c["conduct"](args, "review", lambda msg: saved[0] if msg["method"] == "tools/call"
                          else s["handle"](msg))
    expect(first["decision"], ["FAILED", "no delivery"])
    expect(first["call_id"] != second["call_id"], True)
    expect(second["decision"], ["DISCARD", "id"])
    expect(len(first["events"]), 3)
    expect(len(second["events"]), 3)

    def wrong_catalog(msg):
        out = deepcopy(s["handle"](msg))
        if msg["method"] == "tools/list":
            out["result"]["tools"][0]["inputSchema"]["required"].remove("version")
        return out

    expect(c["conduct"](args, "review", wrong_catalog)["decision"], ["STOP", "catalog"])
    req = c["request"]
    pipe = c["Pipe"]()
    try:
        malformed = req(1, "server/discover")
        del malformed["params"]["_meta"][c["NS"] + "clientCapabilities"]
        expect(pipe.exchange(malformed)["error"]["code"], -32602)
        old = req(2, "server/discover")
        old["params"]["_meta"][c["NS"] + "protocolVersion"] = "1900-01-01"
        err = pipe.exchange(old)["error"]
        expect((err["code"], err["data"]["supported"]), (-32022, [c["REV"]]))
        expect(pipe.exchange(req(3, "tools/call", name="retrieve", arguments=args))["error"]["code"], -32602)
        bad = pipe.exchange(req("B", "tools/call", name=c["NAME"], arguments={}))
        expect(check_reply("B", args, bad), ("TOOL_ERROR", "execution"))
        pipe.write(dict(jsonrpc="2.0", method="notifications/cancelled", params={"requestId": 4}))
        expect(pipe.exchange(req(5, "ping"))["id"], 5)
    finally:
        pipe.close()
    print("Chapter 26 verified stdio, grants, checked evidence, missing/late deliveries and version errors.")


if __name__ == "__main__":
    check()
