"""Read the three-coin balance log and compare the Chapter 07 designs."""
import argparse
import csv
import math
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
X = {"B": 75., "H": 150., "C": 112.5}
HEADER = ["setup", "point", "r_mm", "pass", "trials"]


def read(path):
    groups = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != HEADER:
            raise ValueError("Expected " + ",".join(HEADER))
        for row in rows:
            if None in row or None in row.values():
                raise ValueError("Malformed row")
            name, point, rad, visit, seq = (row[k] for k in HEADER)
            if (not name.strip() or point not in X or visit not in ("out","back")
                    or not rad.isdecimal() or int(rad) not in range(20,81,5)
                    or len(seq) != 3 or set(seq) - set("DUS")):
                raise ValueError(f"Invalid row at line {rows.line_num}")
            data = groups.setdefault(name, {})
            key = (point,int(rad),visit)
            if key in data:
                raise ValueError("Duplicate visit in "+name)
            data[key] = seq
    if not groups:
        raise ValueError("No recorded trials")
    return groups


def band(data, point):
    pool = {}
    for (p,r,_),letters in data.items():
        if point == p:
            pool[r] = pool.get(r,"") + letters
    downs = [r for r,s in pool.items() if set(s)=={"D"}]
    ups = [r for r,s in pool.items() if set(s)=={"U"}]
    if not downs or not ups:
        return None
    if max(downs) >= min(ups):
        return "CONFLICT"
    return max(downs),min(ups)


def analyze(data):
    bounds = {p: band(data,p) for p in X}
    present = {k[0] for k in data}
    result = dict(bands=bounds,shift=None,predict_C=None,offset=None,status="OPEN")
    if "CONFLICT" in bounds.values():
        result["status"] = "CONFLICT"
        return result
    b,h = bounds["B"],bounds["H"]
    if b is None or h is None:
        return result
    result["shift"] = (h[0]-b[1],h[1]-b[0])
    lo = max(3*b[0]-X["B"],3*h[0]-X["H"])
    hi = min(3*b[1]-X["B"],3*h[1]-X["H"])
    if lo>hi:
        result["status"]="MISMATCH"
        return result
    result["predict_C"]=((lo+X["C"])/3,(hi+X["C"])/3)
    if "C" in present:
        c=bounds["C"]
        if c is None:
            return result
        lo=max(lo,3*c[0]-X["C"])
        hi=min(hi,3*c[1]-X["C"])
    if lo>hi:
        result["status"]="MISMATCH"
    else:
        result["offset"]=(lo,hi)
        result["status"]="COMPATIBLE"
    return result


def rank(w, force=4., span=120., cover=20.):
    if not 0 <= w <= 1 or not math.isfinite(cover) or cover<=0:
        raise ValueError("Invalid weight or cover depth")
    model=runpy.run_path(str(HERE.parent/"Chapter07"/"screen.py"))["evaluate"]
    scores={}
    for label,t,g in [("T3",3,13),("T6",6,12.5)]:
        a=model("M",t,g,0,force,span)
        if a["outer"]<=cover+1e-9 and a["clearance"]>=1-1e-9 and a["worst_tip"]<=1+1e-9:
            scores[label]=w*a["mass"]/160+(1-w)*a["worst_tip"]
    return scores


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    files=p.add_mutually_exclusive_group()
    files.add_argument("--file",type=Path)
    files.add_argument("--challenge",action="store_true")
    p.add_argument("--weight",type=float,default=.7)
    p.add_argument("--force",type=float,default=4.)
    p.add_argument("--span",type=float,default=120.)
    p.add_argument("--cover",type=float,default=20.)
    a=p.parse_args()
    try:
        scores=rank(a.weight,a.force,a.span,a.cover)
        log=read(a.file or HERE/("challenge.csv" if a.challenge else "public.csv"))
    except (ValueError,OSError,csv.Error) as e:
        p.error(str(e))
    print("Surviving designs, lower score preferred",scores or "NONE")
    for name,data in log.items():
        print(name, analyze(data))
