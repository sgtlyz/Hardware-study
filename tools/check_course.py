"""Run with Python 3 from any directory. No network, packages or notebook execution."""
import csv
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
    folders.extend(sorted(ROOT.glob("Studio[0-9][0-9]")))
    index = (ROOT / "README.md").read_text(encoding="utf-8")
    docs = [ROOT / "README.md", ROOT / "CONTRIBUTING.md"]
    for folder in folders:
        require(folder.name + "/README.md" in index, "Missing from index: " + folder.name)
        docs.extend(folder.glob("*.md"))
        for file in folder.glob("*.tex"):
            pdf = file.with_suffix(".pdf").read_bytes()
            require(pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:], str(file))
            source = file.read_text(encoding="utf-8")
            for asset in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", source):
                if not asset.startswith("#"):
                    require((folder / asset).is_file(), "Missing photo: " + asset)
        for file in folder.glob("*.ipynb"):
            cells = json.loads(file.read_text(encoding="utf-8"))["cells"]
            for cell in cells:
                if cell["cell_type"] == "code":
                    compile("".join(cell["source"]), str(file), "exec")
    for doc in docs:
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            dest = doc.parent / unquote(link.split("#")[0])
            require(dest.is_file(), f"Broken link in {doc.name}: {link}")
    print(f"{len(folders)} course folders checked. Local links, PDF markers, images and Python syntax OK.")


def records(name):
    with (ROOT / "Chapter02" / name).open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            low, high = float(row["low_V"]), float(row["high_V"])
            yield row.get("recorder"), int(row["time_us"]), (low + high) / 2, (high - low) / 2


def check_timing():
    (_, t1, m1, d1), (_, t2, m2, d2) = records("fit.csv")
    require((t1, t2) == (1, 2) and d1 > d2 > 0, "Calibration design")
    tau = (t2-t1) / math.log(d1/d2)
    require(math.isclose(tau, 1/math.log(2)), "Gap does not halve")
    require(all(math.isclose(m, 1.65) for m in (m1, m2)), "Calibration center")
    require(math.isclose(d1*math.exp(t1/tau), 1.5), "Precharge")
    decisions = {}
    for label, t, center, gap in records("validation.csv"):
        require(abs(gap-1.5*math.exp(-t/tau)) <= .001, "Unexpected gap")
        require(math.isclose(center, {"A": 1.65, "B": 1.67}[label]), "Unexpected center")
        worst = abs(center-1.65) + gap
        decisions[label, t] = worst + .001 <= .010
    require(decisions == {("A", 4): False, ("A", 8): True,
                          ("B", 4): False, ("B", 8): False}, "Wrong decision table")
    require(math.ceil(1.04*math.log(8192)/.26) == 37, "Conservative ticks")
    require(math.ceil(1.04*math.log(360)/.26) == 24, "Midpoint ticks")
    def slope(x):
        return (100-200*x)*math.log(8192*x)+(1+100*x*(1-x))/x
    lo, hi = .52923, .52924
    require(slope(lo) > 0 > slope(hi), "Stationary point bracket")
    worst_upper = .04*(1+100*lo*(1-lo))*math.log(8192*hi)
    require(.26*33 < 1.04*math.log(4096) < worst_upper < .26*34, "Tight ticks")
    print("Chapter 02 calibration, held-out readings and timing bounds OK.")


def check_sampling():
    """Check the Chapter 03 clocks without resampling the recorded data."""
    folder = ROOT / "Chapter03"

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
    print("Chapter 03 acquisition times, alias pairs, residuals and filter checks OK.")


def check_judgment():
    """Recompute the two classroom scores and audit both lists from the source data."""
    folder = ROOT / "Studio01"
    case = (folder / "Case.tex").read_text(encoding="utf-8")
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
    print("Studio 01 installation scores, trial data and inspection lists OK.")


def check_technique():
    """Run the companion's calculations and compare to independently specified cases."""
    import runpy
    module = runpy.run_path(str(ROOT / "Studio01" / "replay.py"))
    calibrate, trial = module["calibrate"], module["trial"]
    require((calibrate(77, 47), calibrate(77, 43)) == (75, 79), "R3 endpoints")
    require((calibrate(78, 45), calibrate(78, 45, 67)) == (78, 75), "Scale error")
    require(math.isclose(calibrate(71.5, 46.5, 66.5), 70), "Fresh offset")
    for angle in (45, 65):
        require(trial(angle) == ((angle, angle), (angle, angle)), "Fit points")
    require(trial(75)[1] == (73, 77), "Unchanged endpoint")
    require(all(math.isclose(value, target) for value, target in
                zip(trial(70)[1], (70-5/6, 70+5/6))), "Held-out angle")
    require(module["smooth"]([1, 2, 3, 4], 3) == [None, None, 2, 3], "Window timing")
    rows = list(module["replay"]())
    for label, raw, third_sums, means in [
        ("A", [-10, 10, 10, 10], [10, 10, 10, 30], [6, 6, 6, 6]),
        ("B", [-10]*4, [10, -10, -30, -30], [6, 2, -2, -6]),
    ]:
        observations = [r[1:] for r in rows if r[0] == label]
        expected = list(zip([0, 10, 20, 30], raw, [s/3 for s in third_sums], means))
        require(observations == expected, f"Motion sequence {label}")
    print("Studio 01 calibration, independent angle and moving averages OK.")


if __name__ == "__main__":
    check_files()
    check_judgment()
    check_technique()
    check_timing()
    check_sampling()
