"""Run with Python 3 from any directory. No network, packages or notebook execution."""
import csv
import hashlib
import json
import math
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_files():
    folders = sorted(ROOT.glob("Chapter[0-9][0-9]"))
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    docs = list(ROOT.glob("*.md"))
    intro = (ROOT / "Chapter00" / "Introduction.tex").read_text(encoding="utf-8")
    titles = re.findall(r"\\courseitem\{(\d\d)\}\{([^{}]+)\}", intro)
    require([n for n, _ in titles] == [f"{i:02}" for i in range(1,28)], "Chapter order")
    previous = -1
    for n, title in titles:
        pos = index.find(n + " · " + title.replace("--", "–"))
        require(pos > previous, f"Course map disagrees at {n}")
        previous = pos
    illustrations = {}
    for folder in folders:
        require(folder.name + "/README.md" in index, "Missing from index: " + folder.name)
        docs.extend(folder.glob("*.md"))
        credits = (folder / "README.md").read_text(encoding="utf-8")
        for file in folder.glob("*.tex"):
            pdf = file.with_suffix(".pdf").read_bytes()
            require(pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:], str(file))
            source = file.read_text(encoding="utf-8")
            for asset in re.findall(r"\\(?:photo|includegraphics)(?:\[[^\]]*\])?\{([^}]+)\}", source):
                if not asset.startswith("#"):
                    photo = folder / asset
                    require(photo.is_file(), "Missing photo: " + asset)
                    if "{beamer}" in source:
                        # Flag intentional callbacks for review without failing the course build.
                        digest = hashlib.sha256(photo.read_bytes()).digest()
                        where = f"{file.relative_to(ROOT)} ({asset})"
                        if digest in illustrations:
                            print(f"Review repeated photo: {illustrations[digest]} and {where}")
                        illustrations[digest] = where
                        if f"]({asset})" not in credits:
                            print(f"Check the README photo credit and local link: {where}")
        for file in folder.glob("*.ipynb"):
            cells = json.loads(file.read_text(encoding="utf-8"))["cells"]
            for cell in cells:
                if cell["cell_type"] == "code":
                    compile("".join(cell["source"]), str(file), "exec")
    print(f"{len(illustrations)} distinct lecture image files.")
    for lab in ("Workshop","SO101","MotorBoard"):
        docs.extend((ROOT / lab).rglob("*.md"))
    for doc in docs:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            dest = doc.parent / unquote(link.split("#")[0])
            require(dest.is_file(), f"Broken link in {doc.name}: {link}")
    print(f"{len(folders)} course folders checked. Local links, PDF markers, images and Python syntax OK.")


def check_measurement():
    """Independent circuit predictions. Loads and track values in kOhm."""
    for theta, load, target in [(90, 100, 72), (60, 200, 54)]:
        x = theta / 180
        measured = 180*x*load/(load + 100*x*(1-x))
        require(math.isclose(measured, target), "Recorder loading")
    ticks = math.ceil(1.04 * math.log(90/.25) / .26)
    require(ticks == 24, "Acquisition from either rail")

    def third(v1, v2):
        r = (v1-v2)/(v2/33-v1/100)
        return (v1 + r*v1/100)*10/(10+r)

    corners = [third(1.889+i, 1.729+j) for i in (-.002,.002) for j in (-.002,.002)]
    require(math.floor(10000*(min(corners)-.002)) == 13287, "Third reading lower bound")
    require(math.ceil(10000*(max(corners)+.002)) == 13504, "Third reading upper bound")
    with (ROOT / "Chapter01" / "trial3.csv").open(encoding="utf-8", newline="") as stream:
        observations = list(csv.DictReader(stream))
    require([(row["box"], float(row["load_kohm"]), float(row["reading_V"])) for row in observations]
            == [("C",10,1.338), ("D",10,1.125)], "Sealed readings")
    print("Chapter 01 loading, acquisition and held-out interval OK.")


def check_sampling():
    """Check the Chapter 04 clocks without resampling the recorded data."""
    folder = ROOT / "Chapter04"

    def angle(f, t, phase=0):
        return 90 + 2 * math.cos(2 * math.pi * f * t + phase)

    def score(rows, f, nominal=None):
        e = [y - angle(f, t if nominal is None else n / nominal) for n, t, y in rows]
        return math.sqrt(sum(x*x for x in e)/len(e)), max(map(abs, e))

    expected = {
        "A": ((.01812, .02917), (.01812, .02917)),
        "B": ((1.98555, 4.01600), (.01725, .02897)),
        "C": ((.16256, .37147), (.01743, .02839)),
    }
    for label, rate in (("A", 50), ("B", 60), ("C", 50)):
        with (folder / f"run_{label}.csv").open(encoding="utf-8-sig", newline="") as src:
            rows = [(int(r["n"]), float(r["t_s"]), float(r["angle_deg"]))
                    for r in csv.DictReader(src)]
        require([r[0] for r in rows] == list(range(rate+1)), f"Index in run {label}")
        require(all(a[1] < b[1] for a,b in zip(rows, rows[1:])), "Nonmonotone clock")
        offset = max(abs(t - n/rate) for n,t,_ in rows)
        require(offset <= (.000600 if label == "C" else 5e-10), "Clock error")
        for f, target in zip((8,42), expected[label]):
            require(all(abs(x-y) < .0000051 for x,y in zip(score(rows, f), target)),
                    f"Score mismatch in {label} at {f} Hz")
        if label == "C":
            for f in (8,42):
                rms, peak = score(rows, f, 50)
                require(abs(rms-.13665) < .000005 and abs(peak-.31756) < .000005,
                        "Scheduled clock comparison")
            html = (folder / "Sampling.html").read_text(encoding="utf-8")
            excerpt = json.loads(html.split("const logRows=",1)[1].split(";",1)[0])
            require(excerpt == [list(row) for row in rows[:6]], "Stale virtual lab data")
        else:
            require(all(abs(angle(42,n/rate)-angle(342,n/rate)) < 1e-9
                        for n,_,_ in rows), "Common aliases on both ideal grids")
    phase = math.pi/6
    require(all(abs(angle(8,n/50,phase)-angle(42,n/50,-phase)) < 1e-9
                for n in range(51)), "Phase reversal")
    for m in (1, 2, 3):
        lower = 8 / (.95**-2-1)**(1/(2*m))
        upper = 42 / (.10**-2-1)**(1/(2*m))
        require((lower <= upper) == (m == 3), "Feasible filter order")
    for f, target in ((8,.95578), (42,.52635), (292,.08869)):
        require(abs(1 / math.sqrt(1+(f/26)**2) - target) < .000005, "RC gain")
    print("Chapter 04 acquisition times, alias pairs, residuals and filter checks OK.")


def check_judgment():
    """Recompute the two classroom scores and audit both lists from the source data."""
    folder = ROOT / "Chapter02"
    case = (folder / "Calibration.tex").read_text(encoding="utf-8")
    table = [[int(v) for v in line.split("\\")[0].split("&")]
             for line in case.splitlines() if re.match(r"^\d+ & ", line)]
    require([r[0] for r in table] == [15, 45, 75, 105, 120], "Fixture angles")
    for i, avg, spread in [(1, 2, 0), (4, 4 / 3, 4)]:
        readings = [r[i:i+3] for r in table]
        error = sum(abs(y-r[0]) for r, ys in zip(table, readings) for y in ys)
        require(math.isclose(error/15, avg), "Installation error")
        require(max(max(ys)-min(ys) for ys in readings) == spread, "Mount spread")

    html = (folder / "Review.html").read_text(encoding="utf-8")
    rows = json.loads(html.split("const runs=", 1)[1].split(";", 1)[0])
    paper = (folder / "Review.md").read_text(encoding="utf-8")
    require([row[0] for row in rows] == [f"R{i}" for i in range(1, 7)], "Trial IDs")
    for name, a, b, c, d, actual in rows:
        check = "missing" if d is None else str(d)
        ref = f"+{actual}" if actual else "0"
        line = f"| {name} | {a} → {b} | {c} → {check} | {ref} |"
        require(line in paper, f"Offline table differs at {name}")

    def actions(use_block, threshold):
        out = []
        for _, a, b, c, d, _ in rows:
            if use_block and None in (c, d):
                out.append("repeat")
            else:
                change = b-a - (d-c if use_block else 0)
                out.append("flag" if change >= threshold else "skip")
        return out

    require(actions(False, 2) == "flag flag skip flag flag skip".split(), "Raw list")
    require(actions(True, 2) == "skip flag flag flag repeat skip".split(), "Block list")
    require(actions(False, 5) == ["skip"]*6, "Strict raw list")
    require(actions(True, 5) == ["skip"]*4 + ["repeat", "skip"], "Strict block list")
    require([row[-1] for row in rows] == [0, 4, 4, 0, 4, 0], "Audit reference")
    print("Chapter 02 installation scores, trial data and inspection lists OK.")


def check_technique():
    """Run the companion's calculations and compare to independently specified cases."""
    import runpy
    module = runpy.run_path(str(ROOT / "Chapter02" / "replay.py"))
    calibrate, trial = module["calibrate"], module["trial"]
    require((calibrate(77, 47), calibrate(77, 43)) == (75, 79), "R3 endpoints")
    require((calibrate(78, 45), calibrate(78, 45, 67)) == (78, 75), "Scale error")
    require(math.isclose(calibrate(71.5, 46.5, 66.5), 70), "Fresh offset")
    for angle in (45, 65):
        require(trial(angle) == ((angle, angle), (angle, angle)), "Fit points")
    require(trial(75)[1] == (73, 77), "Unchanged endpoint")
    require(all(math.isclose(value, target) for value, target in
                zip(trial(70)[1], (70-5/6, 70+5/6))), "Held-out angle")
    require(calibrate(74, 44) == calibrate(78, 48) == 75, "Private comparison")
    require(math.isclose(trial(73)[1][1]-73, 224/150), "Reachable test angle")
    print("Chapter 02 calibration and independent angle OK.")


def check_calibration_lecture():
    """Check the lecture's numerical claims against the model and the original case."""
    from statistics import mean, stdev
    folder = ROOT / "Chapter02"
    slides = (folder / "CalibrationSlides.tex").read_text(encoding="utf-8")
    case = (folder / "Calibration.tex").read_text(encoding="utf-8")
    require(slides.count(r"\slide{") + 1 == 38, "Lecture and study guide slide count")
    # Compare the printed precision with the independently calculated values.
    def printed(number, places):
        value = f"{number:.{places}f}"
        require(value + r"\degx" in slides, f"Missing calibrated value {value}")

    for t in (.5, 1.5):
        printed(.1*math.sqrt(1+(1-t)**2+t*t), 3)
    printed(math.sqrt(2*.4**2), 3)
    printed(math.sqrt(2*(.4**2+.6**2)), 3)
    printed(28*8/150, 3)
    for installations in (1, 3):
        printed(math.sqrt(1.5**2/installations + .5**2/12), 2)
    groups = [list(map(float, row.split("&")[1:5])) for row in case.splitlines()
              if re.match(r"^[ABC] & \d+\.\d+ &", row)]
    means = list(map(mean, groups))
    require(means == [73.5, 75, 76.5], "Independent installation means")
    printed(stdev(means) / math.sqrt(len(means)), 3)
    printed(stdev(means) * math.sqrt(1+1/len(means)), 2)

    # New bench on slides 37 and 38, with reference angles of 30 and 60 degrees.
    def endpoint(low, high, y):
        return 30 + (y-low)*30/(high-low)

    require((endpoint(31, 64, 75), endpoint(29, 59, 73)) == (70, 74), "New bench")
    predicted = 29 + (65-30)*(59-29)/30
    require(math.isclose(65.2-predicted, 4*.3), "Independent check must fail")
    print("Chapter 02 sensitivity, uncertainty, replication and transfer exercise OK.")


def check_signals():
    import runpy
    module = runpy.run_path(str(ROOT / "Chapter03" / "signals.py"))
    smooth = module["smooth"]
    require(smooth([1, 2, 3, 4], 3) == [None, None, 2, 3], "Window timing")
    for speed, label, expected in [(10,"A",[6]*5), (10,"B",[6,2,-2,-6,-10]),
                                   (2,"B",[7.6,5.2,2.8,.4,-2])]:
        rows = [r for r in module["replay"](speed) if r[0] == label]
        require([r[1] for r in rows] == [0,10,20,30,40], "Motion clock")
        require([r[4] for r in rows] == expected, "Reversal " + label)
    for hz, error in [(20,0), (50,.6)]:
        means = smooth(module["vibration"](hz), 5)[4:]
        require(abs(max(abs(y-10) for y in means)-error) < 1e-10, "Periodic noise")
    print("Chapter 03 glitches, reversals, latency and frequency response OK.")


def check_handoff():
    import runpy
    m = runpy.run_path(str(ROOT / "Chapter04" / "handoff.py"))
    rows, extra = m["read"]("fixture.csv"), m["read"]("extra.csv")
    for records, expected in ((rows, [8,42]), (rows+extra, [42])):
        offset, check, series, peak = m["assess"](records)
        require(abs(offset-2) <= m["LIMIT"] and abs(check-70) <= m["LIMIT"], "Controls")
        require([f for f in peak if peak[f] <= m["LIMIT"]] == expected, "Model selection")
        require(max(abs(q-m["predict"](58,t)) for t, _, q in series) <= m["LIMIT"],
                "Outside the candidate class")
    for invalid in (rows[1:], [rows[0], dict(rows[1], voltage_V="0")]+rows[2:],
                    rows + [rows[-1]], rows[:2]):
        try:
            m["assess"](invalid)
        except ValueError:
            continue
        raise ValueError("Replay accepted a bad record.")
    print("Studio I controls, independent test, ambiguity and rejection cases OK.")


def check_needs():
    """Reproduce the score reversal, interval boundaries and independent cases."""
    import runpy
    folder = ROOT / "Chapter05"
    replay = runpy.run_path(str(folder / "review.py"))
    public = replay["read"](folder / "public.csv")
    challenge = replay["read"](folder / "challenge.csv")
    require(len(public) == 10 and len(challenge) == 4, "Trial counts")
    expected = {
        "Drive": ([299, 302, 300, 300, 299], [160, 120], 5, "FAIL"),
        "Yield": ([294, 307, 292, 146, 223], [60, 75], 3, "PASS"),
    }
    for name, (positions, delays, arrivals, outcome) in expected.items():
        rows = [(r, v) for r, v in public if r["controller"] == name]
        require([r["trial"] for r, _ in rows] == list("ABCDE"), name + " scripts")
        require([int(r["x_mm"]) for r, _ in rows] == positions, name + " coordinates")
        require(sum(v["old"] for _, v in rows) == arrivals, name + " old score")
        require([v["R1"] for _, v in rows[:3]] == ["PASS"] * 3, name + " reaches")
        require([int(r["off_ms"])-int(r["release_ms"]) for r, _ in rows[3:]] == delays,
                name + " delays")
        require(all(v["R2"] == outcome and v["R3"] == "PASS" for _, v in rows[3:]),
                name + " release decisions")
    observed = {r["trial"]: (v["R1"], v["R2"], v["R3"], v["overall"])
                for r, v in challenge}
    require(observed == {"F": ("-", "PASS", "FAIL", "FAIL"),
                         "G": ("-", "OPEN", "PASS", "OPEN"),
                         "H": ("OPEN", "-", "-", "OPEN"),
                         "J": ("-", "PASS", "OPEN", "OPEN")}, "Independent review")
    probe = dict(public[-1][0], release_ms="600")
    evaluate = replay["evaluate"]
    for delay, status in [(75,"PASS"), (76,"OPEN"), (85,"OPEN"), (86,"FAIL")]:
        require(evaluate(dict(probe, off_ms=str(600+delay)))["R2"] == status,
                "Deadline at " + str(delay))
    for end, status in [(682,"OPEN"), (683,"FAIL")]:
        require(evaluate(dict(probe, off_ms="", logged_to_ms=str(end)))["R2"] == status,
                "Missing off event")
    for bad in (dict(probe, off_ms="599"), dict(probe, restart_ms="700"),
                dict(probe, release_ms=""), dict(probe, logged_to_ms="3000")):
        try:
            evaluate(bad)
        except ValueError:
            continue
        raise ValueError("Invalid event record accepted")
    # Enumerate individual placements instead of reusing the derived inequality.
    def marks(p):
        return [h for h in range(0, 301)
                if all(p+20 <= x-30 and x <= 240 for x in (h-4, h+4))]
    require(marks(170) == list(range(224, 237)) and not marks(185), "Desk layout")
    print("Chapter 05 layout, score reversal, coverage, interruption and restart checks OK.")



