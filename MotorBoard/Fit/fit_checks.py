"""Independent box arithmetic for fit.scad. Use --render to measure the exported meshes."""
import argparse
from math import isclose
from pathlib import Path
import shutil
import subprocess
import tempfile


CASES = [
    # Label, changes from the teaching geometry, overlap volumes in mm^3, strict gap
    ("R1", {"revision": 1}, (44.0, 19.2), False),
    ("R2", {"revision": 2}, (0, 0), True),
    ("wide plug", {"revision": 2, "plug_w": 15}, (12, 0), False),
    ("shifted plug", {"revision": 2, "plug_shift": 1.5}, (6, 0), False),
    ("shifted tail", {"revision": 2, "tail_shift": 1.5}, (0, 2.4), False),
    ("deep tail", {"revision": 2, "tail_depth": 3.2}, (0, 1.6), False),
    ("just touching", {"revision": 2, "plug_w": 14}, (0, 0), False),
]


def overlap(a, b, c, d):
    return max(0, min(b, d) - max(a, c))


def predict(revision, plug_w=12, plug_shift=0, tail_depth=2.4, tail_shift=0):
    """Default board and both stock revisions, with four gauge parameters free."""
    width, sill, recess = (10, 6.1, 0) if revision == 1 else (14, 4.1, 6)
    inside = overlap(plug_shift-plug_w/2, plug_shift+plug_w/2, -width/2, width/2)
    plug_loss = 2 * (6*plug_w - inside * overlap(5.1, 11.1, sill, 13))
    free_length = overlap(tail_shift-2, tail_shift+2, -recess/2, recess/2)
    tail_loss = 2 * (4*tail_depth - free_length * min(tail_depth, 3))
    gaps = ((width-plug_w)/2 - abs(plug_shift), 5.1-sill,
            (recess-4)/2 - abs(tail_shift), 3-tail_depth)
    return (plug_loss, tail_loss), gaps


def check(actual, expected, label):
    if not isclose(actual, expected, abs_tol=0.002):
        raise ValueError(f"{label} expected {expected}, got {actual}")


def mesh(tmp, part, **changes):
    """Read OpenSCAD's ASCII STL directly. Each oriented facet contributes a tetrahedron."""
    path = Path(tmp) / f"{part}.stl"
    cmd = ["openscad", "--hardwarnings", "--export-format", "asciistl",
           "-o", str(path), "-D", f'part="{part}"']
    for key, value in changes.items():
        cmd += ["-D", f"{key}={value}"]
    job = subprocess.run(cmd + [str(Path(__file__).with_name("fit.scad"))],
                         capture_output=True, text=True)
    if job.returncode or "ERROR:" in job.stderr or "WARNING:" in job.stderr:
        raise RuntimeError(job.stderr)
    points = [tuple(map(float, line.split()[1:]))
              for line in path.read_text().splitlines() if line.strip().startswith("vertex ")]
    if not points or len(points) % 3:
        raise ValueError("Expected complete triangles")
    volume = 0.0
    for i in range(0, len(points), 3):
        (a,b,c), (d,e,f), (g,h,j) = points[i:i+3]
        volume += a*(e*j-f*h) - b*(d*j-f*g) + c*(d*h-e*g)
    dims = tuple(max(axis)-min(axis) for axis in zip(*points))
    return abs(volume)/6, dims


def run(render=False):
    if render and not shutil.which("openscad"):
        raise RuntimeError("Add OpenSCAD to PATH for the optional mesh comparison")
    print("                         gaps (mm)                  interference (mm^3)")
    print("case              side   sill   relief  floor       plug   tail    all gaps > 0")
    for label, settings, expected, clear in CASES:
        volumes, gaps = predict(**settings)
        for v, target in zip(volumes, expected):
            check(v, target, label)
        if (min(gaps) > 0) != clear:
            raise ValueError(f"Wrong gap decision for {label}")
        s, b, r, f = gaps
        print(f"{label:16} {s:5.2f}  {b:5.2f}   {r:5.2f}  {f:5.2f}     "
              f"{volumes[0]:5.2f}  {volumes[1]:5.2f}    {clear}")
    if not render:
        return
    with tempfile.TemporaryDirectory(prefix="fit-check-") as tmp:
        for label, settings, expected, _ in CASES:
            full, _ = mesh(tmp, "base", **settings)
            for part, target in zip(("plug_trim", "tail_trim"), expected):
                remaining, _ = mesh(tmp, part, **settings)
                check(full-remaining, target, f"{label} {part}")
        for rev in (1, 2):
            for part, expected in (("coupon", (29,24,13)), ("blade", (26,20,4)),
                                   ("plug", (14,12,6))):
                _, dims = mesh(tmp, part, revision=rev)
                for actual, target in zip(dims, expected):
                    check(actual, target, part)
    print("Both coupon sets and all seven interference cases agree with OpenSCAD meshes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render", action="store_true", help="also run OpenSCAD and read temporary STL files")
    run(parser.parse_args().render)
