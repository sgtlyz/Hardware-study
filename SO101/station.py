"""Offline route preview from a fixed photograph. Never opens a serial port."""
from pathlib import Path
import argparse
import csv
import runpy

HERE = Path(__file__).resolve().parent
scene = runpy.run_path(str(HERE/"scene.py"))
preview = runpy.run_path(str(HERE/"preview.py"))


def select(view, paths):
    if len(paths)!=2 or paths[0]==paths[1]:
        raise ValueError("provide separate paths for stations A and B")
    proposal = scene["verdict"](view)
    station = proposal["proposed_station"]
    if proposal["finding"]!="REVIEW" or station not in ("A","B"):
        raise ValueError("scene registration, occupancy or color")
    return station, paths[0 if station=="A" else 1]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("photo",type=Path)
    p.add_argument("A",type=Path)
    p.add_argument("B",type=Path)
    p.add_argument("revision")
    args = p.parse_args()
    try:
        labels = scene["from_photo"](args.photo)
        print(labels)
        station,path = select(labels,[args.A.resolve(),args.B.resolve()])
        record = preview["load"](path,station,args.revision)
        samples = preview["cycle"]["plan"](record,station,args.revision)[3]
        print("REVIEW ONLY",station,path.name,args.revision,len(samples),"samples")
        print("Verify file identity, scene and sweep independently. No motion authorized.")
    except (ValueError,OSError,ImportError,csv.Error) as err:
        p.error("HOLD. " + str(err))