def check_structure():
    import runpy
    folder = ROOT / "Chapter06"
    model = runpy.run_path(str(folder / "model.py"))
    solve = model["solve"]
    public = model["read"](folder / "public.csv")
    challenge = model["read"](folder / "challenge.csv")
    require(set(public) == {"level","incline","aligned","upright","slide","outward","end"},
            "Chapter 06 public cases")
    require(set(challenge) == {"empty","loaded","loose","between","inward"},
            "Chapter 06 challenge cases")

    def close(value, target, label, tol=1e-6):
        require(value is not None and math.isclose(value, target, abs_tol=tol), label)

    for name, expected in {
        "level": dict(T=6, tau=.9, PG=4, PC=1, Q=0, U=.36),
        "outward": dict(PC=4-.9/.31, Q=2, s=.010),
        "incline": dict(Q=2, PG=2*math.sqrt(3), PC=2.560),
        "slide": dict(s=-.01, Q=0, PC=2.529, N=0),
        "aligned": dict(T=1, arm=0, PC=2.4, PG=2.4, Q=3.2, U=.01),
        "upright": dict(PC=1.853, PG=0, Q=4),
        "end": dict(PC=1.950, N=1, Q=0, s=-.015),
        "empty": dict(PC=-1, reduction=3),
        "loaded": dict(PC=3, reduction=3),
        "loose": dict(T=0, tau=0, PC=2.4),
        "between": dict(tau=.021, N=.064, s=-.015),
        "inward": dict(Q=-.4, PC=2.523),
    }.items():
        r = (public if name in public else challenge)[name]
        for key, value in expected.items():
            close(r[key], value, name + " " + key, .00051)
        require((r["PG"] is None) == (name in ("outward","inward")), name+" feasibility")
        require((r["reduction"] is None) == (r["s"] != 0), name+" common radius")

    # Independent energy derivative via the law of cosines, radians throughout.
    def energy(a, length):
        span = math.sqrt(.25**2 + .15**2 - 2*.25*.15*math.cos(a-math.atan2(4,3)))
        return 25*max(span-length/1000, 0)**2

    step = 1e-6
    for i in range(1, 90):
        a = math.radians(i)
        for rest in (80, 120, 201):
            derivative = (energy(a+step,rest)-energy(a-step,rest))/(2*step)
            for w in (0., 2.75, 4., 8.25):
                r = solve(i, w, "free", None, rest)
                close(r["tau"], -derivative, "Torque sign")
                close((r["PC"]-w*math.cos(a))*(.3+r["s"]), derivative, "Moment equilibrium")
                close(r["N"]-200*r["s"], w*math.sin(a), "Radial equilibrium")
                require(r["s"] >= -.015 and r["N"] >= 0, "Stop direction")
                close(r["N"]*(r["s"]+.015), 0, "Contact complementarity")
    # External forces on the frame at the vertical free-slider pose.
    tip_hold = public["end"]["PC"]
    spring_x = public["end"]["T"]*3/math.sqrt(10)
    spring_y = spring_x/3
    close(spring_x-tip_hold, 1.755, "Frame pin x", .00051)
    close(spring_y-4, -2.765, "Frame pin y", .00051)
    close(.200*spring_x - .150*spring_y, .285*tip_hold, "Moment at the frame")
    first = math.degrees(math.asin(.75))
    for delta, state in [(-.001,"free"),(0,"touching"),(.001,"lower stop")]:
        require(solve(first+delta,4,"free",None)["state"] == state, "First contact")
    for args in [(91,4), (0,-1), (0,math.nan), (0,3,"free",5),
                 (0,3,"held",15), (0,3,"held",-15), (30,3,"held",0,-1)]:
        try:
            solve(*args)
        except ValueError:
            continue
        raise ValueError("Accepted invalid fixture settings")
    with (ROOT / "Chapter05" / "public.csv").open(encoding="utf-8") as f:
        trial = [r for r in csv.DictReader(f) if r["trial"]=="D" and r["controller"]=="Yield"]
    require([[r[k] for k in ("release_ms","off_ms","restart_ms","logged_to_ms")]
             for r in trial] == [["600","660","","2000"]], "Command replay D")
    print("Chapter 06 geometry, spring energy, stop contact, unseen cases and trial D OK.")



def check_materials():
    import runpy
    from collections import Counter
    folder = ROOT / "Chapter07"
    geom = runpy.run_path(str(folder / "cad" / "profiles.py"))
    calc = runpy.run_path(str(folder / "screen.py"))

    def close(x, answer, label, tol=1e-6):
        require(math.isclose(x, answer, abs_tol=tol), label)

    # Check the geometry files in the package, including edge reuse across the shell.
    for name, dims in geom["PARTS"].items():
        path = folder / "cad" / name
        dx = path.with_suffix(".dxf").read_text(encoding="ascii")
        st = path.with_suffix(".step").read_text(encoding="ascii")
        require(dx == geom["dxf"](*dims) and st == geom["step"](name,*dims),
                name + " export differs from source")
        expected = {"Frame": (2, 10, 272996.814), "Link": (3, 12, 56695.221),
                    "Post": (1, 4, 2010.619)}[name]
        close(geom["volume"](*dims), expected[2], name + " nominal volume", .00051)
        require(dx.splitlines().count("CIRCLE") == expected[0], name+" DXF circles")
        obj = dict(re.findall(r"^(#\d+)=(.+);$",st,re.M))
        refs = lambda s: re.findall(r"#\d+",s)
        select = lambda kind: [k for k,v in obj.items() if v.startswith(kind+"(")]
        require(all(i in obj for i in refs(st)), name+" unresolved STEP reference")
        require(len(select("MANIFOLD_SOLID_BREP")) == len(select("CLOSED_SHELL")) == 1,
                name+" STEP solid count")
        faces = refs(obj[select("CLOSED_SHELL")[0]])
        require(len(set(faces)) == expected[1] and set(faces) == set(select("ADVANCED_FACE")),
                name+" surface count")
        uses = Counter()
        for f in faces:
            for b in refs(obj[f])[:-1]:
                loop = obj[refs(obj[b])[0]]
                vertices = []
                for oe in refs(loop):
                    e = refs(obj[oe])[0]
                    a,z,_ = refs(obj[e])
                    forward = obj[oe].endswith(".T.)")
                    vertices.append((a,z) if forward else (z,a))
                    uses[e,forward] += 1
                require(all(v[1] == w[0] for v,w in zip(vertices,vertices[1:]+vertices[:1])),
                        name+" open face loop")
        require(all(uses[e,True] == uses[e,False] == 1 for e in select("EDGE_CURVE")),
                name+" unpaired edge")
        require(len(select("CYLINDRICAL_SURFACE")) == 2*expected[0],name+" analytic bores")

    p = calc["read"](folder/"public.csv")
    c = calc["read"](folder/"challenge.csv")
    require(list(p) == ["start","cross","end","spaced","raised","thin","tall","revision"],
            "Chapter 07 public cases")
    require(list(c) == ["just","flush","thicker","moved","short"],"Chapter 07 challenge cases")
    require([k for k,v in {**p, **c}.items() if v["verdict"] == "KEEP"] ==
            ["revision","just","short"], "Material screening")
    require([p[k]["pose"] for k in ("start","cross","end")] ==
            ["separate","overlap","separate"] and c["flush"]["pose"]=="touch", "Sweep")
    close(p["revision"]["mass"],76.538549,"T3 weight")
    close(p["revision"]["worst_tip"],.599750,"T3 tip")
    close(c["moved"]["tip"],.929947,"Moved nominal",.0005)
    close(c["moved"]["worst_tip"],1.144,"Moved bound",.0005)
    close(p["spaced"]["clearance"],.7,"Short gap")
    close(p["raised"]["outer"],20.2,"Raised cover")
    close(6*math.pi*8**2,1206.372,"Overlap volume",.00051)
    close(150*(-1.235)-200*(-3.705),555.75,"Frame moment")
    close((20*5+20*30)/40,17.5,"Pad centre")
    for i in range(901):
        a=i/10
        # Intersect the circle with the nearest point on the finite rectangle.
        q=math.radians(a-calc["ALIGN"])
        distance=math.hypot(max(250*math.cos(q)-310,0),max(abs(250*math.sin(q))-15,0))
        require((calc["evaluate"]("M",6,2,a)["pose"]=="overlap") == (distance<8),
                "Sweep mismatch at "+str(a))
    for sign in (-1,1):
        require(calc["evaluate"]("M",6,2,calc["ALIGN"]+sign*calc["HALF"])["pose"]=="touch",
                "Tangent pose")
    for g in [12.2,12.3,12.5,12.8,12.9]:
        keep=calc["evaluate"]("M",6,g,12)["verdict"]=="KEEP"
        require(keep == (12.3<=g<=12.8),"T6 interval")
    # Independent virtual-work integral and a fresh load.
    trial=calc["evaluate"]("P",7.6,12.7,34,3.7,95)
    I=30*7.6**3/12
    f=lambda x: 3.7*(95-x)**2/(2500*I)
    close(trial["tip"],95*(f(0)+4*f(47.5)+f(95))/6,"Independent compliance")
    for args in [("M",0,13,60),("P",6,2,91),("Q",3,12,0),("M",3,math.nan,0)]:
        try:
            calc["evaluate"](*args)
        except ValueError:
            continue
        raise ValueError("Bad case accepted")
    print("Chapter 07 CAD references, loops, 901 poses, contact, bending and tolerances OK.")



def check_tradeoffs():
    import runpy
    import tempfile
    folder = ROOT / "Chapter08"
    mod = runpy.run_path(str(folder / "review.py"))
    rank, analyze, read = mod["rank"],mod["analyze"],mod["read"]
    p = read(folder/"public.csv")
    c = read(folder/"challenge.csv")
    demo = analyze(p["demo"])
    require(demo["shift"] == (15,35) and demo["predict_C"] == (42.5,52.5), "B/H prediction")
    require({n:analyze(r)["status"] for n,r in c.items()} ==
            {"demo":"COMPATIBLE","sticky":"OPEN","reversed":"CONFLICT","changed":"MISMATCH"},
            "Independent balance cases")
    require(analyze(c["demo"])["offset"] == (22.5,45.),"K interval")
    for k in range(0,64):
        # Generate signs independently with a moment in N mm, one coin weighing 0.02 N.
        trials={}
        for point,x in mod["X"].items():
            for r in range(20,81,5):
                torque=.06*r-.02*x-.02*k
                trials[(point,r,"out")]=("DDD" if torque<-.04 else "UUU" if torque>.04 else "SSS")
        out=analyze(trials)
        require(out["status"]=="COMPATIBLE" and out["offset"][0]<=k<=out["offset"][1],
                "Lost offset at "+str(k))
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/"test.csv"
        for bad in ["a,B,30,out,D","a,B,30,out,DDD\na,B,30,out,DDD",
                    "a,C,31,out,UUU","a,B,30,back,XSD","a,H,30,back,SSS,extra"]:
            f.write_text(",".join(mod["HEADER"])+"\n"+bad+"\n",encoding="utf-8")
            try:
                read(f)
            except ValueError:
                continue
            raise ValueError("Malformed visit accepted")
    for w,win in [(.35,"T6"),(.526,"T6"),(.527,"T3"),(.70,"T3")]:
        scores=rank(w)
        require(min(scores,key=scores.get)==win,"Preference reversal")
    require(list(rank(.7,cover=19))==["T3"] and list(rank(.7,6,130))==["T6"]
            and not rank(.7,6,130,19),"Feasibility before preference")
    center=math.atan2(100,75)
    half=math.asin(11.5/125)
    for sign,y in [(-1,111.21),(1,127.77)]:
        a=center+sign*half
        require(abs(100*math.cos(a)-75*math.sin(a)+sign*11.5)<1e-8 and
                abs(150*math.sin(a)-y)<.01,"Post geometry")
    for paper in ("A4","Letter"):
        src=(folder/("Pattern"+paper+".tex")).read_text(encoding="utf-8")
        require("(-90,-7.5) rectangle (155,7.5)" in src and "(75,100)" in src,
                "Build pattern scale")
    print("Chapter 08 limits, beam geometry, 64 independent offsets and review cases OK.")


def check_modeling():
    import runpy
    import subprocess
    import sys
    folder = ROOT / "Chapter09"
    program = folder / "model.py"
    mod = runpy.run_path(str(program))
    read, join, rows = mod["read"], mod["join"], mod["summarize"]
    bounds, compare, diff = mod["bounds"], mod["compare"], mod["differences"]
    train = read(folder / "public.csv")
    extra = read(folder / "challenge.csv")
    require(list(train) == list(extra) == ["spare"], "Spare setup name")
    require({k[0] for k in train["spare"]} == {"B", "H"} and
            {k[0] for k in extra["spare"]} == {"C"}, "Separate the held-out station")
    data = join(train, extra)["spare"]
    bh, c = rows(data, "BH"), rows(data, "C")
    require(rows(train["spare"], "BH") == bh and len(train["spare"]) == 13 and
            len(extra["spare"]) == 7, "Never edit a training record")
    require(bounds(bh, 3) == ("BOUNDED", 33, 57) and
            bounds(bh+c, 3) == ("BOUNDED", 40.5, 57), "Spare bounds")
    require(compare(c, 39, 3) == "FAIL C50" and compare(c, 52, 3).startswith("consistent")
            and compare(c, 39, 0).startswith("consistent"), "Conditional rejection")
    require(diff(39, 52, 3) == [(50, "hold", "D"), (55, "U", "hold")]
            and not diff(39, 39, 3), "Disagreement grid")
    require(c[2][3] == {"out":"SSS", "back":"USS"} and c[2][4]=="UNRESOLVED",
            "Preserve the lone U")
    old = read(ROOT / "Chapter08" / "challenge.csv")
    demo = rows(old["demo"], "BH")
    require(bounds(demo, 3) == ("BOUNDED", 18, 42) and
            bounds(rows(old["demo"], "BHC"), 3) == ("BOUNDED", 25.5, 42),
            "Demo release bounds")
    require(bounds(demo, 15)[0]=="CONFLICT" and bounds(demo, 14.5)[0]=="BOUNDED",
            "Equality is a predicted hold")
    for name in ("reversed", "changed"):
        require(bounds(rows(old[name], "BHC"), 0)[0]=="CONFLICT", "Conflict at f=0")
    v = {("B",35,"out"):"DDD", ("B",35,"back"):"UUU"}
    require(bounds(rows(v, "B"), 0)[0]=="DISPUTED", "Opposite visits")
    v[("B",35,"out")] = "SSS"
    require(bounds(rows(v, "B"), 0)[0]=="OPEN", "Unresolved settings are inconclusive")
    require(bounds(rows({("H",50,"out"):"DDD"}, "H"), 3) == ("OPEN",3,math.inf),
            "One-sided bound")
    for invalid in ({"wrong": extra["spare"]}, train, {"spare": data}):
        try:
            join(train, invalid)
        except ValueError:
            continue
        raise ValueError("Invalid test file joined")
    for x in (75,112.5,150):
        for r in range(20,81,5):
            for k in range(-10,76):
                for f in (0,1.5,3,7.5,15):
                    # Compare moments in N mm using an exactly representable weight.
                    moment = .09375*r - .03125*x - .03125*k
                    limit = .03125*f
                    expected = "hold" if abs(moment)<=limit else ("U" if moment>0 else "D")
                    require(mod["predict"](3*r-x,k,f)==expected, "Release sign or equality")
    require(150**2-75**2+3*(55**2-30**2)==23250, "Inertia increment")
    require(abs(mod["ratio"](12000)-1.4642)<.00005, "Timing illustration")
    time = mod["interval"]
    b = time((0,1),(6,7),60)
    h = time((0,1),(9,10),60)
    require(math.isclose(h[0]/b[1],8/7) and math.isclose(h[1]/b[0],2)
            and time((0,1),None,60) is None, "Event bracket and missing crossing")
    for func,args in [(time,((0,1),(2,3),0)),(time,((1,3),(2,4),60)),
                      (mod["ratio"],(-1,)),(mod["predict"],(20,0,-1)),
                      (mod["predict"],(20,math.nan,5))]:
        try:
            func(*args)
        except ValueError:
            continue
        raise ValueError("Invalid model input accepted")
    run = lambda *args: subprocess.check_output([sys.executable,str(program),*args], text=True)
    require("C50  z=" not in run() and "FAIL C50" in run("--reveal"),
            "CLI reveal boundary")
    print("Chapter 09 training, reserved visits, 16770 signs, strict bounds and timing OK.")


