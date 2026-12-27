"""Fixed-view color exercise. A finding never grants motion."""
import argparse
import json
from pathlib import Path

KEYS = ("nw","ne","sw","se","A","B","rimL","rimR","tray")
# Fractional coordinates of small windows in a cropped overhead image.
CENTERS = ((.10,.15),(.90,.15),(.10,.85),(.90,.85),(.25,.5),(.50,.5),
           (.65,.5),(.85,.5),(.75,.5))


def inspect(data):
    if type(data) is not dict or set(data) != set(KEYS):
        raise ValueError("missing or additional window")
    if any(type(x) is not str or x not in ("green","red","white","blue","unknown")
           for x in data.values()):
        raise ValueError("bad color label")
    if any(data[k] != "green" for k in KEYS[:4]) or any(data[k] != "blue" for k in KEYS[6:8]):
        return "HOLD"
    colors = (data["A"], data["B"], data["tray"])
    return {("red","white","blue"): "A", ("white","red","blue"): "B",
            ("white","white","red"): "CHECK_TRAY"}.get(colors, "HOLD")


def color(pixel):
    r,g,b = pixel
    if min(pixel) >= 150 and max(pixel)-min(pixel) <= 40:
        return "white"
    if r >= 130 and r-max(g,b) >= 60:
        return "red"
    if g >= 100 and g-max(r,b) >= 35:
        return "green"
    if b >= 110 and b-max(r,g) >= 45:
        return "blue"
    return "unknown"


def sample(width, height, pixel):
    if min(width,height) < 200:
        raise ValueError("need at least 200 pixels on each side")
    half = int(.022 * min(width,height))
    out = {}
    for name,(x,y) in zip(KEYS,CENTERS):
        cx,cy = int(x*width),int(y*height)
        votes = {}
        for i in range(cx-half,cx+half+1):
            for j in range(cy-half,cy+half+1):
                c = color(pixel(i,j))
                votes[c] = votes.get(c,0)+1
        top = max(votes,key=votes.get)
        out[name] = top if votes[top] >= .80*(2*half+1)**2 else "unknown"
    return out


def from_photo(path):
    from PIL import Image, ImageOps
    with Image.open(path) as source:
        im = ImageOps.exif_transpose(source).convert("RGB")
        return sample(*im.size,lambda x,y: im.getpixel((x,y)))


def verdict(before, after=None):
    prior = inspect(before)
    candidate = prior if prior in ("A","B") else None
    result = "REVIEW" if candidate else "HOLD"
    if after is not None:
        result = "CHECK_VIDEO" if candidate and inspect(after) == "CHECK_TRAY" else "HOLD"
    return dict(proposed_station=candidate, finding=result, motion_authorized=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("photos", nargs="*", type=Path)
    args = p.parse_args()
    if len(args.photos)>2:
        p.error("use a before image and optionally one after image")
    try:
        if args.photos:
            views = [from_photo(path) for path in args.photos]
            print(json.dumps(dict(observed_windows=views, **verdict(*views))))
        else:
            demos = json.loads(Path(__file__).with_name("cases.json").read_text())
            for case, views in demos.items():
                print("SYNTHETIC",case,verdict(*views))
    except (ValueError,OSError,ImportError) as err:
        p.error("HOLD. " + str(err))
