"""One tool, one JSON request per process. No retrieval or action interface."""
import importlib.util
import json
from pathlib import Path
import sys


def _load_engine():
    # Pin the dependency to the adjacent course folder, never to a client argument.
    src = Path(__file__).resolve().parents[1] / "Chapter24" / "assess.py"
    spec = importlib.util.spec_from_file_location("archive24", src)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.assess


_engine = _load_engine()


def assess_alignment(row, version):
    """A caller invokes this function after validating the two arguments."""
    if type(version) is not str or type(row) is not list or not all(type(x) is str for x in row):
        raise TypeError("Expected a string version and an array of strings")
    return _engine(row, version=version, builder="north")


def unique(items):
    obj = {}
    for key, value in items:
        if key in obj:
            raise ValueError("duplicate key")
        obj[key] = value
    return obj


def serve(request):
    if type(request) is not dict or set(request) != {"id", "args"}:
        raise ValueError("envelope")
    if type(request["id"]) is not str or not request["id"]:
        raise ValueError("id")
    args = request["args"]
    if type(args) is not dict or set(args) != {"version", "row"}:
        raise ValueError("arguments")
    return {"id": request["id"], "result": assess_alignment(**args)}


if __name__ == "__main__":
    try:
        data = json.loads(sys.stdin.read(), object_pairs_hook=unique)
        reply = serve(data)
    except (ValueError, TypeError, RecursionError):
        print("Invalid call", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(reply, separators=(",", ":")))