def check_energy():
    import runpy
    import subprocess
    import sys
    import tempfile
    folder = ROOT / "Chapter10"
    code = folder / "energy.py"
    mod = runpy.run_path(str(code))
    p, q = (mod["MODELS"][name] for name in ("P", "Q"))
    read, pred, budget, verdict = (mod[name] for name in ("read", "prediction", "budget", "verdict"))
    train, reserve = read(folder / "public.csv"), read(folder / "challenge.csv")
    require(len(train) == 4 and len(reserve) == 2 and not train.keys() & reserve.keys(),
            "Separate review records")
    require(all(k[:2] == ("synthetic", "desk") for k in [*train, *reserve]),
            "Frame source and installation")
    cases = list(train.values()) + list(reserve.values())
    outcomes = [[verdict(pred(pt, r, m)["t"], event, bounds) for m in (p,q)]
                for pt,r,event,bounds in cases]
    require(outcomes == [["INSIDE"]*2, ["INSIDE"]*2, ["NOT EXCLUDED"]*2,
                         ["OPEN"]*2, ["INSIDE"]*2, ["INSIDE","FAIL"]], "Frame verdicts")
    require(cases[0][3]==(5/60,7/60) and cases[1][3]==(8/60,10/60), "Carry Chapter 09 clips")
    require(verdict(.25,"clear",cases[2][3])=="FAIL" and
            verdict(None,"hit",cases[1][3])=="FAIL", "No crossing, deadline and equality")
    require(pred("B",35,p)["motion"]=="hold" and pred("B",35,q)["motion"]=="up",
            "Two explanations of a non-event")
    require(pred("C",45.5,q)["motion"]=="hold" and pred("B",34,p)["motion"]=="hold",
            "Placement changes breakaway")
    shifted = pred("C",44.5,q)
    require(abs(shifted["t"]-.209499)<1e-6 and verdict(shifted["t"],"hit",cases[-1][3])=="INSIDE",
            "Nominal rejection is conditional")
    # Independent time-domain integration. Use physical torques and SI units.
    def crossing(pt, r, m, target):
        mass, g, h = .0025, 9.81, .0001
        x = {"B":.075,"C":.1125,"H":.150}[pt]
        R = r/1000
        inertia = mass*(m.j0_mm2/1e6+x*x+3*R*R)
        arm = x + m.k_mm/1000 - 3*R
        acc = lambda s: mass*g*(arm*math.cos(s)-m.sliding_mm/1000)/inertia
        s = w = 0.
        for i in range(30000):
            # Explicit midpoint for angular displacement and angular velocity.
            sn = s + h*(w+.5*h*acc(s))
            wn = w + h*acc(s+.5*h*w)
            if sn >= target:
                return h*(i + (target-s)/(sn-s))
            s, w = sn, wn
        raise ValueError("Reference integration did not cross")

    count = 0
    for pt,r in [("B",30),("H",55),("C",45),("H",50),("C",44.5),("B",26.4)]:
        for m in (p,q):
            for a in (math.asin(.035), .42, math.pi/2):
                y = pred(pt,r,m,a)
                require(abs(y["t"]-crossing(pt,r,m,a))<2e-7, "Independent crossing time")
                require(abs(y["t"]-pred(pt,r,m,a,128)["t"])<2e-7, "Quadrature refinement")
                for eta in (0,.5,1):
                    b = budget(pt,r,m,a,recovery=eta)
                    require(abs(b["drop"]-b["arrival"]-b["drag_each_way"])<1e-16 and
                            abs(b["fresh"]-2*b["drag_each_way"]-b["catch_loss"])<1e-16,
                            "Drop and complete energy balances")
                    count += 1
    require(count==108,"Energy cases")
    require(abs(1e6*budget("B",30,p,recovery=.5)["fresh"]-9.01346)<.00001,"Storage")
    require(abs(1e6*budget("B",30,p,math.pi/2)["arrival"]-290.8274)<.001,"Large angle")
    require(math.isclose(budget("H",55,p)["arrival"],budget("B",30,p)["arrival"]),
            "Same arrival energy for both inertias")
    require(math.isclose(6*.0025*pred("H",55,p)["j"]*1000,.653625),"Mean reversal torque")
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "frames.csv"
        head = (folder / "record.csv").read_text(encoding="utf-8")
        def save(body):
            path.write_text(head+body+"\n", encoding="utf-8")
        row = "observed,own,id1,C,44.5,120,4,5,hit,29,30"
        save(row)
        require(next(iter(read(path).values()))[-1]==(.2,26/120), "New measured centre")
        for bad in [row+"\n"+row,row.replace("120","0"),row.replace("120","nan"),
                    row.replace("hit","clear"),row.replace("hit","missing"),row.replace("29,30","3,4"),
                    row.replace("44.5","NaN"),row.replace("observed",""),row+",extra"]:
            save(bad)
            try:
                read(path)
            except ValueError:
                continue
            raise ValueError("Invalid frame record accepted")
    for fn,args in [(pred,("B",30,p,0)),(pred,("B",30,p,1,3)),
                    (budget,("B",35,p)),(budget,("H",55,p,.1,2.5,1.2))]:
        try:
            fn(*args)
        except ValueError:
            continue
        raise ValueError("Bad release configuration accepted")
    replay = lambda *args: subprocess.check_output([sys.executable,str(code),*args], text=True)
    require("C45 hit" not in replay() and "C45 hit" in replay("--reveal"), "Reveal boundary")
    print("Chapter 10 independent dynamics, 108 cycle balances, frame bounds and held-out tests OK.")


def check_identification():
    """Separate fit, intervention and transfer. Check recorder and fixture independently."""
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter11"
    code = folder / "identify.py"
    lib = runpy.run_path(str(code))
    read, fit, predict = (lib[key] for key in ("read", "fit", "predict"))
    Row, Model = lib["Row"], lib["Model"]
    training, selection, final = (read(folder/(n+".csv")) for n in ("fit", "select", "challenge"))
    require([r[0] for r in (training, selection, final)] == [
        ("synthetic", "A", "fit"), ("synthetic", "A", "select"), ("synthetic", "B", "challenge")
    ], "Trial identities")
    require([len(r[1]) for r in (training, selection, final)] == [8, 12, 12], "Trial lengths")

    def near(actual, expected, tol=1e-8):
        require(math.isclose(actual, expected, abs_tol=tol), f"{actual} disagrees with {expected}")

    def reject(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise ValueError("Invalid recorder case accepted")

    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    for name, record, h, noise in [
        ("fitData", training, .50, [0]*8),
        ("selection", selection, .50, [0,0,1,-1,0,1,-1,0,0,1,-1,0]),
        ("reserved", final, .56, [0,1,-1,0,1,0,-1,0,1,-1,0,0]),
    ]:
        state = 0.
        for row, perturbation in zip(record[1], noise):
            start = state if row.prior is None else row.prior
            state = (.96*row.x)*(1-h)+start*h
            near(row.y, state+perturbation/100, .000051)
        if record is not final:
            values = json.loads(bench.split("const "+name+"=",1)[1].split(";",1)[0])
            require(values == [[v.x,v.prior,v.y] for v in record[1]], "Browser replay disagrees")
    require("challenge.csv" not in bench and "-0.8352" not in bench, "Reserved data on bench")

    models, winner = lib["select"](training, selection)
    require(winner.name == "history", "Selected model")
    for model, expected in zip(models, [
        ("gain", .6615, 0., .49922, 1.31727, 1.873),
        ("lag", .96, .5, 0., 1.28572, 2.42),
        ("history", .96, .5, 0., .00707, .01),
    ]):
        name, g, h, train_rms, select_rms, select_peak = expected
        require(model.name == name, "Model order")
        near(model.gain, g)
        near(model.memory, h)
        near(lib["scores"](lib["residuals"](model, training[1]))[0], train_rms, .000005)
        rms, peak = lib["scores"](lib["residuals"](model, selection[1]))
        near(rms, select_rms, .000005)
        near(peak, select_peak)
        corrupted = [r._replace(y=99.) for r in selection[1]]
        require(list(predict(model, corrupted)) == list(predict(model, selection[1])), "Feedback leak")
    lag = lib["groups"](models[1], selection[1])
    for key, val in [(None,-.21590), (3.,.79969), (-3.,-1.96766)]:
        near(lag[key], val, .000005)
    near(list(predict(winner, selection[1]))[3], -.54)
    result = lib["heldout"](winner, training, selection, final)
    near(result[0], .16985, .000005)
    near(result[1], .2952)
    require([r.ms for r,e in zip(final[1],lib["residuals"](winner,final[1]))
             if math.isclose(abs(e), result[1])] == [80,160], "Peak times")
    require(lib["meets"]((.10,.15)) and not any(lib["meets"](v) for v in [
        result, (.101,.13), (.09,.151)]), "Acceptance rule")
    reject(lib["select"], training, training)
    reject(lib["select"], training, final)
    for key in [("observed","B","new"), ("synthetic","A","new"), ("synthetic","B","fit")]:
        reject(lib["heldout"], winner, training, selection, (key,final[1]))

    # New reference, gain and memory with consecutive preloads and unforced tails.
    rows, previous = [], 0.
    for i,(x,p) in enumerate([(4,None),(1,None),(-2,1),(0,1),(3,-2),(-1,None)]):
        previous = .63*1.2*x + .37*(previous if p is None else p)
        rows.append(Row(20*(i+1),x,p,previous))
    alt = fit("history",rows)
    near(alt.gain,1.2)
    near(alt.memory,.37)
    reject(fit, "gain", [Row(20,0,None,2)])
    reject(lambda: list(predict(Model("lag",1,1),rows)))

    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)
        for name in ["fit.csv", "select.csv"]:
            (path/name).write_bytes((folder/name).read_bytes())
        cmd = [sys.executable, str(code)]
        before = subprocess.check_output(cmd+["--folder",temp,"--trace"],text=True)
        require("Locked for review: history" in before and "Final" not in before, "Reveal boundary")
        after = subprocess.check_output(cmd+["--reveal"],text=True)
        require("Final" in after and "0.29520 FAIL" in after, "Transfer verdict")
        lines = (path/"fit.csv").read_text(encoding="utf-8").splitlines()
        for bad in [lines[1].replace(",20,",",40,"), lines[1].replace(",2,",",nan,"),
                    lines[1]+",extra", lines[1]+"\n"+lines[2].replace(",A,",",B,")]:
            (path/"bad.csv").write_text(lines[0]+"\n"+bad+"\n", encoding="utf-8")
            reject(read,path/"bad.csv")

    for r in (35,35.5,36):
        require(abs(30+75-3*r)<=3 and 26+75-3*r < -3, "B placement interval")
        j = (6000+75**2+3*r**2)/1e6
        time = math.sqrt(2*math.asin(.035)*j/(9.81*(3*r-101-1)/1000))
        require(.135<time<.192, "Upper event timing")
    a,b = 6.27454,2.92668
    j0 = (b*.031575-a*.008325)/(a-b)
    near(j0,.012,.000001)
    near(a*(j0+.008325)/9.81+.015,.028,.000001)
    for k in range(10):
        near(2+.02*k*4,3+.02*k*4-1)
    near(2*.1/.02+100*.02/2,11)
    near(.15/.48,.3125)
    near(.05*.48,.024)
    near(1/((.25-.06-.04-.05)/20-.001),250)
    print("Chapter 11 fixture, recorder predictions, trial separation and timing budget OK.")


def check_estimation():
    """Reconstruct both strokes and test causality, scoring and the printed trial."""
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter12"
    code = folder / "estimate.py"
    m = runpy.run_path(str(code))
    read, replay, score = (m[k] for k in ("read","replay","score"))
    pkt, forecast, decision = (m[k] for k in ("Packet","forecast","decision"))

    def near(x,y,tol=1e-8):
        require(abs(x-y) <= tol, f"Estimation mismatch {x} vs {y}")

    def reject(fn,*args):
        try:
            fn(*args)
        except ValueError:
            return
        raise ValueError("Invalid estimation input accepted")

    def angle(t,turn):
        correction = 0.
        if turn and t>25:
            correction = .0075*(t-25)**2 if t<27 else .030*(t-26)
        return -.410+.015*t-correction

    noise = [10,-15,20,-15,10,-10,15,-15,20,-10,5,-15,15,-25,10,-5,15]
    expected = [
        [(0.02232,0.02921,0.12625,0.17500,13,1),(.14793,.16182,.26249,.34794,12,4),
         (.00748,.00928,.03821,.11000,14,0)],
        [(.03044,.03836,.12933,.19500,12,0),(.10131,.11037,.17951,.25119,14,0),
         (.05827,.06938,.16272,.43593,13,2)]]
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    data = json.loads(bench.split("const data=",1)[1].split(";",1)[0])
    require("challenge.csv" not in bench and len(data)==17, "Practice only")
    logs = []
    for turn,run in enumerate(["practice","challenge"]):
        name,packets,ref = read(folder/(run+".csv"))
        require(name==run and len(ref)==34, "Stroke identity and duration")
        complete = []
        for i,e in enumerate(noise):
            t = 4*i
            near(ref[t],angle(t,turn))
            near(ref[t+1],angle(t+1,turn))
            complete.append(pkt(t,t+(3 if t in (12,44) else 1),round(angle(t,turn)+e/1000,4)))
            if not turn:
                require(data[i]==[*complete[-1],ref[t]], "Offline replay data")
        lost = [v for v in complete if v.stamp not in (28,32)]
        require(packets==(lost if turn else complete), "Packet generation")
        log = replay(packets,64)
        logs.append(log)
        require(list(log)==list(range(0,60,4)), "Decision count")
        for model,wanted in zip(("hold","average","kalman"),expected[turn]):
            for a,b in zip(score(log,ref,model),wanted):
                near(a,b,.0000051)
        for drop,source in enumerate((complete,lost)):
            candidate = replay(source,64)
            vals = score(candidate,ref,"kalman")
            near(vals[2],((.03821,.03838),(.12110,.16272))[turn][drop],.0000051)
            near(vals[3],((.11000,.11000),(.23230,.43593))[turn][drop],.0000051)
            wrong = [t+1 for t,r in candidate.items() if r["kalman"].call=="past" and ref[t+8]<=0]
            require(wrong==([25,29] if turn else []), "Wrong-side events")
        if not turn:
            practice = packets
            first = lambda pred: next(t+1 for t,v in log.items() if pred(t,v)>0)
            require([first(lambda t,v:ref[t+1]),first(lambda t,v:v["hold"].now),
                     first(lambda t,v:v["average"].now)]==[29,33,41], "Crossing order")

    straight,turn = logs
    require(all(straight[t]==turn[t] for t in range(0,25,4)), "Common history")
    near(straight[4]["kalman"].now,-.36492565)
    near(straight[12]["kalman"].ahead,-.10992717,.000001)
    near(straight[24]["kalman"].ahead,.080418899)
    require(turn[32]["kalman"].age==9 and turn[32]["kalman"].call=="wait", "Stale peak")
    near((angle(32,False)-angle(32,True))/2,.09)
    near((.25-.06-.04-.05)/20,.005)
    require(decision(.04,5)=="wait" and decision(-.04,5)=="wait" and
            decision(.041,5)=="past" and decision(-.041,6)=="wait", "Rule boundaries")

    # Perturb only undelivered data. A new replay must preserve each published prefix.
    for t in straight:
        future = [p._replace(y=p.y+1) if p.arrival>t+1 else p for p in practice]
        require(replay(future,64)[t]==straight[t], "Lookahead")
    early = replay([p._replace(arrival=p.stamp+1) for p in practice],64)
    require(early[12]!=straight[12] and early[16]==straight[16], "Late packet correction")
    near(early[12]["kalman"].ahead,-.13260564)
    reject(forecast,12,practice[:4])
    reject(forecast,12,[practice[0]]*2)

    # A new motionless trace with a gap must preserve its level.
    still = [pkt(t,t+1,.123) for t in range(0,65,4) if t not in (8,12)]
    fixed = replay(still,64)
    for decisions in fixed.values():
        for value in decisions.values():
            near(value.ahead,.123)
    require(all(v.call=="wait" for v in fixed[12].values()),"Missing packet expiry")
    state = m["State"](-.4,0,.0004,0,100)
    for p in practice[1:7]:
        state = m["correct"](m["advance"](state),p.y)
        require(state.p*state.u >= state.c**2 and state.p>0, "Posterior covariance")
    near(math.sqrt(m["advance"](m["advance"](state)).p),.0317589893)
    trial = (folder/"Trial.tex").read_text(encoding="utf-8")
    lines = [l for l in trial.splitlines() if re.match(r"^\d+ & ",l)]
    require(len(lines)==15, "Printed trial length")
    for t,line in zip(turn,lines):
        cols = line.rstrip(" "+chr(92)).replace("$","").split(" & ")
        values = [t+1,turn[t]["kalman"].age,t+8]+[turn[t][k].ahead for k in m["MODELS"]]+[ref[t+8]]
        require(len(cols)==len(values),"Printed trial columns")
        for a,b in zip(cols,values):
            near(float(a),b,.0000051)

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"practice.csv"
        path.write_bytes((folder/"practice.csv").read_bytes())
        cmd = [sys.executable,str(code)]
        out = subprocess.check_output(cmd+["--folder",tmp,"--trace"],text=True)
        require("practice / 15" in out and "challenge" not in out,"Unopened second file")
        require("challenge / 15" in subprocess.check_output(cmd+["--reveal"],text=True),"Reveal")
        rows = path.read_text(encoding="utf-8").splitlines()
        for bad in [rows[2].replace(",4,",",8,"), rows[2].replace(",5,",",3,"),
                    rows[2].replace(",5,",",,"),rows[2].replace("practice","other"),
                    rows[2].replace("-0.3650","nan"),rows[2]+",extra"]:
            path.write_text("\n".join([rows[0],rows[1],bad,rows[3]]),encoding="utf-8")
            reject(read,path)
    print("Chapter 12 Kalman recursion, deadlines, controlled trials and printed scores OK.")


