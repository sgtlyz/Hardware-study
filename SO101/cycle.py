"""One reviewed trajectory. No port discovery, motor connection or automatic retries."""
from math import ceil, isfinite
from time import monotonic, sleep

FIELDS = ("shoulder_pan.pos","shoulder_lift.pos","elbow_flex.pos",
          "wrist_flex.pos","wrist_roll.pos","gripper.pos")
STEPS = ("rest","above","approach","grasp","lift","transfer","lower",
         "release","retreat","park")
PERIOD = 0.05


def need(condition, reason):
    if not condition:
        raise ValueError("HOLD. " + reason)


def vector(row):
    need(type(row) is dict and set(row) == set(FIELDS), "six named positions required")
    out = [row[k] for k in FIELDS]
    need(all(type(x) in (int,float) and isfinite(x) for x in out), "invalid position")
    return tuple(out)


def plan(record, station, revision):
    need(station in ("A","B") and type(revision) is str and revision.strip(), "identity")
    need(type(record) is dict and set(record)=={"station","revision","low","high","poses"}
         and record["station"] == station and record["revision"] == revision, "wrong route")
    lo,hi = vector(record["low"]),vector(record["high"])
    need(all(-180 <= a < b <= 180 for a,b in zip(lo,hi)) and lo[-1]>=0 and hi[-1]<=100,
         "check units and limits")
    poses = record["poses"]
    need(type(poses) is dict and set(poses)==set(STEPS), "one pose per step")
    points = [vector(poses[k]) for k in STEPS]
    for q in points:
        need(all(a <= x <= b for a,x,b in zip(lo,q,hi)), "outside fixture limits")
    need(points[0] == points[-1], "finish at supported rest")
    need(points[2][:5] == points[3][:5] and points[6][:5] == points[7][:5],
         "arm must pause during jaw change")
    need(points[2][-1] > points[3][-1] and points[6][-1] < points[7][-1], "jaw sequence")
    samples = []
    for name,a,b in zip(STEPS[1:],points,points[1:]):
        if name not in ("grasp","release"):
            need(a[-1] == b[-1], "unexpected jaw change")
        # At most 0.5 degrees or one jaw unit per nominal 50 ms sample.
        n = max(1,ceil(max(abs(y-x)/h for x,y,h in zip(a,b,[.5]*5+[1.]))))
        for k in range(1,n+1):
            samples.append((name,tuple(x+(y-x)*k/n for x,y in zip(a,b))))
        samples.extend([(name,b)]*8)
    need(len(samples) <= 1200, "reconsider a path over 60 nominal seconds")
    return lo,hi,points[0],samples


def near(a,b,threshold):
    return max(abs(x-y) for x,y in zip(a,b)) <= threshold


def run_once(robot, record, station, revision, permit, log, clock=monotonic, wait=sleep):
    """Instructor integration seam. Caller owns physical stop, fault handling and shutdown.
    permit() is a fresh local interlock reading. log is an initially empty list.
    No code in this module creates or arms hardware.
    """
    need(not log, "start a fresh trial log")
    start = clock()
    last = None
    try:
        lo,hi,previous,samples = plan(record,station,revision)
        for name,target in samples + [("verify",previous)]:
            stamp = clock()
            row = dict(seconds=stamp-start, phase=name)
            log.append(row)
            need(permit() is True, "operator release")
            raw = robot.get_observation()
            # Save a snapshot even if the sample has the wrong fields or fails a limit.
            row["observation"] = raw.copy() if type(raw) is dict else raw
            observed = vector(raw)
            row["measured"] = observed
            need(all(l <= x <= h for x,l,h in zip(observed,lo,hi)), "feedback out of bounds")
            need(near(observed,previous,1.0 if last is None or name=="verify" else 3.0),
                 "initial, tracking or final discrepancy")
            now = clock()
            need(permit() is True and now-stamp <= PERIOD and
                 (last is None or 0 <= now-last <= .10), "lost enable or late sample")
            if name == "verify":
                break
            row["requested"] = target
            sent = vector(robot.send_action(dict(zip(FIELDS,target))))
            row["sent"] = sent
            need(near(sent,target,1e-5), "command clipped")
            previous = target
            last = now
            elapsed = clock()-stamp
            need(0 <= elapsed <= PERIOD and permit() is True, "overrun or release")
            wait(PERIOD-elapsed)
    except Exception as exc:
        if not log:
            log.append(dict(seconds=0., phase="preflight"))
        log[-1].update(stop_seconds=clock()-start, stop_reason=str(exc) or type(exc).__name__)
        raise
    return "CHECK VIDEO"


def synthetic():
    """Deliberately incomplete geometry for software tests. No physical route is supplied."""
    def pose(a,g):
        return dict(zip(FIELDS,[a,0,0,0,0,g]))
    return dict(station="A",revision="toy",low=dict(zip(FIELDS,[-5]*5+[20])),
                high=dict(zip(FIELDS,[5]*5+[80])),
                poses={k:pose(a,g) for k,(a,g) in zip(STEPS,[
                    (0,60),(1,60),(2,60),(2,40),(1,40),(-1,40),(-2,40),(-2,60),(-1,60),(0,60)])})


if __name__ == "__main__":
    ref = synthetic()
    print("SYNTHETIC. Test the schedule only.",len(plan(ref,"A","toy")[3]),"samples")
