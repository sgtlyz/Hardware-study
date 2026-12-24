"""Independent screens for the Project 01 mock-up. No geometry or hardware is driven."""
from pathlib import Path
import argparse
import csv
import math

# Teaching data only. E in N/mm^2, density in g/cm^3.
STOCK = {"M": (70000., 2.70), "P": (2500., 1.20)}
HEAD = ["case","stock","t_mm","gap_mm","angle_deg","force_N","span_mm"]
ALIGN = math.degrees(math.atan2(200,150))
HALF = math.degrees(math.asin(23/250))


def evaluate(stock, t, gap, angle, force=4., span=120.):
    if stock not in STOCK or not all(math.isfinite(x) for x in (t,gap,angle,force,span)):
        raise ValueError("Unknown stock or nonfinite value")
    if not (2 <= t <= 10 and 2 <= gap <= 18 and 0 <= angle <= 90 and
            0 <= force <= 8 and 50 <= span <= 130):
        raise ValueError("Case outside the declared teaching range")
    E,rho = STOCK[stock]
    # Over this quadrant the post's projection along the link is in [150,250].
    # Whenever it can meet the long edge it is clear of all three bores.
    a=math.radians(angle)
    side=abs(200*math.cos(a)-150*math.sin(a))
    axial=gap-10
    d=max(side-23,axial)
    pose="touch" if abs(d)<1e-9 else ("overlap" if d<0 else "separate")
    area=320*30-3*math.pi*4**2
    volume=area*t
    mass=volume*rho/1000
    tip=4*force*span**3/(E*30*t**3)
    stress=6*force*span/(30*t**2)
    worst_tip=tip*(t/(t-.2))**3
    worst_space=axial-.4-.3-.6
    outer=gap+t+.4+.2+.6
    # Worst-case tests of distinct states. Do not mix the coupon load into a sweep.
    passed=worst_space>=1-1e-9 and outer<=20+1e-9 and worst_tip<=1+1e-9
    return dict(side=side,pose=pose,volume=volume,mass=mass,tip=tip,stress=stress,
                worst_tip=worst_tip,clearance=worst_space,outer=outer,
                verdict="KEEP" if passed else "REVISE",
                small_slope_warning=worst_tip/span>.05)


def read(path):
    cases={}
    with Path(path).open(encoding="utf-8-sig",newline="") as f:
        rows=csv.DictReader(f)
        if rows.fieldnames != HEAD:
            raise ValueError("Expected columns "+", ".join(HEAD))
        for row in rows:
            name=row["case"]
            if None in row or None in row.values() or not name.strip() or name in cases:
                raise ValueError("Invalid case on line "+str(rows.line_num))
            cases[name]=evaluate(row["stock"],*(float(row[k]) for k in HEAD[2:]))
    if not cases:
        raise ValueError("Empty case file")
    return cases


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    inputs=parser.add_mutually_exclusive_group()
    inputs.add_argument("--challenge",action="store_true")
    inputs.add_argument("--file",type=Path)
    opts=parser.parse_args()
    path=opts.file or Path(__file__).with_name("challenge.csv" if opts.challenge else "public.csv")
    try:
        cases=read(path)
    except (ValueError,OSError,csv.Error) as err:
        parser.error(str(err))
    print("One nominal pose and three separate screens. All lengths in mm.")
    for name,r in cases.items():
        print(f"{name:12} {r['pose']:8} mass={r['mass']:6.2f} g   nominal tip={r['tip']:.3f}   "
              f"root={r['stress']:.2f} MPa")
        print(f"             minimum gap={r['clearance']:.2f}   outer={r['outer']:.2f}   "
              f"worst tip={r['worst_tip']:.3f}   {r['verdict']}")
        if r["small_slope_warning"]:
            print("             Large displacement flag. Revisit the linear model.")