def check_simulation():
    """Verify the synthetic release, decision rule, printed trial and a new mount."""
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter13"
    code = folder / "transfer.py"
    prior = sys.dont_write_bytecode
    old_module = sys.modules.pop("transfer", None)
    sys.path.insert(0, str(folder))
    try:
        sys.dont_write_bytecode = True
        m = runpy.run_path(str(code))
        lab = runpy.run_path(str(folder / "explain.py"))
    finally:
        sys.path.pop(0)
        sys.modules.pop("transfer", None)
        if old_module is not None:
            sys.modules["transfer"] = old_module
        sys.dont_write_bytecode = prior

    def near(value, expected, tolerance=1e-8):
        require(abs(value-expected) <= tolerance, f"Release check {value} vs {expected}")

    def reject(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise ValueError("Accepted invalid release input")

    geometry, p, row = (m[k] for k in ("geometry", "physical", "Row"))
    simulate, factor = lab["simulate"], lab["factor"]
    near(.0025*9.81*(.015+.003)*1000, .44145)
    for station, radius, j, torque, drop in [
            ("B", 30, 20325, -13.3026814, 2.0078524),
            ("H", 55, 43575, -28.5197708, .93653701)]:
        require(geometry(station, radius) == (15, j), "Matched gravity moment")
        near(.0025e-6*j*(-math.pi/6)/.002*1000, torque, 1e-7)
        near(p(station, radius), drop)
    dry = p("B", 30)
    near(dry*(.076/.080)**2, 1.81208679)
    near(p("B", 30.5), 1.76828184)
    require(math.ceil(dry/(dry-1.9)) == 19, "Euler decision boundary")
    for n in (4, 8, 16, 19, 32):
        h = .08/n
        a = 9810*13/20325
        near(100*sum(i*h*a*h for i in range(n)), dry*(1-1/n))

    model, learn, select, winner = m["prepare"](folder)
    require((len(learn), len(select), winner) == (4, 3, "G"), "Selection")
    for v, expected in zip(model, [-.3176237288, .1412525424, .8905789682]):
        near(v, expected)
    groups = m["reserved"](folder, select)
    control = groups["A", "layout", "H"]
    fresh = groups["R", "transfer", "B"] + groups["R", "transfer", "H"]
    require(len(fresh) == 6 and len(control) == 3, "Keep controls out of R")
    for records, scores in [
            (select, [(.22393,.30045,1), (.00700,.01096,0), (.00218,.00306,0)]),
            (control, [(.05090,.06821,0), (.92767,1.23,1), (.05385,.07130,0)]),
            (fresh, [(.01766,.03285,0), (.63889,1.16890,2), (.15816,.26679,1)])]:
        result = m["scores"](model, records)
        for name, expected in zip(("P", "L", "G"), scores):
            for actual, goal in zip(result[name], expected):
                near(actual, goal, .0000051)
    require(not m["passes"](result[winner]) and m["passes"](result["P"]), "Signed verdict")
    require(m["passes"]((0, .25, 0)) and not m["passes"]((0, .25, 1)), "Two criteria")
    line = m["Fit"](1.90, 0, 1)
    require(m["scores"](line, [row("H", 55, 1.8999)])["L"][2] == 1, "Inclusive line")
    require(m["scores"](line, [row("H", 55, 1.90)])["L"][2] == 0, "Tie at line")

    def value(rows, station, r):
        return next(w.target for w in rows if w.station == station and w.radius == r)
    b, h = value(select, "B", 30), value(control, "H", 55)
    near((b-h)/2, .4516)
    near((value(fresh, "B", 30)-b)-(value(fresh, "H", 55)-h), .1496)
    for records, drag in [(learn+select+control, 90000), (fresh, 9000)]:
        for w in records:
            y = simulate(w.station, w.radius, drag)
            near(y, w.target, .00005001)
            near(y, simulate(w.station, w.radius, drag, 512), 1e-10)
    near(factor(0), 1)
    near(factor(1e-7), 1-1e-7/3)
    near(factor(7200/20325), .891677, .000001)
    near(factor(7200/43575), .947125, .000001)
    near(simulate("B", 30, 90000, 4), 1.7902392583)
    require(simulate("B", 30, 120000) < 1.90 < simulate("B", 30, 0), "Drag sweep")

    trial = (folder/"Trial.tex").read_text(encoding="utf-8")
    lines = [s for s in trial.splitlines() if re.match(r"^[AR] & [BH] & ", s)]
    require(len(lines) == 9, "Reserved print count")
    for k, (s, w) in enumerate(zip(lines, control+fresh)):
        cols = s.rstrip(" "+chr(92)).split(" & ")
        require(len(cols) == 8 and cols[:2] == ["A" if k < 3 else "R", w.station], "Printed setup")
        pred = m["predict"](model, w.station, w.radius)
        vals = [w.radius, geometry(w.station,w.radius)[0], pred["P"], pred["L"], pred["G"], w.target]
        for actual, expected in zip(cols[2:], vals):
            near(float(actual), expected, .0000051)

    reject(geometry, "C", 45)
    reject(geometry, "B", 34)
    reject(geometry, "H", float("nan"))
    reject(m["fit"], [row("B", 30, 1), row("H", 55, .8)])
    reject(simulate, "B", 30, -1)
    reject(simulate, "B", 30, 1, 0)
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        cmd = [sys.executable, "-B", str(code), "--folder", tmp, "--trace"]
        for filename in ("fit.csv", "select.csv"):
            (base/filename).write_bytes((folder/filename).read_bytes())
        out = subprocess.check_output(cmd, text=True)
        require("Locked by selection RMSE: G" in out and "R both" not in out, "No reveal by default")
        trialfile = base/"challenge.csv"
        raw = (folder/"challenge.csv").read_text(encoding="utf-8")
        trialfile.write_text(raw, encoding="utf-8")
        out = subprocess.check_output(cmd+["--reveal"], text=True)
        require("Locked transfer: G FAIL" in out, "Original selection retained")
        for bad in (raw.replace(",R,", ",A,"), raw.replace(",57.0,", ",56.5,", 1)):
            trialfile.write_text(bad, encoding="utf-8")
            reject(m["reserved"], base, select)
        path = base/"fit.csv"
        lines = path.read_text(encoding="utf-8").splitlines()
        for bad in (lines[1], lines[2].replace("31.0","33.0"), lines[2]+",extra",
                    lines[2].replace("synthetic","bench"), lines[2].replace("1.3662","nan"),
                    lines[2].replace("1.3662","3.5")):
            path.write_text("\n".join([lines[0], lines[1], bad]), encoding="utf-8")
            reject(m["read"], path)
        path.write_text("\n".join(lines).replace("31.0","30.0"), encoding="utf-8")
        reject(m["prepare"], base)

        # Unseen radii and a different synthetic law with an exact common gain.
        def block(mount, run, station, radii):
            return [f"synthetic,{mount},{run},{run}{station}{i},{station},{r},{.8*p(station,r)}"
                    for i, r in enumerate(radii)]
        train = block("A", "fit", "B", [32.5, 31.5, 28.5])
        radii = [32, 30.5, 29.5]
        other = [r+25 for r in radii]
        test = block("A", "layout", "H", other) + block("R", "transfer", "B", radii)
        test += block("R", "transfer", "H", other)
        for name, records in [("fit", train), ("select", block("A", "select", "B", radii)),
                              ("challenge", test)]:
            (base/(name+".csv")).write_text("\n".join([lines[0]]+records), encoding="utf-8")
        near(m["prepare"](base)[0].gain, .8)
        out = subprocess.check_output(cmd+["--reveal"], text=True)
        require("Locked transfer: G PASS" in out, "New release data")
    print("Chapter 13 impulse, fits, simulation, printed trial and transfer checks OK.")


def check_interfaces():
    """Compare every publication with the independent ledgers and fresh traces."""
    from decimal import Decimal
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT/"Chapter14"
    code = folder/"screen.py"
    m = runpy.run_path(str(code))
    review = (folder/"Review.md").read_text(encoding="utf-8")
    practice = (folder/"practice.csv").read_text(encoding="utf-8")
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    require(practice.strip() == bench.split('type="text/plain">')[1].split("</script>")[0].strip(),
            "Browser practice data drift")
    require("challenge.csv" not in bench, "Practice page must stand alone")
    fit = runpy.run_path(str(ROOT/"Chapter13"/"transfer.py"))
    g1 = fit["prepare"](ROOT/"Chapter13")[0]
    for r, y in [(30, "1.78815"), (28.5, "2.43871"), (33, "0.53527")]:
        require(format(fit["predict"](g1,"B",r)["G"], ".5f") == y, "G1 handoff")

    def ledger(path):
        return [(v.t_ms, v.generation, v.key, v.mode,
                 str(v.drop_mm) if v.drop_mm is not None else "-") for v in m["replay"](path)]

    for name, sheet, times, generations, ids, published in [
        ("practice", "Lab", [0,1,2,7,22,23,25,30,32,34,35,36,38,40,42,44],
         [1]*9+[2]*7, "--aaa-bbc-------", {7:"1.78815",22:"1.78815",30:"2.43871",42:"pause"}),
        ("challenge", "Trial", [0,1,2,4,6,7,8,9,11,13,15,16,17,19,21,22,23,43,44],
         [1]*3+[2]+[3]*15, "--p---qqqr---s--tt-", {11:"2.43871",15:"pause",43:"1.78815"})]:
        path = folder/(name+".csv")
        events = m["read"](path)
        require([t for t, _ in events] == times, "Batch times")
        actual = ledger(path)
        require(len(actual) == len(times) == len(ids) == len(generations), "One view per instant")
        tex = (folder/(sheet+".tex")).read_text(encoding="utf-8")
        printed = [s.split(" & ")[:3] for s in tex.splitlines() if re.match(r"^\d+ & ",s)]
        require(len(printed) == len(events), "Printed event count")
        for (t, batch), values in zip(events, printed):
            detail = " ".join(x for _, args in batch for x in args)
            require(values == [str(t), " + ".join(k for k, _ in batch), detail or "---"],
                    f"Printed event mismatch at {t}")
        for i, t in enumerate(times):
            y = published.get(t,"-")
            mode = {"pause":"PAUSED", "-":"HOLD", "1.78815":"LOW", "2.43871":"INSPECT"}[y]
            drop = "-" if y == "pause" else y
            expected = (t,generations[i],ids[i],mode,drop)
            require(actual[i] == expected, f"Publication {name} at {t}")
            line = "| " + " | ".join("—" if v == "-" else str(v) for v in expected) + " |"
            require(line in review, f"Worked solution at {t}")

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"practice.csv"
        path.write_text(practice,encoding="utf-8")
        runner = path.with_name("screen.py")
        runner.write_bytes(code.read_bytes())
        out = subprocess.check_output([sys.executable,"-B",str(runner)],text=True)
        require("practice.csv" in out and "challenge" not in out, "Unopened challenge")
        out = subprocess.check_output([sys.executable,"-B",str(code),"--reveal"],text=True)
        require("challenge.csv" in out, "Reserved reveal")

        def play(data):
            path.write_text(data,encoding="utf-8")
            return ledger(path)

        def reject(data):
            try:
                play(data)
            except ValueError:
                return
            raise ValueError("Invalid stream was accepted")

        head = "t_ms,event,detail\n0,mount,A\n1,attest,\n2,release,new B 30 level\n"
        reply = "reply,new 1.78815 mm 80 G1\n"
        for age in range(1,26):
            last = play(head+f"{age+2},"+reply)[-1]
            require(last[3] == ("LOW" if age<=20 else "HOLD"), "Age from release")
        for y, expected in [("0","LOW"),("1.89999","LOW"),("1.90","INSPECT"),
                            ("3.49999","INSPECT"),("3.5","HOLD"),("NaN","HOLD"),
                            ("1.234567","HOLD"),("-1","HOLD")]:
            last = play(head+f"5,reply,new {y} mm 80 G1\n")[-1]
            require(last[3] == expected, f"Drop {y}")
            if expected != "HOLD":
                require(Decimal(last[4]) == Decimal(y), "Preserve drop")
        for change in ["H 30 level","B 27.99 level","B 33.1 level","B 30 push","B nan level"]:
            require(play(head.replace("B 30 level",change)+"6,"+reply)[-1][2:] ==
                    ("-","HOLD","-"), "Unsupported geometry or release")
        for bad in ["mm 8 G1","cm 80 G1","mm 80 G2"]:
            data = head+"4,"+reply.replace("mm 80 G1",bad)+"5,"+reply
            require(play(data)[-1][2:] == ("-","HOLD","-"), "Retire invalid reply")
        a = play(head+"6,pause,\n6,"+reply+"7,resume,\n8,"+reply)
        b = play(head+"6,"+reply+"6,pause,\n7,resume,\n8,"+reply)
        require(a==b and len(a)==6 and [r[3] for r in a[-3:]]==["PAUSED","HOLD","HOLD"],
                "Tie order and duplicate after resume")
        data = head+"4,"+reply+"5,reply,new 2.3 mm 80 G1\n"
        require(play(data)[-1][3:] == ("LOW","1.78815"), "Duplicate result")
        data += "6,pause,\n7,mount,A\n8,attest,\n9,resume,\n10,release,x B 28 level\n"
        require(play(data)[-1][1:] == (2,"-","HOLD","-"), "Remount while paused")
        data += "11,attest,\n12,release,y B 33 level\n13,reply,y 0.53527 mm 80 G1\n"
        require(play(data)[-1][2:] == ("y","LOW","0.53527"), "Fresh ticket after restore")
        require(play(practice.replace("34,mount,S\n",""))[9][3]=="LOW","Unreported remount")
        for bad in ["1,tick,\n","3,release,new B 30 level\n","3,resume,\n3,tick,\n",
                    "4,reply,no 1.7 mm 80 G1\n","4,reply,new 1.7 mm 80\n","3,typo,\n",
                    "3,tick,,\n","-1,tick,\n"]:
            reject(head+bad)
        reject("t_ms,event,detail\n")
        reject(head.replace("t_ms","time"))
    print("Chapter 14 tickets, timing, remounts, interruption and both printed ledgers OK.")


def check_computation():
    """Compare the paper exercise, worker model and visible outputs on both workloads."""
    import runpy
    import subprocess
    import sys
    import tempfile
    folder = ROOT/"Chapter15"
    m = runpy.run_path(str(folder/"replay.py"))
    plans, parse, replay = m["PLANS"], m["parse"], m["replay"]
    require(plans == ("host", "split", "local", "short"), "Computation plans")
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    practice = (folder/"practice.csv").read_text(encoding="utf-8")
    review = (folder/"Review.md").read_text(encoding="utf-8")
    slides = (folder/"Computation.tex").read_text(encoding="utf-8")
    require(bench.split('type="text/plain">')[1].split('</script>')[0].strip() == practice.strip(),
            "Embedded timing workload")
    require("challenge.csv" not in bench and "challenge.csv" not in
            (folder/"Brief.md").read_text(encoding="utf-8"), "Builder input isolation")
    guesses = [[8,12,14,15], [9,14,16,17,18], [10,15,17,19], [11,17,20], [12,18,21,23]]
    for b, seq in enumerate(guesses):
        cpu = m["schedule"](b)
        w = seq[-1]
        require(m["iterations"](b) == seq and len(cpu) == w, "Response iteration")
        require([cpu.count(job) for job in "IFLP"] == [math.ceil(w/4),math.ceil(w/5),b,8],
                f"Interference and service B={b}")
        require(all(cpu[i] == "I" for i in range(0,w,4)) and cpu[-1] == "P", "Input priority")
        if b >= 3:
            require("{"+",".join(cpu)+"}" in slides, f"Illustrated schedule B={b}")
        require(f"| {b} | "+", ".join(map(str,seq))+f" | {w} | {w+2} |" in review,
                "Review timing ledger")
    for local, capacity, spare in [(False,40,128),(True,16,-256)]:
        free = m["free_bytes"]
        require(free(local,capacity)==0 and free(local,capacity+1)==-16 and
                free(local,32)==spare, "Ring buffer size after reserve")
        kept = list(range(0,200,4))[-capacity:]
        require(kept[0] == (136 if local else 40) and kept[-1] == 196, "Oldest retained record")

    # Absolute arrivals are independent of whether a pause cancels publication.
    expected = [
        [(7,17,17),(7,20,20),(7,20,20),(208,21,20),(22,22,20),(7,25,20)],
        [(6,22,20),(23,25,20),(22,22,20),(7,21,20),(207,25,20),(24,25,20)]
    ]
    totals = [[(385,385,200,4,5),(0,0,0,4,5),(0,0,0,4,5),(0,0,0,5,5)],
              [(213,16,213,1,3),(0,0,0,1,3),(0,0,0,1,3),(0,0,0,3,3)]]
    wrong_windows = {"silent":(23,208),"interrupt":(8,208),"frost":(14,30),"quiet":(10,207)}
    for k, (file, sheet) in enumerate([("practice.csv","Lab.tex"),("challenge.csv","Trial.tex")]):
        runs = parse(folder/file)
        with (folder/file).open(encoding="utf-8",newline="") as f:
            data = list(csv.reader(f))[1:]
        require(len(runs)==len(data)==6, "Six timing cases per workload")
        for source in ([sheet,"Computation.tex"] if k==0 else [sheet]):
            lines = (folder/source).read_text(encoding="utf-8").splitlines()
            printed = []
            for line in lines:
                parts = [x.strip().replace("---","-") for x in
                         line.split(chr(92)*2)[0].split("&")]
                if len(parts)==7 and parts[0] in {r.name for r in runs}:
                    printed.append(parts)
            require(printed == data, f"Printed timing cases in {source}")
        for i, plan in enumerate(plans):
            results = []
            for r, (remote,local,short) in zip(runs,expected[k]):
                result = replay(r,plan)
                arrival = (remote,remote,local,short)[i]
                require(result.arrival==arrival, f"Delivery for {r.name} {plan}")
                require(result.rows[-1].t == max(23, r.start+r.duration, arrival, r.pause or 0)+1,
                        "Observe through recovery")
                lo,hi = wrong_windows.get(r.name,(0,0)) if plan=="host" else (0,0)
                require([x.t for x in result.rows if x.visible!=x.ideal]==list(range(lo,hi)),
                        f"Visible disagreement in {r.name}")
                for row in result.rows:
                    want = "PAUSED" if r.pause and row.t>=r.pause else (
                        ("LOW" if r.radius=="30" else "INSPECT") if arrival<=row.t<=22 else "HOLD")
                    require(row.ideal==want, "Chapter 14 timing contract")
                served = "-" if r.pause and r.pause<=22 else ("yes" if arrival<=22 else "no")
                require(result.service==served, "Service is distinct from visible correctness")
                results.append(result)
            values = tuple(sum(result[j] for result in results) for j in (1,2,3))
            values += (sum(r.service=="yes" for r in results),sum(r.service!="-" for r in results))
            require(values==totals[k][i], "Timing totals "+plan)
            wrong, stale, missed, served, needed = values
            require(f"| {plan.title()} | {wrong} | {stale} | {missed} | {served}/{needed} |" in review,
                    "Review scoring table")

    for ready, start, duration, pause, arrival, at22, at23, service in [
        (8,8,14,None,22,"LOW","HOLD","yes"),
        (22,8,14,22,22,"PAUSED","PAUSED","-"),
        (7,8,15,23,7,"LOW","PAUSED","yes"),
        (22,22,0,None,22,"LOW","HOLD","yes"),
        (22,22,1,None,23,"HOLD","HOLD","no"),
        (3,3,500,3,503,"PAUSED","PAUSED","-")]:
        run = m["Run"]("extra","30",ready,start,duration,pause,4)
        r = replay(run,"split")
        require((r.arrival,r.rows[22].visible,r.rows[23].visible,r.service)==
                (arrival,at22,at23,service), "Publication and outage endpoints")
    with tempfile.TemporaryDirectory() as tmp:
        isolated = Path(tmp)/"Chapter15"
        isolated.mkdir()
        dest = isolated.parent/"Chapter14"/"screen.py"
        dest.parent.mkdir()
        dest.write_bytes((ROOT/"Chapter14"/"screen.py").read_bytes())
        code = isolated/"replay.py"
        code.write_bytes((folder/"replay.py").read_bytes())
        path = isolated/"practice.csv"
        path.write_bytes((folder/"practice.csv").read_bytes())
        cli = [sys.executable,"-B",str(code)]
        out = subprocess.check_output(cli+["--trace"],text=True)
        require("practice.csv" in out and "challenge" not in out and "slots" in out, "Public timing CLI")
        second = isolated/"second.csv"
        header = practice.splitlines()[0]+"\n"
        case = "probe,30,7,8,200,-,4\n"
        second.write_text(header+case,encoding="utf-8")
        out = subprocess.check_output(cli+["--file",str(second)],text=True)
        require(out.count("probe")==4 and "185" in out and "practice.csv" not in out, "Custom workload")
        out = subprocess.check_output([sys.executable,"-B",str(folder/"replay.py"),"--reveal"],text=True)
        require("challenge.csv" in out and "quiet" in out, "Independent workload")
        for bad in ["", case+case, "x,30,7,8,0,-\n","bad name,30,7,8,0,-,2\n",
                    "x,29,7,8,0,-,2\n","x,30,2,8,0,-,3\n","x,30,7,501,0,-,0\n",
                    "x,30,7,8,-1,-,4\n","x,30,7,8,200,,4\n","x,30,7,8,0,0,3\n",
                    "x,30,7,8,0,-,5\n","x,30,7,8,1.2,-,1\n"]:
            second.write_text(header+bad,encoding="utf-8")
            try:
                parse(second)
            except ValueError:
                continue
            raise ValueError("Accepted invalid timing input")
    print("Chapter 15 scheduling, record capacity, fault intervals and service on both workloads OK.")


def check_communication():
    """Compare a second polling model, printed workloads and clock arithmetic."""
    import runpy
    import subprocess
    import sys
    import tempfile
    folder = ROOT/"Chapter16"
    code = folder/"link.py"
    module = runpy.run_path(str(code))
    Case, read, score = module["Case"], module["read"], module["score"]
    plans = ("plain","fast","priority","both")
    require(tuple(module["PLANS"])==plans, "Link plans")
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    review = (folder/"Review.md").read_text(encoding="utf-8")
    public = (folder/"practice.csv").read_text(encoding="utf-8")
    require(bench.split('type="text/plain">')[1].split("</script>")[0].strip()==public.strip(),
            "Embedded UART cases")
    require("challenge.csv" not in bench and "challenge.csv" not in
            (folder/"Brief.md").read_text(encoding="utf-8"), "Keep the independent link trial separate")
    for q in range(201):
        b = q
        while b>20:
            b -= 20
        require(module["ahead"](q,True)==b and module["ahead"](q,False)==q, "Committed bytes")

    def verify(c, plan, period=4000):
        # Independently advance on the grid until the host polls.
        tau = 50 if plan in ("fast","both") else 100
        def wait(q):
            while q>20 and plan in ("priority","both"):
                q -= 20
            return q*tau
        s = 3000+wait(c.up)
        end = s+12*tau
        pickup = end
        while (pickup+c.offset)%period:
            pickup += 50
        if c.skip:
            pickup += period
        send = pickup+8000+wait(c.down)
        last = send+20*tau
        w = last+1000
        r = score(c,plan,period)
        require(r.time==(s,end,pickup,pickup+8000,send,last,w), f"Link events {c.name} {plan}")
        require(r.mixed_age==w-2000+c.offset,"Mixed age at the decision")
        label = "LOW" if c.radius=="30" else "INSPECT"
        paths = [[],[]]
        changes = [[],[]]
        for t in range(0,max(26050,c.pause or 0,w)+1,50):
            for mixed in (0,1):
                m = "HOLD"
                if t>=w and 82000-(t+mixed*c.offset)>=60000:
                    m = label
                if c.pause is not None and t>=c.pause:
                    m = "PAUSED"
                if not paths[mixed] or paths[mixed][-1]!=m:
                    changes[mixed].append((t,m))
                paths[mixed].append(m)
        for mixed in (0,1):
            require(module["spans"](c,w,bool(mixed))==changes[mixed], "Clock transition ledger")
        false = sum(y==label and x!=label for x,y in zip(*paths))
        lost = sum(x==label and y!=label for x,y in zip(*paths))
        require((false,lost)==(r.false_views,r.lost_views), "Mixed clock error counts")
        served = "-" if paths[0][440]=="PAUSED" else ("yes" if label in paths[0] else "no")
        require((r.mode,r.service)==(paths[0][w//50],served), "Local pause and service")
        return r

    for k,(csv_name,sheet) in enumerate([("practice.csv","Lab.tex"),("challenge.csv","Trial.tex")]):
        runs = read(folder/csv_name)
        with (folder/csv_name).open(encoding="utf-8",newline="") as f:
            data = list(csv.reader(f))[1:]
        require(len(data)==len(runs)==6,"Independent link workload sizes")
        names = {row[0] for row in data}
        for source in ([sheet,"Communication.tex"] if k==0 else [sheet]):
            printed = []
            for line in (folder/source).read_text(encoding="utf-8").splitlines():
                fields = [s.strip().replace("---","-") for s in line.split(chr(92)*2)[0].split("&")]
                if len(fields)==7 and fields[0] in names:
                    printed.append(fields)
            require(printed==data, "Printed link data in "+source)
        tallies = [0]*4
        for c in runs:
            results = [verify(c,p) for p in plans]
            values = [f"{r.time.view/1000:.2f}" for r in results]
            require("| "+c.name+" | "+" | ".join(values)+" |" in review, "Worked timeline "+c.name)
            for j,r in enumerate(results):
                tallies[j] += int(r.service=="yes")
            require(verify(c,"both",2000).time.view<=19550, "Shorter sampling period")
            require(verify(c,"priority",1000).time.view<=21150, "Slower bit rate with faster polls")
        require(tallies==([2,4,4,5] if k==0 else [2,4,3,4]), "Public and private service rates")
        require(sum(c.pause is None or c.pause>22000 for c in runs)==5,"Service denominator")

    for n,v in [(37,22000),(38,22000),(39,26000),(78,26000),(79,30000)]:
        require(verify(Case("cliff","30",n,30,0,0,None),"plain").time.view==v,"Poll equality")
    for p in (2000,21950,22000,22050,60000,None):
        verify(Case("button","28.5",38,30,0,0,p),"plain")
    for theta in (-4000,-2150,1850,4000):
        verify(Case("offset","30",20,20,theta,0,None),"priority")
    require(verify(Case("driver","30",60,60,1450,0,None),"fast").time.view==23550,
            "Three committed records on each side")
    # Every committed length is attainable with that length as the whole queue.
    # For fixed uplink and phase, a longer reply backlog only increases W.
    for plan, period, skip, bound in [("both",4000,0,19550),("both",2000,1,19550),
                                      ("priority",1000,1,21150)]:
        worst = max(module["timeline"](Case("bound","30",u,20,o,skip,None),plan,period).view
                    for u in range(21) for o in range(-4000,4001,50))
        require(worst==bound, f"Tight decision bound for {plan} at {period}")
    with tempfile.TemporaryDirectory() as tmp:
        run = Path(tmp)/"link.py"
        run.write_bytes(code.read_bytes())
        path = run.with_name("practice.csv")
        path.write_text(public,encoding="utf-8")
        cli = [sys.executable,"-B",str(run)]
        output = subprocess.check_output(cli+["--trace"],text=True)
        require("practice.csv" in output and "challenge" not in output and "pickup=8000" in output,
                "Public UART replay without reserved data")
        custom = run.with_name("copy.csv")
        header = public.splitlines()[0]+"\n"
        line = "probe,30,60,60,1450,0,-\n"
        custom.write_text(header+line,encoding="utf-8")
        output = subprocess.check_output(cli+["--file",str(custom)],text=True)
        require("23550" in output and output.count("probe")==4, "Custom link workload")
        output = subprocess.check_output([sys.executable,"-B",str(code),"--reveal","--period","2000"],
                                         text=True)
        require("challenge.csv" in output and output.count("both served 5 of 5")==2, "Revised poll CLI")
        for bad in ["",line+line,"x,30,0,0,0,0\n","x,30,-1,0,0,0,-\n","x,29,0,0,0,0,-\n",
                    "x,30,0,201,0,0,-\n","x,30,0,0,51,0,-\n","x,30,0,0,0,2,-\n",
                    "x,30,0,0,0,0,1999\n","x,30,0,0,0,0,60050\n","x,30,0,0,4050,0,-\n"]:
            custom.write_text(header+bad,encoding="utf-8")
            try:
                read(custom)
            except ValueError:
                continue
            raise ValueError("Invalid link row was accepted")
    print("Chapter 16 UART queues, poll boundaries, both clocks and independent timing bounds OK.")


def check_feedback():
    """Cross-check the event replay with an independent 1 ms sample-and-hold loop."""
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT/"Chapter17"
    code = folder/"loop.py"
    module = runpy.run_path(str(code))
    Run, read, simulate = module["Run"], module["read"], module["simulate"]
    public = (folder/"practice.csv").read_text(encoding="utf-8")
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    brief = (folder/"Brief.md").read_text(encoding="utf-8")
    require(bench.split('type="text/plain">')[1].split("</script>")[0].strip()==public.strip(),
            "Embedded hinge rehearsals")
    require("challenge.csv" not in bench+brief, "Keep held-out hinge trials separate")
    practice, trial = [read(folder/name) for name in ("practice.csv","challenge.csv")]
    require([c.name for c in practice]==["early","edge","weave","block","reverse","stop"] and
            [c.name for c in trial]==["late","missing","zero","quiet","heavy","tie"],"Hinge workload")
    delay = runpy.run_path(str(ROOT/"Chapter16"/"link.py"))
    link = {r.name:r for r in delay["read"](ROOT/"Chapter16"/"practice.csv")}
    for token,case,plan,ms in (("A","idle","fast",12),("B","edge","plain",20),("L","extra","plain",24)):
        age = delay["timeline"](link[case],plan).view - delay["RELEASE"]
        require(age==ms*1000 and module["DELAY"][token]==ms,"Inherited delay "+token)

    def near(a,b):
        return math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-8)

    def verify(c,gain):
        # At a boundary first retire the prior sample, then sample the continuous angle.
        out = simulate(c,gain)
        x, u, pos, commands, pending = 0., 0., [0.], [], {}
        for ms in range(401):
            if ms in pending:
                u = pending[ms]
            if c.pause is not None and ms>=c.pause:
                u = 0.
            if ms==400:
                require(near(u,out.rows[-1].next_held),"Last gate value")
                break
            if ms%20==0:
                k = ms//20
                token = c.delays[k%len(c.delays)]
                request = min(40,max(-40,-gain*(x+c.bias)))
                pending[ms+(12 if token=="A" else 20)] = request if token in "AB" else 0.
                row = out.rows[k]
                require(row.k==k and row.token==token and near(row.x,x) and near(row.y,x+c.bias)
                        and near(row.held,u) and near(row.request,request), "Sample and request")
            commands.append(u)
            x += (u+c.load)/200
            pos.append(x)
        peak = max(map(abs,pos))
        grid = [abs(v) for v in pos[20::20]]
        mean = sum(grid)/20
        first = next(i for i,v in enumerate(pos) if abs(v)>=peak-1e-10)
        verdict = (peak<=3+1e-10 and mean<=1.6+1e-10) if c.pause is None else not any(commands[c.pause:])
        require(near(peak,out.peak) and near(max(grid),out.sampled_peak) and near(mean,out.mean)
                and near(x,out.final) and first==out.peak_ms and verdict==out.passed,
                "Independent score "+c.name+" K="+str(gain))
        prev = 0
        for s in out.segments:
            require(s.start==prev and s.end>s.start and near(s.x0,pos[s.start]) and near(s.x1,pos[s.end])
                    and all(near(s.command,q) for q in commands[s.start:s.end]),"Applied segment")
            prev = s.end
        require(prev==400 and len(out.rows)==20,"Full 400 ms history")
        for row in out.rows:
            require(near(row.switch_x,pos[row.split_ms]) and near(row.next_x,pos[(row.k+1)*20]),
                    "Position at scheduled cut and right edge")
        return out

    gains = (0,4,8,14)
    require(module["GAINS"]==gains,"Public gains")
    lab, sheet = [(folder/(name+".tex")).read_text(encoding="utf-8") for name in ("Lab","Trial")]
    for workload, counts in [(practice,[0,0,5,3]),(trial,[1,0,0,0])]:
        for k,total in zip(gains,counts):
            results = [verify(c,k) for c in workload]
            require(sum(r.passed for r in results[:-1])==total and results[-1].passed,
                    "Hinge tracking totals and independent pause")
            if workload is practice:
                for c,r in zip(workload[:-1],results):
                    if k==0:
                        continue
                    entry = (f"{r.sampled_peak:.3f}^*" if k==14 and c.name=="weave" else f"{r.peak:.3f}")
                    record = next(line for line in lab.splitlines() if line.startswith(c.name+" ("))
                    require(entry+f"/{r.mean:.3f}" in record,"Draft lab report "+c.name)
            elif k==8:
                for c,r in zip(workload,results):
                    line = next(s for s in sheet.splitlines() if s.startswith(c.name+" &") and s.count(".")>=2)
                    require(f"&{r.peak:.4f}&{r.peak_ms}&{r.mean:.4f}&{r.final:.4f}&" in line.replace("$",""),
                            "Printed trial row "+c.name)
    for pause in (None,0,1,12,19,20,21,31,32,60,64,79,80,91,92,93,399,400):
        for k in (0,7,14,20):
            verify(Run("changes",-13,3,"ABLXBA",pause),k)
    for d in (-60,0,10,60):
        for k in range(21):
            verify(Run("edge",d,-5,"XLBAB",None),k)
    w = simulate(practice[2],14)
    require(w.sampled_peak<3<w.peak and w.peak_ms==332 and near(w.peak,3.6895125979136)
            and near(w.rows[16].next_x,2.568644009984),"Hidden excursion")
    require(near(simulate(practice[-1],8).final,16.52608) and near(simulate(trial[-1],8).final,17.6),
            "Pause at early and boundary arrival")
    require(simulate(trial[0],8).segments==simulate(trial[1],8).segments, "Expiry equals absence")
    for k in range(1,21):
        for ms in (12,20):
            poles = module["roots"](k,ms)
            require(near(abs(poles[0]),math.sqrt(k*ms/200)) if poles[0].imag else True,"Complex radius")
            require((max(map(abs,poles))<1-1e-9)==(k*ms<200),"Fixed delay stability")
    # Q - A.T Q A for Q = ((1,-.5),(-.5,.8)), A = ((a,-c),(1,0)).
    for alpha in (.6,1):
        a,c = .2+.8*alpha,.8*alpha
        m11,m12,m22 = 1-(a*a-a+.8),-.5+c*(a-.5),.8-c*c
        require(m11>0 and near(m11*m22-m12*m12,.0668 if alpha==.6 else .022),"Common quadratic proof")
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp)/"loop.py"
        script.write_bytes(code.read_bytes())
        script.with_name("practice.csv").write_text(public,encoding="utf-8")
        cli = [sys.executable,"-B",str(script)]
        text = subprocess.check_output(cli+["--gain","14","--trace"],text=True)
        require("challenge" not in text and "3.6895" in text and "332" in text,"Isolated public replay")
        new = script.with_name("copy.csv")
        header = public.splitlines()[0]+"\n"
        line = "fresh,4,0,LXAB,81\n"
        new.write_text(header+line,encoding="utf-8")
        text = subprocess.check_output(cli+["--file",str(new)],text=True)
        require(text.count("fresh")==4 and text.count("pause")==4,"Custom hinge input")
        text = subprocess.check_output([sys.executable,"-B",str(code),"--gain","8","--reveal"],text=True)
        require("challenge.csv" in text and "26.4000" in text and "17.6000" in text,"Reviewer command")
        for bad in ("",line+line,"n,1,1,A\n","n,1,1,A,-,e\n","n,1,1,C,-\n","n,61,0,A,-\n",
                    "n,0,-6,B,-\n","n,0,0,A,401\n","n,0,0,A,-1\n","n,0,0,,0\n","n,1.5,0,A,1\n"):
            new.write_text(header+bad,encoding="utf-8")
            try:
                read(new)
            except ValueError:
                continue
            raise ValueError("Invalid feedback case accepted")
    print("Chapter 17 timing, gate priority, full peaks, scores and stability calculations OK.")


def check_actuation():
    """Compare joint torque against independent motor bounds and a numerical work integral."""
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT/"Chapter18"
    code = folder/"drive.py"
    m = runpy.run_path(str(code))
    Run, read, sim = m["Run"], m["read"], m["simulate"]
    plans = ("none","M20","M40","air")
    require(m["PLANS"]==plans,"Public drive comparison")
    bench = (folder/"Bench.html").read_text(encoding="utf-8")
    brief = (folder/"Brief.md").read_text(encoding="utf-8")
    public = (folder/"practice.csv").read_text(encoding="utf-8")
    require(bench.split('type="text/plain">')[1].split("</script>")[0].strip()==public.strip(),
            "Public drive rows in browser")
    require("challenge.csv" not in bench+brief,"Separate the actuator trial")
    training, trial = [read(folder/name) for name in ("practice.csv","challenge.csv")]
    require([r.name for r in training]==["shelf","lift","full","reach","release","handoff"]
            and [r.name for r in trial]==["dash","rush","high","unload","early","quiet"],
            "Drive cases and order")
    all_cases = training+trial

    def close(x,y):
        return math.isclose(x,y,abs_tol=1e-8,rel_tol=1e-9)

    def verify(r,plan):
        z = sim(r,plan)
        gear = int(plan[1:]) if plan.startswith("M") else 0
        p = min(160.,2.5*r.first/math.cos(math.radians(r.start)))
        error = drive = heat = load_work = 0.
        residual = None
        require(len(z.rows)==8,"Eight drive intervals")
        for k,o in enumerate(z.rows):
            left = r.start+min(r.moves,k)*r.step
            right = left+(r.step if k<r.moves else 0)
            q,d = math.radians(left), math.radians(right-left)
            load = r.last if k>=4 else r.first
            on = r.pause is None or k<r.pause
            req = load if on else 0
            require((k,left,right,load,req)==(o.k,o.q0,o.q1,o.load,o.request),"Gate and pose")
            loss = 0.
            if plan=="air":
                target = min(160.,2.5*req/math.cos(q))
                require(close(o.p0,p) and close(o.target,target),"Air preparation and acceptance")
                # Integrate instantaneous torque on a new time mesh. No closed-form primitive.
                def torque(s):
                    gap = (p-target)*math.exp(-math.log(2)*s)
                    force = .02*(target+gap)
                    return 20*math.cos(q+d*s)*force
                x,y = torque(0),torque(1)
                n = 128
                work = d*(x+y+sum((4 if i%2 else 2)*torque(i/n) for i in range(1,n)))/(3*n)
                p += (target-p)/2
                require(close(o.p1,p),"Pressure memory")
            else:
                # Solve both limits directly for joint torque in mN m.
                voltage_bound = max(0.,4*gear-.5*d*gear**2)
                x = y = min(req,2*gear,voltage_bound)
                work = y*d
                amps = y/(10*gear) if gear else 0.
                loss = 200*amps**2
                require(close(o.target,amps) and close(o.p0,0) and close(o.p1,0),"Motor state")
            require(all(close(u,v) for u,v in [(o.tau0,x),(o.tau1,y),(o.drive,work),
                    (o.fixture,load*d-work),(o.copper,loss)]),"Torque and work "+r.name+" "+plan)
            if on:
                error = max(error,abs(load-y))
            if r.pause is not None and k==r.pause+1:
                residual = y
            drive += work
            heat += loss
            load_work += load*d
        verdict = error<=6+1e-10 and (residual is None or residual<=5+1e-10)
        require(z.passed==verdict and close(z.error,error) and
                (z.residual is None if residual is None else close(z.residual,residual)),
                "Drive acceptance")
        require(all(close(u,v) for u,v in [(z.copper,heat),(z.drive,drive),(z.load_work,load_work),
                (z.fixture,load_work-drive),(z.fixture+z.drive,z.load_work)]),"Signed work balance")
        return z

    for rows,totals,doc in [(training,[0,5,6,2],"Lab"),(trial,[2,3,4,3],"Trial")]:
        scores = [0]*4
        printed = (folder/(doc+".tex")).read_text(encoding="utf-8")
        for r in rows:
            tag = r.name+" &"
            candidates = [v for v in printed.splitlines() if v.startswith(tag)]
            require(candidates,"Missing paper rehearsal")
            cells = [v.strip() for v in candidates[-1].split("\\\\")[0].split("&")[-4:]]
            for j,plan in enumerate(plans):
                z = verify(r,plan)
                scores[j] += z.passed
                measured = ([] if r.pause==0 else [z.error])+([] if z.residual is None else [z.residual])
                reported = [float(v) for v in cells[j].split("/")]
                require(len(measured)==len(reported) and all(abs(a-b)<.000501
                        for a,b in zip(measured,reported)),"Printed torque "+r.name+" "+plan)
        require(scores==totals,"Drive score counts")
    feasible = []
    for g in range(10,41):
        results = [verify(r,"M"+str(g)) for r in all_cases]
        if all(z.passed for z in results):
            feasible.append(g)
    require(feasible==list(range(23,30)),"Redesigned gear range")
    require(close(sim(training[0],"M40").copper,10) and close(sim(training[0],"air").error,10),
            "Static shelf example")
    require(sim(trial[3],"air").fixture<0 and close(sim(trial[2],"air").rows[0].tau1,32),
            "Absorption and high-pose ceiling")
    require(close(sim(training[4],"air").residual,10) and
            abs(sim(training[1],"air").rows[4].tau1-30.327606)<1e-6,"Air calculations")
    for pause in [None,*range(7)]:
        for plan in (*plans,"M24"):
            verify(Run("fresh",8,9,8,80,0,pause),plan)
            verify(Run("still",80,0,0,0,80,pause),plan)
    require(verify(Run("boundary",0,0,0,20,20,4),"air").passed,"Equality on residual")
    require(verify(Run("limit",0,0,0,46,46,None),"M20").passed,"Equality on tracking")
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp)/"drive.py"
        script.write_bytes(code.read_bytes())
        script.with_name("practice.csv").write_text(public,encoding="utf-8")
        cli = [sys.executable,"-B",str(script)]
        out = subprocess.check_output(cli+["--plan","air","--trace"],text=True)
        require("challenge" not in out and "6.1954" in out and "95.7760" in out,
                "Standalone public actuator replay")
        out = subprocess.check_output([sys.executable,"-B",str(code),"--gear","24","--reveal"],text=True)
        require(out.count("pass")==12 and "2.2655" in out and "challenge.csv" in out,"Revised gear CLI")
        path = script.with_name("other.csv")
        header = public.splitlines()[0]+"\n"
        line = "probe,20,7,8,50,10,2\n"
        path.write_text(header+line,encoding="utf-8")
        out = subprocess.check_output(cli+["--file",str(path)],text=True)
        require(out.count("probe")==4,"Custom drive path")
        for bad in ("",line+line,"0,0,5,4,5,5,-\n","z,0,5,4,5,5,-,1\n","z,80,1,1,20,20,-\n",
                    "z,0,0,9,50,50,-\n","z,0,0,0,81,40,4\n","z,0,0,0,4,-2,0\n","z,0,11,1,4,5,2\n",
                    "z,1,2.5,4,5,6,-\n","z,0,5,4,5,5,7\n","z,0,5,4,5,5\n"):
            path.write_text(header+bad,encoding="utf-8")
            try:
                read(path)
            except ValueError:
                continue
            raise ValueError("Bad actuator input accepted")
    print("Chapter 18 motor limits, pneumatic work, printed trials and all 31 gear ratios OK.")


def check_agency():
    """Check each gate against a history-based oracle and an impulse balance."""
    import itertools
    import runpy
    import shutil
    import subprocess
    import sys
    import tempfile

    root = ROOT / "Chapter19"
    source = root / "agency.py"
    module = runpy.run_path(str(source))
    read, run = module["read"], module["simulate"]
    plans = ("tap", "lock", "latch", "fresh")
    public, trial = [read(root / n) for n in ("practice.csv", "challenge.csv")]
    text = lambda n: (root / n).read_text(encoding="utf-8")
    bench = text("Bench.html")
    require(text("practice.csv").strip() in bench and "challenge.csv" not in bench, "Bench inputs")
    require([c.name for c in public+trial] ==
            "nominal hold motor return tie twice clear short edge slow late echo".split(), "Agency cases")
    require("11.01327" in text("Project.md") and "7.01952" in text("Incident.md"), "Studio IV record")

    def close(a, b):
        return math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-10)

    def audit(c):
        # Collapse presses into episodes independently of the candidate state machines.
        pauses, resumes = set(c.pause), set(c.resume)-set(c.pause)
        episodes = []
        for p in sorted(pauses):
            if not episodes or p > episodes[-1][1]:
                episodes.append((p, min((i for i in resumes if i>p), default=21)))
        for plan in plans:
            z = run(c, plan)
            x, a, packet = c.load/8, c.load, c.load
            amounts, endpoints = [a], []
            counts = [0, 0, 0]
            require(len(z.rows)==20, "Agency duration")
            for k,r in enumerate(z.rows):
                paused = any(p<=k<g for p,g in episodes)
                grant = max((g for p,g in episodes if g<=k), default=-1)
                here = k not in c.missing
                shut = {"tap":k in pauses, "lock":k>=min(pauses,default=20),
                        "latch":paused, "fresh":paused}[plan]
                # This link always has a one-tick delay. Only the grant tick can be stale.
                act = "hold" if shut else "miss" if not here else (
                    "wait" if plan=="fresh" and k==grant else "write")
                write = act=="write"
                violations = [write and paused, write and not paused and grant==k,
                              not write and here and not paused and grant<k]
                counts = [n+bad for n,bad in zip(counts,violations)]
                err = next((name for name,bad in zip(("blocked","old","lost"),violations) if bad),"-")
                event = ("P" if k in pauses else "")+("R" if k in c.resume else "")
                require((r.tick,r.event,r.paused,r.grant,r.available,r.decision,r.accepted,r.error)==
                        (k,event or "-",paused,grant,here,act,write,err), f"{c.name} {plan} event {k}")
                u = packet if write else 0
                y = x+c.bias
                proposal = max(0,min(8*y,40))
                a1 = u+(a-u)*2**(-20/c.half) if c.half else u
                impulse = 20*u+(a-a1)*c.half/math.log(2)
                x1 = x+(20*c.load-impulse)/200
                actual = r.x,r.reading,r.sample,r.incoming,r.command,r.before,r.after,r.average,r.end_x
                expect = x,y,proposal,packet,u,a,a1,impulse/20,x1
                require(all(close(i,j) for i,j in zip(actual,expect)), f"{c.name} {plan} response {k}")
                x,a,packet = x1,a1,proposal
                endpoints.append(abs(x))
                amounts.append(a)
            require(tuple(counts)==z[:3] and close(z.mean,sum(endpoints)/20)
                    and close(z.final,x), "Decision and tracking metrics")
            require(len(z.checks)==len(episodes), "Missing effort observation")
            for (p,g),(start,status,value) in zip(episodes,z.checks):
                due = p+5
                if g<due and g<20:
                    expected = "short"
                elif due>20:
                    expected = "open"
                else:
                    expected = "ok" if amounts[due]<=5+1e-10 else "high"
                require((p,expected)==(start,status), "Pause interval classification")
                require(value is None if expected in ("open","short") else close(value,amounts[due]),
                        "Left-limit effort reading")

    for c in public+trial:
        audit(c)
    # All combinations of pause, resume and arrival loss at three consecutive ticks.
    for mask in itertools.product(range(8), repeat=3):
        fields = [tuple(k for k,v in enumerate(mask,14) if v&bit) for bit in (1,2,4)]
        audit(module["Run"]("probe",40,-2,1+mask[0]*19,*fields))
    for c in (public[1]._replace(load=0),public[1]._replace(half=100),
              module["Run"]("ends",40,5,0,(0,15,16),(5,9),(6,7)),
              module["Run"]("tail",22,1,200,(0,17),(1,19),(1,2,3,19))):
        audit(c)
    require(run(public[1]._replace(load=0),"tap").blocked==15, "Zero writes are decisions")
    require(run(public[1]._replace(half=100),"fresh").checks[0][1]=="ok", "Effort equality")
    for file,cases,shown in (("Lab.tex",public,("tap","fresh")),("Trial.tex",trial,("latch","fresh"))):
        sheet = text(file).replace(" ","")
        for c in cases:
            outcomes = {p:run(c,p) for p in plans}
            row = [c.name]+["/".join(map(str,z[:3])) for z in outcomes.values()]
            row += [f"{outcomes[p].mean:.4f}" for p in shown]
            require("&".join(row) in sheet, "Printed gate table "+c.name)
    require([sum(run(c,p)[j] for c in public) for p,j in (("tap",0),("lock",2))]==[57,17],
            "Public gate totals")
    require([s for c in trial for _,s,_ in run(c,"fresh").checks]==
            ["ok","short","ok","high","open","ok","ok"], "Review effort outcomes")
    before = run(public[1],"fresh").rows[6]
    fault = module["advance"](before.x,before.before,before.incoming,10,50)
    require([round(v,5) for v in fault]==[2.07369,7.01952,6.41095], "Gate restart")
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        shutil.copy(source,tmp)
        shutil.copy(root/"practice.csv",tmp)
        cli = [sys.executable, "-B", str(tmp/"agency.py")]
        out = subprocess.check_output(cli+["--policy","fresh","--trace"],text=True)
        require(out.count("fresh")==6 and "challenge" not in out and "5.7223" in out, "Public-only CLI")
        samples = text("practice.csv").splitlines(keepends=True)
        path = tmp/"test.csv"
        path.write_text(samples[0]+"probe,40,5,200,0+16,16+19,1+2\n",encoding="utf-8")
        require(subprocess.check_output(cli+["--file",str(path)],text=True).count("probe")==4,
                "Custom event replay")
        for bad in ("",samples[1]*2,"1,1,0,5,-,-,-","x,41,1,5,4,4,-","x,0,0,201,-,-,-",
                    "x,0,6,5,4,4,-","x,10,0,50,20,-,-","x,0,0,5,-,-,0","x,1,0,0,1+1,-,-",
                    "x,1,0,0,2+1,-,-","x,1,0,0,-,-","x,1.2,0,0,-,-,-"):
            path.write_text(samples[0]+bad,encoding="utf-8")
            try:
                read(path)
            except ValueError:
                continue
            raise ValueError("Invalid agency case accepted")
    print("Chapter 19 gate histories, torque integrals, printed trials and Studio IV incident OK.")


