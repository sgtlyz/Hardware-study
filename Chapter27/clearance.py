"""Bound one free span, in whole millimetres. No device access or release decision."""
import argparse
import json
from math import isqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FIELDS = ("run_min_mm", "length_max_mm", "edge_min_mm", "anchor_max_mm",
          "width_max_mm", "required_mm")
NAME = "bound_span"
SCHEMA = {
    "type": "object", "required": list(FIELDS), "additionalProperties": False,
    "properties": {key: {"type": "integer", "minimum": 0 if key == "anchor_max_mm" else 1,
                         "maximum": 10000} for key in FIELDS}
}


def decode(text):
    def unique(items):
        obj = dict(items)
        if len(obj) != len(items):
            raise ValueError("duplicate key")
        return obj

    def bad(_):
        raise ValueError("non-finite number")
    return json.loads(text, object_pairs_hook=unique, parse_constant=bad)


def validate(data):
    if type(data) is not dict or set(data) != set(FIELDS):
        raise ValueError("supply exactly the six fields in cases.json")
    for key in FIELDS:
        value = data[key]
        lo = SCHEMA["properties"][key]["minimum"]
        if type(value) is not int or not lo <= value <= 10000:
            raise ValueError(key + " must be a whole mm integer in the documented range")
    if data["length_max_mm"] < data["run_min_mm"]:
        raise ValueError("impossible span: maximum length is below minimum run")


def bound(data):
    validate(data)
    d, length, edge, anchor, width, need = (data[k] for k in FIELDS)
    radicand = length**2 - d**2
    base = 2 * (edge - anchor) - width
    room = base - 2 * need
    enough = room >= 0 and room**2 >= radicand
    # g = (base - sqrt(radicand))/2. Round DOWN in hundredths of a mm.
    scaled = 2500 * radicand
    ceiling = 1 + isqrt(scaled - 1) if scaled else 0
    return dict(scope="one span / model only",
                finding="COVERED" if enough else "OPEN",
                twice_base_mm=base, radicand_mm2=radicand,
                gap_floor_hundredths_mm=50 * base - ceiling)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--case", choices=list("ABC"))
    group.add_argument("--file", type=Path, help="one argument object from a local file")
    options = parser.parse_args()
    try:
        if options.file:
            cases = {"custom": decode(options.file.read_text(encoding="utf-8"))}
        else:
            cases = decode((HERE / "cases.json").read_text(encoding="utf-8"))
            if options.case:
                cases = {options.case: cases[options.case]}
        for label, data in cases.items():
            result = bound(data)
            print(json.dumps(dict(case=label, arguments=data, result=result)))
    except (ValueError, KeyError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
