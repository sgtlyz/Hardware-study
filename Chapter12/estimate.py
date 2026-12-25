"""A timestamped pencil trace. Python 3 standard library, angles in degrees."""
import argparse
import csv
import math
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
FIELDS = "run,t_ms,arrival_ms,reading_deg,ref_deg,ref_plus1_deg".split(",")
STEP = 4               # ms
TARGET = 8             # ms from the nominal sample, 7 ms after the decision
MAX_AGE = 5            # ms
MARGIN = .040          # deg
R = .020**2            # deg^2
SIGMA_A = 400.         # deg/s^2, independent constant acceleration per 4 ms
MODELS = ("hold", "average", "kalman")


class Packet(NamedTuple):
    stamp: int
    arrival: int
    y: float


class State(NamedTuple):
    s: float            # deg
    v: float            # deg/s
    p: float            # angle variance
    c: float            # cross covariance
    u: float            # velocity variance


class Estimate(NamedTuple):
    at_stamp: float
    now: float
    ahead: float
    age: int
    call: str


def read(path):
    packets, reference = [], {}
    run = None
    with Path(path).open(newline="", encoding="utf-8-sig") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != FIELDS:
            raise ValueError("Expected " + ",".join(FIELDS))
        for i, r in enumerate(rows):
            try:
                if None in r or None in r.values():
                    raise ValueError("column count")
                name, t, delivery, signal, stamp, now = (r[k] for k in FIELDS)
                t = int(t)
                if not name.strip() or (i and name != run) or t != i*STEP:
                    raise ValueError("one run, 4 ms grid from zero")
                run = name
                a, b = float(stamp), float(now)
                if not all(map(math.isfinite, (a, b))):
                    raise ValueError("missing reference")
                reference[t], reference[t+1] = a, b
                if not delivery and not signal and i:
                    continue
                arrival, y = int(delivery), float(signal)
                if not t <= arrival < t+STEP or not math.isfinite(y) or (not i and arrival>1):
                    raise ValueError("need ordered packets and an initial reading by 1 ms")
                packets.append(Packet(t, arrival, y))
            except ValueError as exc:
                raise ValueError(f"{path}, line {rows.line_num}: {exc}") from exc
    if TARGET not in reference:
        raise ValueError("need at least three grid rows")
    return run, packets, reference


def advance(x, sigma=SIGMA_A):
    """One prediction on the 4 ms grid. Q = sigma^2 G G^T."""
    s, v, p, c, u = x
    d = STEP/1000
    g = .5*d*d
    q = sigma*sigma
    return State(s+d*v, v, p+2*d*c+d*d*u+q*g*g, c+d*u+q*g*d, u+q*d*d)


def correct(x, y):
    """Angle update with one fresh measurement. Use the prior for every term."""
    s, v, p, c, u = x
    innovation = y-s
    ks, kv = p/(p+R), c/(p+R)
    return State(s+ks*innovation, v+kv*innovation, R*ks, R*kv, u-kv*c)


def decision(value, age, margin=MARGIN):
    if age > MAX_AGE or abs(value) <= margin:
        return "wait"
    return "past" if value > 0 else "short"


def forecast(t, available, sigma=SIGMA_A, alpha=.25, margin=MARGIN):
    """At t+1 ms, replay only the delivered prefix. No reference argument."""
    if t < 0 or t % STEP or not available or available[0].stamp != 0:
        raise ValueError("missing initial packet or invalid grid time")
    if not (0 < alpha <= 1 and sigma >= 0 and margin >= 0 and
            all(map(math.isfinite, (alpha, sigma, margin)))):
        raise ValueError("invalid settings")
    by_stamp = {}
    for packet in available:
        if not (packet.stamp <= packet.arrival <= t+1 and packet.stamp % STEP == 0
                and packet.stamp >= 0 and packet.stamp not in by_stamp and math.isfinite(packet.y)):
            raise ValueError("duplicate, invalid or unavailable packet")
        by_stamp[packet.stamp] = packet.y
    last = max(by_stamp)
    age = t+1-last
    # First measurement initializes position once. Independent initial speed prior.
    avg = by_stamp[0]
    x = State(avg, 0., R, 0., 10.**2)
    for j in range(STEP, t+1, STEP):
        x = advance(x, sigma)
        if j in by_stamp:
            avg += alpha*(by_stamp[j]-avg)
            x = correct(x, by_stamp[j])

    def emit(s, v=0.):
        target = s + TARGET/1000*v
        return Estimate(s, s+.001*v, target, age, decision(target, age, margin))

    return {"hold":emit(by_stamp[last]), "average":emit(avg), "kalman":emit(x.s,x.v)}


def replay(packets, end, **settings):
    # Each sealed forecast survives later packet arrivals.
    return {t:forecast(t, [p for p in packets if p.arrival <= t+1], **settings)
            for t in range(0, end-TARGET+1, STEP)}


def score(log, reference, model):
    errors = [[], [], []]
    calls = wrong = 0
    for t, row in log.items():
        out = row[model]
        for errs, pred, lag in zip(errors, out[:3], (0, 1, TARGET)):
            errs.append(pred-reference[t+lag])
        if out.call != "wait":
            calls += 1
            truth = reference[t+TARGET]
            wrong += (truth <= 0 if out.call == "past" else truth >= 0)
    rmse = [math.sqrt(sum(e*e for e in col)/len(col)) for col in errors]
    return (*rmse, max(map(abs,errors[2])), calls, wrong)


def report(path, trace=False):
    run, packets, truth = read(path)
    end = max(truth)-1
    log = replay(packets, end)
    print(f"{run} / {len(log)} decisions / target 7 ms after decision / degrees")
    print("method    stamp_RMS now_RMS future_RMS future_peak  calls  wrong")
    for model in MODELS:
        a,b,c,d,n,w = score(log,truth,model)
        print(f"{model:8} {a:10.5f} {b:7.5f} {c:10.5f} {d:11.5f} {n:6} {w:6}")
    if trace:
        print(" t   q age  hold    avg    KF(t)  KF(q)  KF(t+8)  call   ref(t+8)")
        for t,row in log.items():
            k = row["kalman"]
            print(f"{t:2} {t+1:3} {k.age:3} {row['hold'].ahead:7.4f} {row['average'].ahead:7.4f}"
                  f" {k.at_stamp:7.4f} {k.now:7.4f} {k.ahead:7.4f}  {k.call:5} {truth[t+TARGET]:8.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true", help="Show all decision times")
    parser.add_argument("--reveal", action="store_true", help="Also score the reserved run")
    parser.add_argument("--folder", type=Path, default=HERE)
    args = parser.parse_args()
    try:
        report(args.folder/"practice.csv", args.trace)
        if args.reveal:
            report(args.folder/"challenge.csv", args.trace)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
