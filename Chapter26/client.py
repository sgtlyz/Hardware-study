"""Local host exercise. No LLM, skill interpreter, registration or network access."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
from queue import Empty, Queue
import runpy
import subprocess
import sys
from threading import Thread
from uuid import uuid4

HERE = Path(__file__).resolve().parent
PREV = HERE.parent / "Chapter25"
review = runpy.run_path(str(PREV / "review.py"))
REV = "2026-07-28"
NS = "io.modelcontextprotocol/"
NAME = "assess_alignment"
PROFILES = {"observe": (False, False), "review": (True, True), "revoked": (True, False)}
EXPECTED = json.loads((PREV / "descriptor.json").read_text(encoding="utf-8"))
EXPECTED["outputSchema"]["type"] = "object"


def read(path):
    return review["decode"](Path(path).read_text(encoding="utf-8"))


def request(i, method, **params):
    meta = {NS + "protocolVersion": REV, NS + "clientCapabilities": {},
            NS + "clientInfo": dict(name="archive-client", version="1.0")}
    return dict(jsonrpc="2.0", id=i, method=method, params=dict(_meta=meta, **params))


def unpack(i, reply):
    if reply is None:
        return ("FAILED", "no delivery"), None
    if type(reply) is not dict or reply.get("jsonrpc") != "2.0":
        return ("DISCARD", "envelope"), None
    if reply.get("id") != i:
        return ("DISCARD", "id"), None
    if set(reply) == {"jsonrpc", "id", "error"}:
        e = reply["error"]
        if type(e) is dict and type(e.get("code")) is int and type(e.get("message")) is str:
            return ("RPC_ERROR", e["code"]), None
    r = reply.get("result")
    if set(reply) != {"jsonrpc", "id", "result"} or type(r) is not dict:
        return ("DISCARD", "envelope"), None
    if r.get("resultType", "complete") != "complete":
        return ("DISCARD", "result type"), None
    return None, r


def check_delivery(i, args, reply):
    problem, result = unpack(i, reply)
    if problem:
        return problem
    if result.get("isError") is True:
        return "TOOL_ERROR", "execution"
    if result.get("isError", False) is not False:
        return "DISCARD", "error flag"
    evidence = result.get("structuredContent")
    # Local policy for this pair. Other MCP tools can use different content blocks.
    blocks = result.get("content")
    try:
        if (type(blocks) is not list or len(blocks) != 1 or type(blocks[0]) is not dict
                or blocks[0].get("type") != "text"
                or json.dumps(review["decode"](blocks[0]["text"]), sort_keys=True)
                != json.dumps(evidence, sort_keys=True)):
            return "DISCARD", "copies"
    except (ValueError, KeyError, TypeError, RecursionError):
        return "DISCARD", "copies"
    return review["inspect"]({"id": i, "args": args}, {"id": i, "result": evidence})


def catalog(result):
    tools = result.get("tools")
    if type(tools) is not list or len(tools) != 1 or type(tools[0]) is not dict or "nextCursor" in result:
        return []
    t = tools[0]
    return [NAME] if all(t.get(k) == EXPECTED[k] for k in ("name", "inputSchema", "outputSchema")) else []


def conduct(args, profile, exchange):
    before, now = PROFILES[profile]
    tag = uuid4().hex
    record = dict(review=tag, profile=profile, args=deepcopy(args), protocol=REV,
                  offered=[], exposed=[], grant_at_call=now, call_id=None, events=[],
                  retrieval="unspent", owner="technician")

    def finish(decision):
        record["decision"] = list(decision)
        return record

    def send(msg):
        event = dict(request=deepcopy(msg))
        record["events"].append(event)
        try:
            event["reply"] = exchange(msg)
        except TimeoutError:
            event.update(reply=None, incident="timeout")
        except (ValueError, RecursionError, OSError):
            event.update(reply=None, incident="unusable transport")
        return event["reply"]

    if not review["admissible"]({"id": tag, "args": args}):
        return finish(("INVALID", "request"))
    for suffix, method in [("D", "server/discover"), ("L", "tools/list")]:
        i = tag + "-" + suffix
        problem, info = unpack(i, send(request(i, method)))
        if problem:
            return finish(problem)
        if suffix == "D":
            caps, versions = info.get("capabilities"), info.get("supportedVersions")
            if (type(caps) is not dict or type(caps.get("tools")) is not dict
                    or type(versions) is not list or REV not in versions):
                return finish(("STOP", "incompatible"))
    record["offered"] = catalog(info)
    record["exposed"] = record["offered"] if before else []
    if NAME not in record["offered"]:
        return finish(("STOP", "catalog"))
    if NAME not in record["exposed"] or not now:
        return finish(("HELD", "revoked" if before else "policy"))
    i = record["call_id"] = tag + "-C"
    reply = send(request(i, "tools/call", name=NAME, arguments=deepcopy(record["args"])))
    return finish(check_delivery(i, record["args"], reply))


class Pipe:
    """One known child, one outstanding request, one bounded line per reply."""
    def __init__(self):
        self.p = subprocess.Popen([sys.executable, "-B", str(HERE / "server.py")],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.lines = Queue()
        Thread(target=self.collect, daemon=True).start()

    def collect(self):
        while True:
            line = self.p.stdout.readline(65537)
            self.lines.put(line)
            if not line or len(line) > 65536:
                return

    def write(self, msg):
        line = json.dumps(msg, allow_nan=False).encode("utf-8") + b"\n"
        if len(line) > 65536:
            raise ValueError("oversize")
        self.p.stdin.write(line)
        self.p.stdin.flush()

    def exchange(self, msg):
        self.write(msg)
        try:
            line = self.lines.get(timeout=5)
        except Empty:
            try:
                self.write(dict(jsonrpc="2.0", method="notifications/cancelled",
                                params={"requestId": msg["id"], "reason": "deadline"}))
            except OSError:
                pass
            raise TimeoutError
        if not line:
            return None
        if len(line) > 65536 or not line.endswith(b"\n"):
            raise ValueError("framing")
        return review["decode"](line.decode("utf-8"))

    def close(self):
        try:
            self.p.stdin.close()
        except OSError:
            pass
        try:
            self.p.wait(timeout=2)
        except subprocess.TimeoutExpired:
            self.p.kill()
            self.p.wait()
        self.p.stdout.close()


def run(args, profile):
    pipe = Pipe()
    try:
        return conduct(args, profile, pipe.exchange)
    finally:
        pipe.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--profile", choices=PROFILES, default="observe")
    choice.add_argument("--compare", action="store_true", help="includes one allowed call")
    parser.add_argument("--file", type=Path, default=HERE / "quay.json")
    parser.add_argument("--trace", action="store_true", help="print full JSON records, including row")
    opts = parser.parse_args()
    try:
        args = read(opts.file)
    except (OSError, ValueError, RecursionError):
        parser.error("Expected one UTF-8 argument object with unique keys.")
    for profile in PROFILES if opts.compare else [opts.profile]:
        r = run(args, profile)
        if opts.trace:
            print(json.dumps(r, allow_nan=False))
        else:
            print(profile, "offered", len(r["offered"]), "exposed", len(r["exposed"]),
                  "calls", int(r["call_id"] is not None), "|", *r["decision"])
            if r["decision"][0] in ("ACCEPT", "DECLINED"):
                print(json.dumps(r["events"][-1]["reply"]["result"]["structuredContent"]))
            print("Retrieval unspent. Decision stays with the technician.")


if __name__ == "__main__":
    main()
