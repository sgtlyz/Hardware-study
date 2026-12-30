"""Offline review of an exported CSV. No serial, upload, device or approval API."""
import argparse
import csv
import io
import json
import math
from pathlib import Path
from statistics import mean, median

CPR = 12 * 100.37


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(path, header):
    with open(path, "rb") as f:
        raw = f.read(16385)
    require(len(raw) <= 16384, "too large")
    return parse(raw, header)


def parse(raw, header):
    rows = list(csv.reader(io.StringIO(raw.decode("ascii")), strict=True))
    require(rows and rows[0] == header.split(","), "header")
    require(all(len(r) == len(rows[0]) for r in rows), "row width")
    return rows[1:]


def pose(path):
    rows = read(path, "us,ax,ay,az,gy")
    require(len(rows) == 50, "need one complete stationary capture")
    angles, last = [], None
    for stamp, *data in rows:
        us = int(stamp)
        require(0 <= us <= 2000000 and (last is None or 15000 <= us-last <= 35000),
                "pose clock")
        last = us
        x, y, z, rate = map(float, data)
        require(all(map(math.isfinite, (x,y,z,rate))), "nonfinite")
        require(9.3 <= math.hypot(x,y,z) <= 10.3 and abs(y) <= 1.2 and z >= 5
                and abs(rate) <= 0.12, "inspect pose, alignment or motion")
        angles.append(math.degrees(math.atan2(x,z)))
    require(max(angles)-min(angles) <= 3, "unstable")
    return median(angles)


def compare(zero, sample):
    flat = pose(zero)
    require(abs(flat) <= 5, "inspect flat reference")
    a = pose(sample)-flat
    # Reserve a dead band and reject extrapolation. No write path to firmware.
    choice = 20 if 10 <= a <= 20 else 35 if 35 <= a <= 45 else None
    return dict(angle_deg=round(a, 3), proposed_rpm=choice,
                finding="compare with fixture" if choice else "hold")


def speed(path):
    return intervals(read(path, "us,ticks,pwm,target,state"))


def intervals(rows):
    require(2 <= len(rows) <= 51, "length")
    last = ticks = target = None
    errors, end = [], []
    low = high = 0
    quiet = 0
    for i, (s,n,d,r,state) in enumerate(rows):
        us, count, duty, ref = map(int, (s,n,d,r))
        require(0 <= duty <= 140 and ref in (20,35), "bounds")
        if i == 0:
            require(us == count == 0 and duty > 0, "start")
            target = ref
        else:
            require(40000 <= us-last <= 45000 and last < 2000000, "late or missing interval")
            rpm = 60e6*(count-ticks)/(CPR*(us-last))
            require(0 <= rpm <= 80, "direction or range")
            quiet = quiet + us - last if count == ticks else 0
            require(quiet < 120000, "missing counts")
            require(ref == target, "changed target")
            errors.append(rpm-ref)
            if last >= 1500000:
                end.append(rpm-ref)
        if i == len(rows)-1:
            require(state == "DONE" and duty == 0 and us >= 2000000, "incomplete trial")
        else:
            require(state == "RUN", "interrupted trial")
            # Each RUN command applies until the next row. DONE has no interval.
            low += duty == 0
            high += duty == 140
        last, ticks = us, count
    require(end, "no final window")
    return dict(target_rpm=target, duration_us=last, turns=round(ticks/CPR,4),
                peak_abs_rpm=round(max(map(abs,errors)),3),
                final_bias_rpm=round(mean(end),3), final_mae_rpm=round(mean(map(abs,end)),3),
                at_limit_intervals=low+high, at_zero_intervals=low, at_max_intervals=high)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("origin", choices=["synthetic","bench"])
    p.add_argument("job", choices=["pose","speed"])
    p.add_argument("files", type=Path, nargs="+")
    args = p.parse_args()
    if len(args.files) != (2 if args.job == "pose" else 1):
        p.error("pose takes ZERO SAMPLE. speed takes RUN.")
    try:
        out = (compare if args.job == "pose" else speed)(*args.files)
    except (OSError, ValueError, OverflowError, csv.Error) as e:
        p.error("HOLD. " + str(e))
    print(json.dumps(dict(origin_as_declared=args.origin, **out)))


if __name__ == "__main__":
    main()