def check_failure():
    """Check the independent ticket records and every allowed restart position."""
    import itertools
    import runpy
    import shutil
    import subprocess
    import sys
    import tempfile

    root = ROOT / "Chapter20"
    src = root / "replay.py"
    module = runpy.run_path(str(src))
    read, run, match = (module[key] for key in ("read", "run", "compatible"))
    models, repairs = ("H","S","B","SB"), ("original","gate","lock","rearm")
    public, stress = read(root / "practice.csv"), read(root / "stress.csv")
    docs = {n:(root/n).read_text(encoding="utf-8") for n in
            ("Bench.html","practice.csv","Trial.tex","Lab.tex","Failure.tex","Review.md")}
    require(docs["practice.csv"].strip() in docs["Bench.html"], "Chapter 20 public inputs")
    require(all(n not in docs["Bench.html"] for n in ("Alder","Cedar","challenge.csv","stress.csv")),
            "Chapter 20 hidden trial leaked")
    require([c.name for c in public+stress] ==
            "original press cut joint return silent gap late lost slow last".split(), "Chapter 20 cases")

    # Independent signatures. Missing packets and missing decision records are
    # distinct observations but provide no usable bit for this diagnostic.
    codes = dict(zip(models, ("0000","1010","1100","1110")))
    for m,code in codes.items():
        require("".join(run(c,m).bit for c in public[:4]) == code == module["signature"](m),
                "Chapter 20 predicted column")
    for pattern in itertools.product("01x?",repeat=4):
        expected = [m for m in models if all(v not in "01" or codes[m][i]==v
                                              for i,v in enumerate(pattern))]
        require(match("".join(pattern))==expected, "Chapter 20 evidence handling")
    with (root / "challenge.csv").open(encoding="utf-8",newline="") as f:
        rows = list(csv.reader(f))
    require(rows[0] == ["unit","original","press","cut","joint"], "Trial header")
    diagnoses = {"alder":["SB"],"birch":["B","SB"],"cedar":[],"elm":["S","SB"],"fir":["S"]}
    require([r[0] for r in rows[1:]]==list(diagnoses), "Trial unit list")
    for unit,*bits in rows[1:]:
        code = "".join(bits)
        require(match(code)==diagnoses[unit] and code in docs["Review.md"], "Independent diagnosis")
        line = unit.title()+"&"+"&".join(bits)
        plain = docs["Trial.tex"].replace("\\texttt{x}","x").replace("\\texttt{?}","?")
        require(line in plain.replace(" ",""), "Mismatch with printed evidence")

    # Predict each decision from time intervals without replaying the gate state machine.
    def audit(c,model,repair):
        z = run(c,model,repair)
        r,g = c.restart,c.resume if c.resume>=0 else 20
        forget = model in ("S","SB") and repair=="original"
        bypass = model in ("B","SB") and not c.isolate and repair in ("original","gate")
        x,a,q = c.load/8,c.load,c.load
        counts = [0,0,0]
        writes = []
        require(len(z.rows)==20, "Fault replay duration")
        for k,t in enumerate(z.rows):
            here = k!=c.drop
            improper = forget and r<=k<=g and (not c.repeat or k==r)
            gate = here and (k<4 or improper or (k>g and repair!="lock"))
            writer = "bridge" if here and bypass and k>=r else "gate" if gate else "-"
            write = writer!="-"
            if write:
                writes.append(k)
            flags = [write and 4<=k<g, write and k==g, not write and here and (k<4 or k>g)]
            counts = [v+bad for v,bad in zip(counts,flags)]
            violation = next((name for name,v in zip(("blocked","old","lost"),flags) if v),"-")
            event = "P" if k==4 or c.repeat and k==r+1 else "R" if k==g else "boot" if k==r else "-"
            require((t.k,t.event,t.present,t.gate,t.writer,t.violation)==(k,event,here,gate,writer,violation),
                    f"Fault trace {c} {model} {repair} at {k}")
            if k==9:
                require(math.isclose(z.effort,a,abs_tol=1e-9), "Effort at original deadline")
            u = q if write else 0
            end = u+(a-u)*2**(-20/c.half) if c.half else u
            impulse = 20*u+c.half*(a-end)/math.log(2)
            x1 = x+(20*c.load-impulse)/200
            require(all(math.isclose(v,w,abs_tol=1e-9) for v,w in
                        zip((t.request,t.proposal,t.x,t.before,t.end,t.after),(u,q,x,a,x1,end))),
                    "Chapter 20 impulse and delayed output")
            q,x,a = min(40,max(0,8*x)),x1,end
        bit = "x" if c.drop==r+1 else str(int(r+1 in writes))
        first = next((k for k in writes if k>g),-1)
        require(tuple(counts)==z[1:4] and first==z.first and bit==z.bit and
                math.isclose(x,z.final,abs_tol=1e-9),"Chapter 20 outcomes")

    for c,m,p in itertools.product(public+stress,models,repairs):
        audit(c,m,p)
    for r,press,cut,m,p in itertools.product(range(5,15),range(2),range(2),models,repairs):
        g = max(10,r+2)
        for d,h,grant,drop in [(10,0,-1,r),(20,50,g,g),(40,200,g,g+1),(13,1,18,r+1),(0,50,18,19)]:
            audit(module["Case"]("grid",d,h,r,press,cut,grant,drop),m,p)

    require(run(public[5],"S").blocked==14 and run(public[5],"S").final==0, "Zero writes")
    require(run(public[6],"B").bit=="x", "Missing opportunity")
    for m in ("S","B","SB"):
        z = run(public[0],m)
        require([round(z.rows[6].after,5),round(z.rows[6].end,5)]==[7.01952,2.07369],
                "Original incident")
        require([(t.request,t.x,t.before) for t in z.rows]==
                [(t.request,t.x,t.before) for t in run(public[0],"S").rows], "Output equivalence")
    for p in repairs:
        z = run(public[4],"SB",p)
        line = p.title()+"&"+"&".join(map(str,z[1:4]))+f"&{z.effort:.4f}&"+(
            "---" if z.first<0 else str(z.first))
        require(line in docs["Lab.tex"].replace(" ",""),"Printed public recovery record")
    for c,p in [(stress[0],"original")]+[(case,"rearm") for case in stress]:
        z = run(c,"SB",p)
        line = c.name.title()+"&"+p.title()+"&"+"/".join(map(str,z[1:4]))+f"&{z.effort:.4f}&"
        require(line+("---" if z.first<0 else str(z.first)) in docs["Trial.tex"].replace(" ",""),
                "Printed recovery trial")
    require([run(c,"SB","lock").lost for c in stress]==[9,8,9,0], "Lock denominators")
    for h in (49,51):
        z = run(stress[2]._replace(half=h),"SB","rearm")
        require(f"{z.effort:.4f}" in docs["Review.md"],"Boundary examples")
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(src,tmp)
        shutil.copy(root/"practice.csv",tmp)
        cli = [sys.executable,"-B",str(Path(tmp)/"replay.py")]
        out = subprocess.check_output(cli+["--case","press","--model","S","--trace"],text=True)
        require("4.0317" in out and "alder" not in out,"Builder folder isolation")
        require("none" in subprocess.check_output(cli+["--diagnose","1000"],text=True),"Empty diagnosis")
        path = Path(tmp)/"test.csv"
        header,line = docs["practice.csv"].splitlines(keepends=True)[:2]
        for bad in ("",line+line,"1,10,50,6,0,0,-,-","a,0,5,4,0,0,-,-","a,0,5,15,0,0,-,-",
                    "a,41,0,6,1,1,10,-","a,20,201,7,1,1,10,-","a,20,0,9,1,0,10,-",
                    "a,10,1,7,2,0,-,-","a,10,1,5,1,0,19,0","a,0,1,6,0,0,-,0","a,0,1,6,1,1,-"):
            path.write_text(header+bad,encoding="utf-8")
            try:
                read(path)
            except ValueError:
                continue
            raise ValueError("Bad fault replay input accepted")
    print("Chapter 20 full factorial tests, 256 evidence patterns, 3200 timing cases and printed records OK.")


