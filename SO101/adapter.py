"""Local teaching adapter for a single inline pair of scene observations. Run with --serve only from a stdio host."""
import argparse
from collections import deque
import json
from pathlib import Path
from queue import Queue
import runpy
import subprocess
import sys
from threading import Thread
from time import monotonic
from uuid import uuid4

HERE = Path(__file__).resolve().parent
calc = runpy.run_path(str(HERE.parent / "Chapter27" / "clearance.py"))
client = runpy.run_path(str(HERE.parent / "Chapter26" / "client.py"))
REV, NS = client["REV"], client["NS"]
scene = runpy.run_path(str(HERE / "scene.py"))
window = dict(type="object", required=list(scene["KEYS"]), additionalProperties=False,
              properties={k: dict(type="string",enum=["red","blue","green","white","unknown"])
                          for k in scene["KEYS"]})
schema = dict(type="object", required=["origin","views"], additionalProperties=False,
              properties={"origin": dict(type="string", enum=["synthetic","bench"]),
                          "views": dict(type="array",items=window,minItems=1,maxItems=2)})
TOOL = dict(name="review_pick", description="Review inline color windows only. No camera or device access.",
            inputSchema=schema, annotations=dict(readOnlyHint=True, openWorldHint=False,
                                                 destructiveHint=False, idempotentHint=True))


def validate(data):
    if (type(data) is not dict or set(data) != {"origin","views"}
            or data["origin"] not in ("bench","synthetic") or type(data["views"]) is not list
            or len(data["views"]) not in (1,2)):
        raise ValueError("Expected origin and one or two inline views only")
    for view in data["views"]:
        scene["inspect"](view)


def assess(data):
    validate(data)
    return dict(origin_as_declared=data["origin"], **scene["verdict"](*data["views"]))


recent = deque()


def rpc(msg):
    i = msg.get("id") if type(msg) is dict else None
    if type(i) not in (str, int):
        i = None

    def error(code, message, **extra):
        e = dict(code=code, message=message)
        if extra:
            e["data"] = extra
        return dict(jsonrpc="2.0", id=i, error=e)

    def ok(**kw):
        meta = {NS + "serverInfo": dict(name="scene-server", version="1.0")}
        return dict(jsonrpc="2.0", id=i, result=dict(resultType="complete", _meta=meta, **kw))

    def refused(text):
        return ok(isError=True, content=[dict(type="text", text=text)])

    if type(msg) is not dict or msg.get("jsonrpc") != "2.0" or type(msg.get("method")) is not str:
        return error(-32600, "Invalid request")
    if "id" not in msg:
        return None
    if i is None:
        return error(-32600, "Invalid id")
    p = msg.get("params")
    meta = p.get("_meta") if type(p) is dict else None
    if (type(meta) is not dict or type(meta.get(NS + "protocolVersion")) is not str
            or type(meta.get(NS + "clientCapabilities")) is not dict):
        return error(-32602, "Supply per-request metadata")
    version = meta[NS + "protocolVersion"]
    if version != REV:
        return error(-32022, "Unsupported protocol version", supported=[REV], requested=version)
    method = msg["method"]
    if method == "server/discover":
        return ok(supportedVersions=[REV], capabilities={"tools": {}})
    if method == "ping":
        return ok()
    if method == "tools/list":
        if "cursor" in p:
            return error(-32602, "Single page. Omit cursor.")
        return ok(tools=[TOOL])
    if method != "tools/call":
        return error(-32601, "Unknown method")
    if p.get("name") != TOOL["name"] or type(p.get("arguments", {})) is not dict:
        return error(-32602, "Expected review_pick and an arguments object")
    now = monotonic()
    while recent and now - recent[0] >= 1:
        recent.popleft()
    if len(recent) >= 12:
        return refused("Local rate limit. Wait one second.")
    recent.append(now)
    try:
        out = assess(p.get("arguments", {}))
    except ValueError as exc:
        return refused(str(exc))
    return ok(isError=False, structuredContent=out, content=[dict(type="text", text=json.dumps(out))])


def serve():
    while True:
        line = sys.stdin.buffer.readline(65537)
        if not line or len(line) > 65536:
            return
        try:
            r = rpc(calc["decode"](line.decode("utf-8")))
        except (ValueError, RecursionError):
            r = dict(jsonrpc="2.0", id=None, error=dict(code=-32700, message="Invalid JSON"))
        if r is not None:
            sys.stdout.buffer.write(json.dumps(r).encode("utf-8") + b"\n")
            sys.stdout.buffer.flush()


class Pipe(client["Pipe"]):
    """Keep the previous chapter's transport and replace its fixed child."""
    def __init__(self):
        self.p = subprocess.Popen([sys.executable, "-B", str(Path(__file__).resolve()), "--serve"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.lines = Queue()
        Thread(target=self.collect, daemon=True).start()


def exercise(data, allow, exchange):
    validate(data)
    record = dict(attempt=uuid4().hex, events=[], approval="reserved for reviewer")

    def ask(method, **kw):
        key = record["attempt"] + "-" + str(len(record["events"]) + 1)
        request = client["request"](key, method, **kw)
        request["params"]["_meta"][NS + "clientInfo"]["name"] = "scene-client"
        reply = exchange(request)
        record["events"].append(dict(request=request, reply=reply))
        failure, result = client["unpack"](key, reply)
        if failure:
            raise ValueError(str(failure))
        return result

    info = ask("server/discover")
    caps, revs = info.get("capabilities"), info.get("supportedVersions")
    if (type(revs) is not list or REV not in revs or type(caps) is not dict
            or type(caps.get("tools")) is not dict):
        raise ValueError("incompatible server")
    catalog = ask("tools/list")
    if catalog.get("tools") != [TOOL] or "nextCursor" in catalog:
        raise ValueError("changed catalog")
    if not allow:
        record["delivery"] = "HELD"
        return record
    result = ask("tools/call", name=TOOL["name"], arguments=data)
    if result.get("isError") is not False:
        raise ValueError("tool error")
    content = result.get("content")
    out = result.get("structuredContent")
    if (type(content) is not list or len(content) != 1 or type(content[0]) is not dict
            or content[0].get("type") != "text" or type(content[0].get("text")) is not str
            or type(out) is not dict or json.dumps(calc["decode"](content[0]["text"]), sort_keys=True)
            != json.dumps(out, sort_keys=True)):
        raise ValueError("conflicting copies")
    record["delivery"] = "RECEIVED / verify independently"
    return record


def main():
    p = argparse.ArgumentParser(description=__doc__)
    options = p.add_mutually_exclusive_group()
    options.add_argument("--serve", action="store_true")
    options.add_argument("--case", default="placed")
    options.add_argument("--file", type=Path)
    p.add_argument("--allow", action="store_true", help="allow one local assessment")
    p.add_argument("--trace", action="store_true")
    args = p.parse_args()
    if args.serve:
        return serve()
    try:
        if args.file:
            data = calc["decode"](args.file.read_text(encoding="utf8"))
        else:
            cases = calc["decode"]((HERE / "cases.json").read_text(encoding="utf8"))
            data = dict(origin="synthetic", views=cases[args.case])
        pipe = Pipe()
        try:
            record = exercise(data, args.allow, pipe.exchange)
        finally:
            pipe.close()
        if args.trace:
            print(json.dumps(record))
        else:
            print(record["delivery"])
            if args.allow:
                print(json.dumps(record["events"][-1]["reply"]["result"]["structuredContent"]))
    except (OSError, ValueError, RecursionError, KeyError) as e:
        p.error("No finding. " + str(e))


if __name__ == "__main__":
    main()
