"""Position-only kinematics using the SO-101 follower's new-calibration URDF."""
import argparse
from math import sin, cos, sqrt, isfinite, radians
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
JOINTS = ("shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll")
root = ET.parse(HERE / "so101_new_calib.urdf").getroot()


def numbers(node, key):
    return list(map(float, node.attrib[key].split()))


def rotate(v, axis, angle):
    """Right-handed elementary rotation."""
    i, j = (axis + 1) % 3, (axis + 2) % 3
    out = list(v)
    out[i] = cos(angle)*v[i] - sin(angle)*v[j]
    out[j] = sin(angle)*v[i] + cos(angle)*v[j]
    return out


chain, bounds = [], []
parent = "base_link"
for name in JOINTS + ("gripper_frame_joint",):
    joint = root.find(f"joint[@name='{name}']")
    if joint.find("parent").get("link") != parent:
        raise ValueError("discontinuous chain")
    parent = joint.find("child").get("link")
    origin = joint.find("origin")
    chain.append((numbers(origin, "xyz"), numbers(origin, "rpy")))
    if name in JOINTS:
        if numbers(joint.find("axis"), "xyz") != [0,0,1]:
            raise ValueError("axis convention changed")
        bounds.append(tuple(float(joint.find("limit").get(k)) for k in ("lower","upper")))


def position(q):
    """Five model radians to gripper_frame_link origin in base coordinates, metres."""
    if len(q) != 5 or not all(lo <= a <= hi for a,(lo,hi) in zip(q,bounds)):
        raise ValueError("model limits or joint count")
    v = [0.,0.,0.]
    for (offset, rpy), angle in reversed(list(zip(chain, list(q)+[0.]))):
        v = rotate(v, 2, angle)
        for axis, a in enumerate(rpy):
            v = rotate(v, axis, a)
        v = [x+d for x,d in zip(v, offset)]
    return v


def linear3(a,b):
    rows = [r[:] + [d] for r,d in zip(a,b)]
    for k in range(3):
        pivot = max(range(k,3), key=lambda i: abs(rows[i][k]))
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [v / rows[k][k] for v in rows[k]]
        for i in range(3):
            if i != k:
                rows[i] = [v-rows[i][k]*w for v,w in zip(rows[i],rows[k])]
    return [r[-1] for r in rows]


def solve(target, seed):
    """Damped least squares. No orientation, finger, obstacle or path constraints."""
    if len(target) != 3 or not all(isfinite(a) and abs(a) < 2 for a in target):
        raise ValueError("expected xyz in metres")
    q = list(seed)
    for _ in range(150):
        p = position(q)
        e = [a-b for a,b in zip(target,p)]
        if sqrt(sum(x*x for x in e)) <= .0005:
            return q
        cols = []
        for j in range(5):
            probe = q[:]
            h = 1e-6 if q[j]+1e-6 <= bounds[j][1] else -1e-6
            probe[j] += h
            cols.append([(a-b)/h for a,b in zip(position(probe),p)])
        a = [[sum(c[i]*c[j] for c in cols) + (.01**2 if i==j else 0)
              for j in range(3)] for i in range(3)]
        v = linear3(a,e)
        for i,c in enumerate(cols):
            dq = max(-.12, min(.12, sum(x*y for x,y in zip(c,v))))
            q[i] = max(bounds[i][0], min(bounds[i][1], q[i]+dq))
    raise ValueError("HOLD. No solution from this seed within 0.5 mm")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--deg", type=float, nargs=5, default=[0]*5, help="model angles or seed")
    p.add_argument("--xyz-mm", type=float, nargs=3)
    args = p.parse_args()
    q = list(map(radians,args.deg))
    try:
        if args.xyz_mm:
            q = solve([x/1000 for x in args.xyz_mm], q)
        print("MODEL ONLY. radians", [round(v,6) for v in q])
        print("gripper frame, mm", [round(1000*v,3) for v in position(q)])
    except ValueError as err:
        p.error(str(err))