def check_reliability():
    """Check the Chapter 21 hinge by integrated load and by time slicing."""
    import runpy
    import shutil
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter21"
    api = runpy.run_path(str(folder / "reliability.py"))
    response, worst, bounds = (api[k] for k in ("response", "worst", "bounds"))
    read, score, zero = (api[k] for k in ("read", "score", "upper_zero"))

    def close(a, b):
        return math.isclose(a, b, abs_tol=1e-11, rel_tol=1e-11)

    def predict(d, half, delay=0, time=100):
        active = max(0, time-delay)
        end = d*2**(-active/half)
        angle = (d*active-(d-end)*half/math.log(2))/200
        errors = [k for k, v in (("effort",end), ("travel",angle)) if v>5+1e-10]
        return end, angle, "+".join(errors) or "pass"

    # Independently sum 10 microsecond midpoint slices without using the integral.
    for half in (36, 40, 43.495019368149535, 49, 50, 51, 55):
        for delay in (0, 10, 100):
            a, x, _ = response(20, half, delay)
            travel = sum(1-2**(-max(0, (i+.5)/100-delay)/half)
                         for i in range(10000))/1000
            require(abs(travel-x)<2e-8 and close(a,20*2**(-(100-delay)/half)), "Sliced hinge")
    for time in (0, 2, 10, 80, 100):
        for d in (0, 16, 20, 40):
            a, x, flag = response(d, 50, 10, time)
            ae, xe, fe = predict(d, 50, 10, time)
            require(close(a,ae) and close(x,xe) and flag==fe, "Onset clock")
    require(response(20, 50).status=="pass" and response(20,50.0001).status=="effort",
            "Equality at the effort limit")
    require(response(20,43.495).status=="travel" and response(20,43.4951).status=="pass",
            "Travel edge")
    require(response(40,52).status=="effort+travel", "Keep both reasons")
    for t0, t1 in ((45,55),(47,53)):
        for percent in (80,94,100):
            for lag in (0,10):
                samples = [predict(d, t*percent/100, delay) for d in range(16,21)
                           for t in range(t0,t1+1) for delay in range(lag+1)]
                a, x, ok = worst(20,t0,t1,percent,lag)
                require(close(a,max(v[0] for v in samples)) and close(x,max(v[1] for v in samples))
                        and ok==all(v[2]=="pass" for v in samples), "Two different worst cases")
                require(ok==(percent==94 and t0==47 and lag==0), "Conditional guarantee")

    public = read(folder/"practice.csv")
    challenge = read(folder/"challenge.csv")
    require(set(public)=={"grid","morning"} and set(challenge)=={"evening","prompt","lag"},
            "Practice and trial separation")
    reference = [(16,45,0),(16,55,0),(20,45,0),(20,55,0)]
    for rows, weights, successes in ((public["grid"], [1]*4, [3,3]),
                                     (public["morning"], [45,5,5,45], [95,55]),
                                     (challenge["evening"], [5,45,45,5], [55,95])):
        require([r[:3] for r in rows]==reference and [r.weight for r in rows]==weights,
                "Printed joint conditions")
        for scale, target in zip((80,100),successes):
            require(score(rows,scale)[:2]==(target,sum(weights)), "Use weights")
    for p in range(51):
        rows = [r._replace(weight=7*w)
                for r,w in zip(public["morning"],(50-p,p,p,50-p))]
        require(score(rows,80)[:2]==(7*(100-p),700) and score(rows,100)[:2]==(7*(50+p),700),
                "Fixed marginal histograms")
    for name, delay, winners in (("prompt",0,[0,1]),("lag",10,[1,0])):
        require(challenge[name]==[(20,50,delay,1)] and
                [score(challenge[name],s)[0] for s in (80,100)]==winners, "Fixed deadline")
    book = api["ledger"](folder/"ledger.csv")
    require(book=={"Fast":(95,86,85/86,85/95,94/95),"Stock":(95,94,89/94,89/95,90/95)},
            "Observed and eligible passes")
    require(bounds(4,4,0,0,0)==(0,0,None,None,None)
            and bounds(4,0,0,0,4)==(4,0,None,0,1), "Empty denominators")
    require(close((1-zero(30))**30,.05) and zero(298)>.01>=zero(299), "Exact upper bound")
    for operation, args in ((bounds,(6,0,4,1,0)), (bounds,(1,-1,2,0,0)), (response,(10,0)),
                            (response,(10,40,101)), (zero,(0,)), (score,(public["grid"],0)),
                            (worst,(20,55,45,80)), (worst,(20,45,55,201))):
        try:
            operation(*args)
        except ValueError:
            continue
        raise ValueError(f"Accepted invalid Chapter 21 arguments {args}")

    docs = {p.name:p.read_text(encoding="utf-8") for p in folder.iterdir()
            if p.suffix in (".md",".html",".csv",".tex")}
    require(docs["practice.csv"].strip() in docs["Bench.html"] and
            "evening" not in docs["Bench.html"].lower(), "Bench practice rows")
    require("4.5899" in docs["Reliability.tex"] and "4.95366" in docs["Lab.tex"]
            and "0.285883" in docs["Trial.tex"] and "5.71766" in docs["Review.md"],
            "Worked numerical examples")
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("reliability.py","practice.csv"):
            shutil.copyfile(folder/name,Path(tmp)/name)
        args = [sys.executable,"-B",str(Path(tmp)/"reliability.py"),"--trace","--zero","30"]
        result = subprocess.check_output(args,text=True)
        require("evening" not in result and "9.503385%" in result and "95/100" in result,
                "Isolated practice run")
        args[2] = str(folder/"reliability.py")
        result = subprocess.check_output(args+["--reveal","--scale","94","--box","20","47","53","10"],
                                         text=True)
        require(all(s in result for s in ("5.71766","evening","98.837%","eligible 95","4.20448")),
                "Independent trial report")
        test = Path(tmp)/"bad.csv"
        header, row = docs["practice.csv"].splitlines(keepends=True)[:2]
        for body in ("",row+row,"u,1,2,0,0","u,-1,1,0,1","a,20,0,0,1","u,1,3,101,1",
                     "u,41,1,0,1","u,1,201,0,1","g,1,1,2,1.2","1,20,30,0,1","u,1,2,3"):
            test.write_text(header+body,encoding="utf-8")
            try:
                read(test)
            except ValueError:
                continue
            raise ValueError("Bad Chapter 21 condition accepted")
    print("Chapter 21 torque, integrated motion, worst cases, 51 use patterns and trial records OK.")


