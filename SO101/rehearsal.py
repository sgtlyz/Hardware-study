"""Replay the tabletop pick with a synthetic operator, arm and video witness."""
import argparse
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
station = runpy.run_path(str(HERE / "station.py"))
cycle = station["preview"]["cycle"]
scene = station["scene"]


class ToyArm:
    """A software echo. Only the separate witness can say where the cube ended up."""
    def __init__(self, route, bad_start):
        self.now = 0.
        self.q = route["poses"]["rest"].copy()
        if bad_start:
            self.q["shoulder_pan.pos"] = 6.

    def get_observation(self):
        return self.q.copy()

    def send_action(self, target):
        self.q = target.copy()
        return self.q.copy()

    def wait(self, seconds):
        self.now += seconds


def trial(view, approval, *, bad_start=False):
    """The paper operator names the station independently, or withholds approval."""
    log = []
    try:
        pad, key = station["select"](view, ["left", "right"])
    except ValueError as exc:
        return None, "HOLD. " + str(exc), log
    route = cycle["synthetic"]()
    if key == "right":
        route["station"] = "B"
        for phase in ("above", "approach", "grasp", "lift"):
            route["poses"][phase]["shoulder_pan.pos"] *= .5
    arm = ToyArm(route, bad_start)
    try:
        result = cycle["run_once"](arm, route, pad, "toy", lambda: approval == pad,
                                   log, lambda: arm.now, arm.wait)
    except ValueError as exc:
        result = str(exc)
    return pad, result, log


def main(ask=False):
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf8"))
    print("SYNTHETIC / no ports, hardware or physical evidence")
    print("Operator choices:", "your paper decisions" if ask else "scripted for this replay")
    # Only the operator and reviewer have these separate records.
    witness = {"left": "DELIVERY: fully inside for 2 s", "right": "MISS: resting on rim"}
    after = cases["placed"][-1]
    for key, choice in (("left", "A"), ("right", "B")):
        view = cases[key][0]
        if ask:
            print("Before:", view)
            choice = input("Permit this toy route? A, B or Enter to hold > ").strip().upper()
        pad, result, log = trial(view, choice)
        print(pad, "permit", choice or "none", "/", result,
              "/", sum("sent" in row for row in log), "mock commands")
        if result == "CHECK VIDEO":
            print("  Final joint reading", log[-1]["measured"])
            print("  After image", scene["verdict"](view, after)["finding"],
                  "/ separate film record", witness[key])

    print("Challenge: predict the effect of covering one registration mark.")
    if ask:
        input("Record your prediction, then press Enter to reveal. ")
    print("Three scripted refusals follow.")
    hidden = dict(cases["right"][0], nw="unknown")
    for label, view, approval, fault in [
            ("B with covered NW mark", hidden, "B", False),
            ("A without permission", cases["left"][0], None, False),
            ("A with bad first reading", cases["left"][0], "A", True)]:
        _, result, log = trial(view, approval, bad_start=fault)
        print(label, "/", result, "/", sum("sent" in row for row in log), "mock commands")
        if fault:
            print("  Preserved first row", log[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ask", action="store_true", help="decide the two toy permits yourself")
    main(parser.parse_args().ask)
