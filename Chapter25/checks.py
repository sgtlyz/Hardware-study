"""Chapter 25 regression checks. Run after the independent trial."""
from pathlib import Path
import itertools
import json
import runpy
import subprocess
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent


def check():
    def require(ok, note):
        if not ok:
            raise ValueError("Archive tool: " + note)

    before = {p: p.read_bytes() for p in HERE.glob("*.json")}
    review = runpy.run_path(str(HERE / "review.py"))
    serve = runpy.run_path(str(HERE / "tool.py"))["serve"]
    inspect, call, decode = (review[k] for k in ("inspect", "call", "decode"))
    read = lambda name: decode((HERE / (name + ".json")).read_text(encoding="utf8"))
    public, trial = read("practice"), read("challenge")
    results = [
        "DISCARD earlier witness", "ACCEPT OVER", "ACCEPT OVER", "ACCEPT OPEN",
        "DECLINED version", "FAILED no delivery", "DISCARD id", "DISCARD shape",
        "ACCEPT WITHIN", "INVALID request",
        "ACCEPT OVER", "DISCARD witness", "DISCARD earlier witness", "ACCEPT OVER",
        "FAILED no delivery", "DISCARD id", "DISCARD lead", "DECLINED version",
    ]
    require([" ".join(inspect(**pair)) for pair in public+trial] == results, "paper replies")
    descriptor = read("descriptor")
    require(set(descriptor["inputSchema"]["required"]) == {"row", "version"}
            and len(descriptor["outputSchema"]["oneOf"]) == 4, "descriptor")
    request = read("request")
    verdict, reply = call(request, timeout=20)
    require(verdict == ("ACCEPT", "OVER") and reply["result"]["witness_ms"] == 25,
            "local process")
    for slot in [False, True, "25", 25.0, [], {}, None, 17]:
        edited = dict(reply["result"], witness_ms=slot)
        require(inspect(request, dict(reply, result=edited)) == ("DISCARD", "shape"),
                "invalid witness type")
    for key, value, why in [("case", "Bay", "case"), ("version", "v1", "version"),
                            ("peak_um", [901, 1200], "peak"), ("lower_um", 902, "witness"),
                            ("command", "fetch", "shape")]:
        altered = dict(reply["result"], **{key: value})
        require(inspect(request, dict(reply, result=altered)) == ("DISCARD", why), key)

    def never(*args, **kwargs):
        raise ValueError("Invalid request went to the child")

    for bad in [{}, dict(request, id=""), dict(request, args={"row": []}),
                dict(request, args=dict(request["args"], path="extra")),
                dict(request, args=dict(version="v2", row=[False]))]:
        require(call(bad, runner=never) == (("INVALID", "request"), None), "admission")
    for row, why in [([], "fields"), (["3", "A", "um"]+["0"]*5, "case"),
                     (["R", "B", "um"]+["0"]*5, "setup"), (["R", "A", "mm"]+["0"]*5, "unit"),
                     (["R", "A", "um", "0", "01", "0", "0", "0"], "t25")]:
        req = dict(id="New", args=dict(row=row, version="v2"))
        require(inspect(req, serve(req)) == ("DECLINED", why), "refusal")
    for word in ["", "9.1", "١", "-0", "1201", "1"*5000, "11\n"]:
        req = dict(id="New", args=dict(row=["R", "A", "um"]+["0"]*4+[word], version="v1"))
        require(inspect(req, serve(req)) == ("DECLINED", "t100"), "token")

    def no_return(*args, **kwargs):
        raise subprocess.TimeoutExpired("tool", 5)

    require(call(request, runner=no_return)[0] == ("FAILED", "invocation"), "deadline")
    for code, body, reason in [(1, json.dumps(reply), "FAILED exit"), (0, "null", "DISCARD envelope"),
                               (0, '{"id":"first","id":"second"}', "DISCARD encoding"),
                               (0, '{"id":', "DISCARD encoding")]:
        runner = lambda *a, **kw: SimpleNamespace(returncode=code, stdout=body)
        require(" ".join(call(request, runner=runner)[0]) == reason, "delivery error")

    checked = choices = 0
    for slots in itertools.product(("?", "0", "890", "891", "910", "911", "1200"), repeat=5):
        row = ["Fresh", "A", "um", *slots]
        hits = [i for i, s in enumerate(slots) if s in ("911", "1200")]
        leads = [i for i, s in enumerate(slots) if s in ("891", "910", "?")]
        expected = "OVER" if hits else "OPEN" if leads else "WITHIN"
        for v in ("v1", "v2"):
            req = dict(id=str(checked), args=dict(row=row, version=v))
            delivered = serve(req)
            require(inspect(req, delivered) == ("ACCEPT", expected), "reference response")
            checked += 1
            for i in hits or leads:
                edited = delivered["result"].copy()
                if hits:
                    edited.update(witness_ms=i*25, lower_um=int(slots[i])-10)
                else:
                    edited.update(lead_ms=i*25)
                label = inspect(req, dict(delivered, result=edited))
                permitted = not hits or v == "v1" or i == hits[0]
                require((label[0] == "ACCEPT") == permitted, "permitted evidence")
                choices += 1
    for args, subset in [([], public), (["--reveal"], trial)]:
        lines = subprocess.check_output([sys.executable, "-B", str(HERE/"review.py"), *args],
                                        text=True).splitlines()
        require(lines == [str(i)+" "+" ".join(inspect(**pair)) for i, pair in enumerate(subset, 1)],
                "public and reserved CLI")
    require(before == {p: p.read_bytes() for p in HERE.glob("*.json")}, "fixture mutation")
    print(f"Chapter 25 checked {checked} calls, {choices} evidence choices, failures and live CLI.")


if __name__ == "__main__":
    check()