def check_verification():
    """Audit each channel independently, then challenge the between-frame bound."""
    import runpy
    import shutil
    import subprocess
    import sys
    import tempfile

    folder = ROOT/"Chapter22"
    api = runpy.run_path(str(folder/"acceptance.py"))
    expected, candidate, verify = (api[k] for k in ("expected","candidate","verify"))
    read, clearance = api["read"], api["clearance"]
    public = read(folder/"practice.csv")
    trial = read(folder/"challenge.csv")
    records = {
        "near": ("pass","clear",837,879.5), "far": ("pass","crossed",976,998.5),
        "sparse": ("pass","open",837,1046), "edge": ("open","clear",837,879.5),
        "clock": ("off-time","clear",694,768.5), "opposed": ("fail","clear",782,847.5),
        "elm": ("pass","crossed",948,974), "ash": ("open","open",840,1050),
        "pine": ("fail","clear",780,830), "oak": ("off-time","conflict",850,None)
    }
    require(list(public)==list(records)[:6] and list(trial)==list(records)[6:], "Trial separation")
    for name,r in {**public,**trial}.items():
        joint = verify(r.end,r.torque,r.q0,r.qend)
        require((joint,*clearance(r.frames,r.speed))==records[name],f"Chapter 22 {name}")
        require(verify(r.end,r.torque,r.q0-870,r.qend-870)==joint,"Shared zero")
        require(clearance(r.frames,None)==("crossed" if records[name][2]>900 else "open",
                                           records[name][2],None),"Withdraw the speed assumption")
        if records[name][3] is not None:
            for i in range(1,len(r.frames)-1):
                reduced = r.frames[:i]+r.frames[i+1:]
                require(clearance(reduced,r.speed)[2]>=records[name][3],"Withholding a camera frame")

    for a in range(4850,5152):
        for d in (4400,4900,4901,5000,5001,5049,5050,5100,5101):
            require(expected(a,d)==(max(a,d)<=5000) and candidate(a,d)==(max(a,d)<=5049),
                    "Display comparator")
            possibilities = {expected(a+i,d+j-k) for i in (-100,100)
                             for j in (-50,50) for k in (-50,50)}
            oracle = "open" if len(possibilities)==2 else "pass" if True in possibilities else "fail"
            require(verify(100,a,300,d+300)==oracle,"Independent error corners")
            require(verify(99,a,300,d+300)=="off-time","Reject wrong timestamp")

    # Reachability from both endpoints. The intersection time is a multiple
    # of 1/(2v) ms on these integer inputs, so the grid attains the bound.
    count = 0
    for speed in (1,3,8,16,20):
        for middle in (-350,0,200,460,700,920):
            for final in (0,400,750,900,990):
                frames = ((0,0),(50,middle),(100,final))
                state,peak,top = clearance(frames,speed)
                if max(abs(middle),abs(final-middle))>speed*50:
                    require(state=="conflict" and top is None, "Impossible track")
                    continue
                upper = max(min(y+step/2,z+(speed*50-step/2))
                            for y,z in ((0,middle),(middle,final))
                            for step in range(100*speed+1))
                verdict = "crossed" if peak>900 else "clear" if upper<=900 else "open"
                require(top==upper and state==verdict,"Between-frame reachability")
                count += 1
    require(count>40 and clearance(((0,0),(100,0)),0)==("clear",0,0),"Constant track")
    require(clearance(((0,0),(100,800)),10)==("clear",800,900),"Equality at line")
    for drop, answer, top in ((700,"clear",880),(920,"crossed",990)):
        track = ((0,0),(50,260),(90,drop),(100,840))
        require(clearance(track,20)==(answer,max(drop,840),top),"New frame on Ash")

    # Independent geometry and Chapter 21 clock predictions.
    previous = runpy.run_path(str(ROOT/"Chapter21"/"reliability.py"))
    r = previous["response"](20,49)
    require(r.status=="pass" and [round(1000*L*math.sin(r.travel/1000)) for L in (180,210)]
            ==[837,976],"One drive, two marks")
    require(1000*math.asin(.9/210)<previous["response"](20,50).travel,"Long lever")
    require(round(previous["response"](20,50,10).torque,5)==5.74349 and
            previous["response"](20,50).torque==5,"Button and drive clocks")
    docs = {p.name:p.read_text(encoding="utf-8") for p in folder.iterdir()
            if p.suffix in (".md",".html",".csv",".tex")}
    require(docs["practice.csv"].strip() in docs["Bench.html"] and
            "0:0|50:300|90:800|100:948" not in docs["Bench.html"],"Public bench only")
    require("89.55" in docs["Verification.tex"] and "879.5" in docs["Review.md"]
            and "4949" in docs["Lab.tex"] and "5130" in docs["Trial.tex"],"Printed numbers")
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("practice.csv","acceptance.py"):
            shutil.copyfile(folder/name,Path(tmp)/name)
        cli = [sys.executable,"-B",str(Path(tmp)/"acceptance.py")]
        def run(*args):
            return subprocess.check_output(cli+list(args),text=True)
        require("candidate True" in run("--probe","5001","4400"),"Exact probe")
        require("879.5" in run("--trace","--case","near") and "elm" not in run(),
                "Independent practice directory")
        require("line open" in run("--case","near","--unbounded"),"Missing speed")
        badfile = Path(tmp)/"other.csv"
        header,line = docs["practice.csv"].splitlines(keepends=True)[:2]
        for body in ("",line+line,"x,100,0,0,0,20,0:0|90:1",
                     "x,100,1,2,3,20,0:0|50:2|50:3|100:4",
                     "a,100,1,2,3,-1,0:0|100:1","a,100,0,1,0,1,0:1|100:1",
                     "a,100,0,0,0,1,0:0|100:1:2","a,0,0,0,0,1,0:0|100:1",
                     "0,100,0,0,0,1,0:0|100:1","a,100,0,1.0,2,1,0:0|100:1",
                     "b,100,0,0,0,?,0:0|100:1000001","x,101,1"):
            badfile.write_text(header+body,encoding="utf-8")
            try:
                read(badfile)
            except ValueError:
                continue
            raise ValueError("Malformed acceptance record")
        badfile.write_text(header+"extra,100,4900,-150,4750,?,0:0|13:-20|75:912|100:870\n",
                           encoding="utf-8")
        fresh = run("--file",str(badfile),"--trace")
        require("spec pass" in fresh and "line crossed" in fresh and "912" in fresh,
                "Fresh camera record")
        cli[2] = str(folder/"acceptance.py")
        require("line conflict" in run("--reveal","--case","oak"),"Trial clock and speed")
    print("Chapter 22 comparator, 2718 error cases, camera paths, geometry and separate trial OK.")



