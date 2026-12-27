"""One operation for a private local pipe. Modern MCP teaching subset only."""
from collections import deque
import json
from pathlib import Path
import runpy
import sys
import time

PREV = Path(__file__).resolve().parents[1] / "Chapter25"
assess = runpy.run_path(str(PREV / "tool.py"))["assess_alignment"]
TOOL = json.loads((PREV / "descriptor.json").read_text(encoding="utf-8"))
TOOL["outputSchema"]["type"] = "object"
TOOL["annotations"] = dict(readOnlyHint=True, destructiveHint=False,
                           idempotentHint=True, openWorldHint=False)
REV = "2026-07-28"
NS = "io.modelcontextprotocol/"
LIMIT = 65536
calls = deque()


def parse(line):
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate key")
        return obj

    def bad(_):
        raise ValueError("non-finite constant")

    return json.loads(line.decode("utf-8"), object_pairs_hook=unique, parse_constant=bad)


def problem(i, code, message, **data):
    error = dict(code=code, message=message)
    if data:
        error["data"] = data
    return dict(jsonrpc="2.0", id=i, error=error)


def complete(i, **values):
    meta = {NS + "serverInfo": dict(name="archive-server", version="1.0")}
    return dict(jsonrpc="2.0", id=i, result=dict(resultType="complete", _meta=meta, **values))


def tool_error(i, message):
    return complete(i, isError=True, content=[dict(type="text", text=message)])


def handle(msg):
    if type(msg) is not dict:
        return problem(None, -32600, "Expected one request")
    i = msg.get("id")
    if type(i) not in (int, str):
        i = None
    method = msg.get("method")
    if msg.get("jsonrpc") != "2.0" or type(method) is not str:
        return problem(i, -32600, "Invalid request")
    if "id" not in msg:
        return None  # Notifications receive no reply. Work here is synchronous.
    if i is None:
        return problem(None, -32600, "Invalid request id")
    p = msg.get("params")
    meta = p.get("_meta") if type(p) is dict else None
    if (type(meta) is not dict or type(meta.get(NS + "protocolVersion")) is not str
            or type(meta.get(NS + "clientCapabilities")) is not dict):
        return problem(i, -32602, "Supply protocolVersion and clientCapabilities in _meta")
    rev = meta[NS + "protocolVersion"]
    if rev != REV:
        return problem(i, -32022, "Unsupported protocol version", supported=[REV], requested=rev)
    if method == "server/discover":
        return complete(i, supportedVersions=[REV], capabilities={"tools": {}})
    if method == "ping":
        return complete(i)
    if method == "tools/list":
        if "cursor" in p:
            return problem(i, -32602, "Catalog fits on one page. Omit cursor.")
        return complete(i, tools=[TOOL])
    if method != "tools/call":
        return problem(i, -32601, "Method not found")
    if p.get("name") != TOOL["name"]:
        return problem(i, -32602, "Unknown tool")
    now = time.monotonic()
    while calls and now - calls[0] >= 1:
        calls.popleft()
    if len(calls) >= 12:
        return tool_error(i, "Local call limit. Wait one second.")
    calls.append(now)
    args = p.get("arguments", {})
    if type(args) is not dict:
        return problem(i, -32602, "Expected an arguments object")
    if (set(args) != {"row", "version"} or type(args["version"]) is not str
            or type(args["row"]) is not list or not all(type(v) is str for v in args["row"])):
        return tool_error(i, "Supply exactly a string version and a row of strings.")
    # REJECT is a successful, evidence-bearing branch of this particular contract.
    result = assess(args["row"], args["version"])
    return complete(i, structuredContent=result, isError=False,
                    content=[dict(type="text", text=json.dumps(result, separators=(",", ":")))])


def main():
    source = sys.stdin.buffer
    while True:
        line = source.readline(LIMIT + 1)
        if not line or len(line) > LIMIT:
            return
        try:
            response = handle(parse(line))
        except (ValueError, RecursionError):
            response = problem(None, -32700, "Invalid JSON")
        if response is not None:
            sys.stdout.buffer.write(json.dumps(response, allow_nan=False).encode("utf-8") + b"\n")
            sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
