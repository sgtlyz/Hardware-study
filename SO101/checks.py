"""Offline acceptance checks. No motor, camera, network or third-party packages."""
import csv
import json
import math
import runpy
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    return runpy.run_path(str(HERE / name))


def check():
    model, scene, arm, api = map(load, ("model.py","scene.py","cycle.py","adapter.py"))
    # The added lecture calculations share only the URDF and the original replay data.
    drills = load("drills.py")
    poses = [model["solve"]([.28,.05,.12], list(map(math.radians, seed)))
             for seed in ([0]*5,[10,-20,10,5,80])]
    origins = [drills["check_columns"](q) for q in poses]
    assert max(max(errors) for _, _, errors in origins) < 1e-7
    assert round(math.dist(origins[0][0],origins[1][0])*1000, 4) == .4097
    marks = [drills["forward"](q,[.02,0,0])[0] for q in poses]
    assert round(math.dist(*marks)*1000, 4) == 24.7026
    for offset in ([0]*3, [.01,-.02,.03]):
        assert len(drills["forward"](poses[0],offset)[1]) == 5
    subprocess.run([sys.executable, "-B", str(HERE/"drills.py")],
                   check=True, stdout=subprocess.PIPE)

    def reject(fn,*args):
        try:
            fn(*args)
        except ValueError:
            return
        raise AssertionError("Expected an explicit hold")

    pos, solve = model["position"],model["solve"]
    assert math.dist(pos([0]*5), [.391361,-.000009,.226470]) < 2e-6
    target = [.28,.05,.12]
    a,b = (solve(target,seed) for seed in [[0]*5,list(map(math.radians,[10,-20,10,5,80]))])
    assert all(math.dist(pos(q),target)<.0005 for q in (a,b))
    assert abs(a[-1]-b[-1]) > 1.2
    reject(solve,[1.,0.,0.],[0]*5)
    reject(pos,[0.,0.,0.,0.,7.])
    # A positive pan turns about negative base z at the pan joint.
    u,v,z = pos([math.pi/2,0,0,0,0])
    assert abs(u-.0388263)<.00001 and abs(v+.3525257)<.00001 and abs(z-.22647)<.00001

    cases = json.loads((HERE/"cases.json").read_text())
    for key,views in cases.items():
        out = scene["verdict"](*views)
        assert not out["motion_authorized"]
        assert out["finding"] == {"left":"REVIEW","right":"REVIEW","placed":"CHECK_VIDEO"}.get(key,"HOLD")
    labels = dict(red=(200,30,30),white=(230,233,239),green=(31,170,22),blue=(20,36,189))
    view = cases["left"][0]
    def pixel(x,y):
        index = min(range(9),key=lambda k:math.dist((x,y),locations[k]))
        return labels[view[scene["KEYS"][index]]]
    locations = [(x*400,y*300) for x,y in scene["CENTERS"]]
    assert scene["sample"](400,300,pixel)==view
    reject(scene["inspect"],dict(view,extra="red"))
    reject(api["assess"],dict(origin="bench",views=[view],port="serial"))
    reject(api["assess"],dict(origin="bench",views=[dict(view,A=123)]))
    for grant in [False,True]:
        cmd=[sys.executable,"-B",str(HERE/"adapter.py"),"--trace"]
        reply=json.loads(subprocess.check_output(cmd+(["--allow"] if grant else []),timeout=14))
        calls=[e for e in reply["events"] if e["request"]["method"]=="tools/call"]
        assert len(calls)==int(grant)
        if grant:
            out = calls[0]["reply"]["result"]["structuredContent"]
            assert out["finding"]=="CHECK_VIDEO" and out["motion_authorized"] is False

    station = load("station.py")
    assert station["select"](cases["right"][0],["a","b"]) == ("B","b")
    assert station["select"](cases["left"][0],["a","b"]) == ("A","a")
    for key in ["empty","two","shifted","covered","occupied"]:
        reject(station["select"],cases[key][0],["a","b"])
    reject(station["select"],cases["left"][0],["same","same"])

    record = arm["synthetic"]()
    fields = arm["FIELDS"]
    def run(mode):
        class Fake:
            elapsed = 0.
            q = record["poses"]["rest"].copy()

            def get_observation(self):
                if mode == "late":
                    self.elapsed += .11
                if mode == "drift":
                    self.q[fields[0]] = 4
                return self.q.copy()

            def send_action(self,goal):
                self.q = goal.copy()
                if mode == "clip":
                    self.q[fields[0]] += .1
                return self.q.copy()

            def wait(self,n):
                self.elapsed += n

        sim = Fake()
        log = []
        status = arm["run_once"](sim,record,"A","toy",
                    lambda: mode!="release" or sim.elapsed<.15,log,lambda:sim.elapsed,sim.wait)
        assert len(log)==129 and status=="CHECK VIDEO" and log[-1]["phase"]=="verify"
    run("normal")
    for mode in ["clip","late","release","drift"]:
        reject(run,mode)
    reject(arm["plan"],record,"B","toy")
    reject(arm["plan"],record,"A","stale")
    record["poses"]["grasp"][fields[0]] = 3
    reject(arm["plan"],record,"A","toy")
    record["poses"]["grasp"][fields[0]] = float("nan")
    reject(arm["plan"],record,"A","toy")

    with (HERE/"Parts.csv").open(encoding="utf8") as f:
        data = list(csv.DictReader(f))
    def totals(rows):
        return tuple(sum(Decimal(r[k])*int(r["qty"]) for r in rows)
                     for k in ("unit_low_usd","unit_high_usd"))
    def amount(rows,*prices):
        assert totals(rows)==tuple(map(Decimal,prices))
    amount([r for r in data if r["basis"]=="upstream"],"121.94","121.94")
    amount([r for r in data if r["group"]=="arm"],"149.94","194.94")
    main = [r for r in data if r["group"] not in {"option","board"}]
    board = [r for r in data if r["group"]=="board"]
    amount(board,"30.00","85.00")
    amount(main+board,"261.84","407.84")
    amount(main+board+[r for r in data if r["group"]=="option" and r["id"]=="camera"],"281.84","447.84")
    amount(main,"231.84","322.84")
    amount(main+[r for r in data if r["group"]=="option" and r["id"]=="camera"],"251.84","362.84")
    amount([r for r in data if r["group"]!="board" and (r["group"]!="option" or r["id"]!="camera")],"250.04","354.04")
    reviews = (HERE/"Reviews.md").read_text(encoding="utf8")
    for i in range(1,7):
        assert reviews.count(f"## Review {i}\n")==1
    for i in range(28):
        readme=(HERE.parent/f"Chapter{i:02}"/"README.md").read_text(encoding="utf8")
        n=next(n for n,c in enumerate((4,8,13,19,23,27),1) if i<=c)
        assert f"../SO101/Reviews.md#review-{n}" in readme
    for stem,tag,n in [("Arm","slide",14),("Lab","head",6)]:
        assert (HERE/(stem+".tex")).read_text(encoding="utf8").count(chr(92)+tag+"{")==n
        pdf = (HERE/(stem+".pdf")).read_bytes()
        assert pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:]
    print("SO-101 offline checks passed. 28 handoffs, budgets, FK/IK, nine scenes, grants, mocked cycle and refusals.")


if __name__ == "__main__":
    check()