def check_responsibility():
    """Independent paper cases and an event-order test for the Chapter 23 clerk."""
    import itertools
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter23"
    mod = runpy.run_path(str(folder / "replay.py"))
    replay, order = mod["replay"], mod["order"]
    for w in range(0, 201):
        gaps = [c-s for c in range(w-3, w+4) for s in range(98, 103)]
        verdict = "before" if all(x < 0 for x in gaps) else "late" if min(gaps) >= 0 else "open"
        require(order(w) == (min(gaps), max(gaps), verdict), "Clock boundary")

    expected = {
        "ticket": "6b", "clear": "5s 6b", "wrong": "5b", "doubt": "5b",
        "veto": "6b", "tie": "5b 6b", "repair": "9b 13s", "revision": "6b 9s",
        "bay": "9b 13b 14b", "offer": "6b 8s 9b", "recall": "7b 11b", "echo": "6b 10b",
    }
    practice = mod["read_cases"](folder / "practice.csv")
    trial = mod["read_cases"](folder / "challenge.csv")
    require(len(practice) == 8 and len(trial) == 4 and not practice.keys() & trial.keys(), "Trial split")
    require(set(practice) | set(trial) == set(expected), "Case roster")
    for name, log in {**practice, **trial}.items():
        summary = " ".join(f"{i}{a[0]}" for i, _, _, _, a, _ in log if a != "-")
        require(summary == expected[name], name)
    page = (folder / "Bench.html").read_text(encoding="utf-8")
    samples = json.loads(page.split("const samples=", 1)[1].split(";", 1)[0])
    require({k: replay(v) for k, v in samples.items()} == practice, "Offline practice parity")

    # A single request after any ordering of votes, packet and optional interruption.
    resets = ("H", "N", "F", "XA", "XB", "V1A:95", "V1A:105")
    cases = 0
    for extra in resets + ("P", "L", "V1B:94", "V2A:94"):
        for seq in itertools.permutations(("V1A:94", "Y1", "C1", extra)):
            for vote in ("G1", "G1+H", "H+G1", "N+G1", "G1+N"):
                log = replay(" ".join(("H",) + seq + (vote, "G1")))
                good = (extra not in resets and vote == "G1" and
                        seq.index("V1A:94") < seq.index("Y1") < seq.index("C1"))
                require(log[-2][4] == ("start" if good else "block") and log[-1][4] == "block",
                        "Ordering, tie or duplicate start")
                cases += 1
    corrected = replay("H XB V2B:94 C2 Y2 G2 C2 F G2 G2")
    require(all(a != "start" for _, _, _, _, a, _ in corrected), "Late witness disclosure")
    require(replay("H V1A:94 Y1 C1 V1A:96 G1")[-1][2:5] == ("2A", "hold", "block"),
            "Replacement clears old authority")
    require(replay("H N V2A:93 Y2 C2 G2")[-1][4] == "start", "Fresh voluntary return")
    for invalid in ("", "P", "H Y0", "H XA+G1", "H V1A:", "H V1A:-1", "H G1+G1",
                    "H Y1 C1+N", "H H+N+G1", "H Y01", "H " * 501):
        try:
            replay(invalid)
        except ValueError:
            continue
        raise ValueError(f"Invalid tick accepted {invalid[:30]}")
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "extra.csv"
        for invalid in ("case,events\n", "x,y\nx,H\n", "case,events\nx,H\nx,H\n",
                        "case,events\nx,H,extra\n"):
            p.write_text(invalid, encoding="utf-8")
            try:
                mod["read_cases"](p)
            except ValueError:
                continue
            raise ValueError("Malformed replay accepted")
        p.write_text("case,events\nnew,H XB V2B:94 Y2 C2 G2\n", encoding="utf-8")
        cli = [sys.executable, "-B", str(folder / "replay.py")]
        run = lambda *args: subprocess.check_output(cli + list(args), text=True, cwd=td)
        require("new 6=start" in run("--file", str(p)), "New event file")
        require("offer" not in run() and "8=start" in run("--reveal", "--case", "offer"), "Reveal")
    print(f"Chapter 23 clocks, {cases} orderings, practice and reserved files, tie priority and CLI OK.")

def check_intent():
    """Chapter 24. Compare both contracts with independent boundary and erasure checks."""
    import itertools
    import runpy
    import subprocess
    import sys
    import tempfile

    folder = ROOT / "Chapter24"
    mod = runpy.run_path(str(folder / "assess.py"))
    assess, read = mod["assess"], mod["read_rows"]
    practice = read(folder / "practice.csv")
    challenge = read(folder / "challenge.csv")
    desk = (folder / "Bench.html").read_text(encoding="utf-8")
    require(json.loads(re.search(r"const runs=(\[.*\]);", desk)[1]) ==
            [",".join(row) for row in practice], "Archive desk differs from practice")
    require(not any(row[0] in desk for row in challenge), "Archive desk discloses trial")
    expected = {
        "Ink": ("WITHIN", [870, 890]), "Gap": ("OPEN", [870, 1200]),
        "Lip": ("WITHIN", [880, 900]), "Mist": ("OPEN", [900, 920]),
        "Reed": ("OVER", [901, 1200]), "Pine": ("OVER", [938, 958]),
        "Blank": ("OPEN", [0, 1200]), "Pad": ("REJECT", None),
        "Kite": ("OVER", [915, 1200]), "Echo": ("OPEN", [881, 901]),
        "Deck": ("REJECT", None), "Ash": ("WITHIN", [880, 900]),
    }
    require([r[0] for r in practice + challenge] == list(expected), "Archive row identity")
    for row in practice + challenge:
        saved = row[:]
        for version, builder in itertools.product(("v1", "v2"), ("north", "west")):
            a = assess(row, version, builder)
            require((a["status"], a.get("peak_um")) == expected[row[0]], row[0])
            if row[0] == "Kite":
                require(a["witness_ms"] == (75 if (version, builder) == ("v1", "west") else 50),
                        "Witness selection")
        require(saved == row, "Archive row mutated")

    # Compare against direct tests on reported values instead of reusing intervals().
    grid = ("?", "0", "890", "891", "910", "911", "1200")
    prefix = ["Fresh", "A", "um"]
    count = 0
    for slots in itertools.product(grid, repeat=5):
        row = prefix + list(slots)
        x = [None if v == "?" else int(v) for v in slots]
        hits = [i for i, v in enumerate(x) if v is not None and v >= 911]
        leads = [i for i, v in enumerate(x) if v is None or v > 890]
        verdict = "OVER" if hits else "OPEN" if leads else "WITHIN"
        for version, builder in itertools.product(("v1", "v2"), ("north", "west")):
            a = assess(row, version, builder)
            require(a["status"] == verdict, "Boundary error")
            if hits:
                i = hits[0] if version == "v2" or builder == "north" else max(hits, key=x.__getitem__)
                require((a["witness_ms"], a["lower_um"]) == (25*i, x[i]-10), "Wrong witness")
            elif leads:
                require(a["lead_ms"] in [25*i for i in leads], "Unsupported lead")
            require(("witness_ms" in a) == bool(hits) and ("lead_ms" in a) == (verdict == "OPEN"),
                    "Evidence leaked across labels")
        low, high = a["peak_um"]
        for i in range(5):
            if slots[i] != "?":
                edited = row[:]
                edited[i+3] = "?"
                lo, hi = assess(edited)["peak_um"]
                require(lo <= low <= high <= hi, "Erasure narrowed the peak")
                count += 1
    require(assess(prefix+["0"]*5)["peak_um"] == [0, 10], "Lower clipping")
    require(assess(prefix+["1200"]*5)["peak_um"] == [1190, 1200], "Upper clipping")
    for bad in ("-1", "01", " 5", "", "?", "1201", "5.0", "NaN", "1"*5000):
        r = assess(prefix+[bad]*5)
        require(r == dict(case="Fresh", reason="t0", status="REJECT") if bad != "?"
                else r["status"] == "OPEN", "Malformed token or explicit gap")
    for bad, why in [(practice[0][:-1], "fields"), (["!"]+practice[0][1:], "case"),
                     (["X", "A", "mm"]+practice[0][3:], "unit"), (practice[-1], "setup")]:
        reply = assess(bad)
        require(reply["status"] == "REJECT" and reply["reason"] == why and len(reply) == 3,
                "Invalid scope")
    require(assess(challenge[0], "v3") == dict(case="Kite", status="REJECT", reason="version"),
            "Unknown version fallback")
    # Existence of a compatible trajectory under an added step constraint.
    for b, expected_peak in [(0, None), (40, 895), (45, 900), (46, 901)]:
        reachable = {}
        for j, (lo, hi) in enumerate(mod["intervals"](practice[1])):
            if not j:
                reachable = {v: v for v in range(lo, hi+1)}
                continue
            nxt = {}
            for v, peak in reachable.items():
                for u in range(max(lo, v-b), min(hi, v+b)+1):
                    nxt[u] = max(nxt.get(u, 0), peak, u)
            reachable = nxt
        require(max(reachable.values(), default=None) == expected_peak, "Step-bound sensitivity")
    with tempfile.TemporaryDirectory() as wd:
        path = Path(wd) / "fresh.csv"
        header = ",".join(mod["HEADER"]) + "\n"
        row = "Other,A,um,911,0,?,0,930\n"
        for invalid in ("", header, "x,y\n"+row, header+row+row, header+'"unclosed\n'):
            path.write_text(invalid, encoding="utf-8")
            try:
                read(path)
            except (ValueError, csv.Error):
                continue
            raise ValueError("Malformed batch accepted")
        path.write_text(header+row, encoding="utf-8")
        def invoke(*args):
            return subprocess.check_output([sys.executable, "-B", str(folder / "assess.py"), *args],
                                           text=True, cwd=wd)
        require("Kite" not in invoke() and "Kite" in invoke("--reveal"), "Reserved data handling")
        out = json.loads(invoke("--file", str(path), "--version", "v2", "--builder", "west"))
        require(out["witness_ms"] == 0 and path.read_text() == header+row, "Fresh file or time zero")
    print(f"Chapter 24 verified {len(grid)**5} rows, {count} erasures, both briefs, archive and CLI.")

def check_engineering_tools():
    import runpy

    runpy.run_path(str(ROOT / "Chapter25" / "checks.py"))["check"]()

def check_workflows():
    import runpy

    runpy.run_path(str(ROOT / "Chapter26" / "checks.py"))["check"]()


def check_capstone():
    import runpy

    runpy.run_path(str(ROOT / "Chapter27" / "checks.py"))["check"]()


if __name__ == "__main__":
    check_files()
    check_measurement()
    check_judgment()
    check_technique()
    check_calibration_lecture()
    check_signals()
    check_sampling()
    check_handoff()
    check_needs()
    check_structure()
    check_materials()
    check_tradeoffs()
    check_modeling()
    check_energy()
    check_identification()
    check_estimation()
    check_simulation()
    check_interfaces()
    check_computation()
    check_communication()
    check_feedback()
    check_actuation()
    check_agency()
    check_failure()
    check_reliability()
    check_verification()
    check_responsibility()
    check_intent()
    check_engineering_tools()
    check_workflows()
    check_capstone()
    import runpy
    runpy.run_path(str(ROOT / "Workshop" / "checks.py"))["check"]()
    runpy.run_path(str(ROOT / "SO101" / "checks.py"))["check"]()
    runpy.run_path(str(ROOT / "MotorBoard" / "check.py"))["check"]()
