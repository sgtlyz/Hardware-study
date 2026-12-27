"""Offline regression for the motion bench. No hardware access."""
import json
import math
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def check():
    review = runpy.run_path(str(HERE / "review.py"))
    api = runpy.run_path(str(HERE / "adapter.py"))
    sample = (HERE / "synthetic.csv").read_text(encoding="ascii")
    rows = sample.splitlines()
    encode = lambda r: "\n".join(r) + "\n"
    result = review["speed"](HERE / "synthetic.csv")
    assert result == dict(target_rpm=35, duration_us=2000000, turns=1.1059,
                          peak_abs_rpm=25.037, final_bias_rpm=-1.582,
                          final_mae_rpm=1.582, at_limit_intervals=0)
    assert api["assess"](dict(origin="synthetic", csv=sample))["turns"] == result["turns"]

    def reject(fn, *args):
        try:
            fn(*args)
        except ValueError:
            return
        raise AssertionError("malformed evidence accepted")

    for case in [dict(path="test.csv"), dict(origin="test", csv=sample),
                 dict(origin="bench", csv=sample, output=1)]:
        reject(api["assess"], case)
    corrupt = [rows[:-1], rows[:6]+rows[7:], rows[:1]+rows, rows+[""], rows[1:]]
    for index, field, val in [(2,0,"0"), (3,1,"-1"), (7,2,"141"), (4,3,"20"),
                              (3,4,"EDGE"), (-1,2,"1"), (-1,4,"STILL")]:
        copy = rows.copy()
        r = copy[index].split(",")
        r[field] = val
        copy[index] = ",".join(r)
        corrupt.append(copy)
    for case in corrupt:
        reject(api["assess"], dict(origin="synthetic", csv=encode(case)))

    def pose(angle, rate=0):
        a = math.radians(angle)
        return "us,ax,ay,az,gy\n" + "".join(
            f"{i*20500},{9.81*math.sin(a)},0,{9.81*math.cos(a)},{rate}\n"
            for i in range(50))
    with tempfile.TemporaryDirectory() as wd:
        zero, tilt = (Path(wd) / n for n in ["zero.csv","tilt.csv"])
        zero.write_text(pose(1))
        for a, ref in [(16,20), (28,None), (41,35), (55,None)]:
            tilt.write_text(pose(a))
            assert review["compare"](zero,tilt)["proposed_rpm"] == ref
        for case in [pose(0, 1), pose(0, float("nan")), pose(90), pose(5)[:-30],
                     pose(5).replace("20500,", "90000,", 1)]:
            tilt.write_text(case)
            reject(review["pose"], tilt)
        for grant in [False, True]:
            args = [sys.executable, "-B", str(HERE / "adapter.py"), "--trace"]
            data = json.loads(subprocess.check_output(args + (["--allow"] if grant else []),
                                                       cwd=wd, timeout=15))
            calls = [e for e in data["events"] if e["request"]["method"] == "tools/call"]
            assert len(calls) == int(grant)
            if grant:
                assert calls[0]["reply"]["result"]["structuredContent"]["final_mae_rpm"] == 1.582
    for filename, pages in [("Guide",6),("Studio",12)]:
        tex = (HERE / (filename+".tex")).read_text(encoding="utf-8")
        assert tex.count("\\head{" if filename=="Guide" else "\\slide{") == pages
        pdf = (HERE / (filename+".pdf")).read_bytes()
        assert pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:]
    for i in range(28):
        s = (HERE.parent / f"Chapter{i:02}" / "README.md").read_text(encoding="utf-8")
        assert s.count("../Workshop/motion-review/SKILL.md" if i < 20 else "../SO101/pick-review/SKILL.md") == 1 and f"Keep {i:02}-" in s
    assert "constexpr bool ENABLE_BENCH = false;" in (HERE / "Drive/Drive.ino").read_text()
    print("Workshop verified. 28 handoffs, pose selection, speed metrics, 12 rejected logs, withheld and granted stdio. Hardware untested.")


if __name__ == "__main__":
    check()
