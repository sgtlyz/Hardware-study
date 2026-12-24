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
    print(f"{len(folders)} chapter folders checked. Local links, PDF markers, images and Python syntax OK.")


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


if __name__ == "__main__":
    check_files()
    check_timing()
