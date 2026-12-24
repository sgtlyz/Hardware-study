"""Synthetic motion logs. Run with Python 3, optionally using --speed 2.5."""
import argparse
import math
from statistics import median


def smooth(samples, width):
    """A missing prefix is explicit. All later windows end at the output index."""
    if width < 1:
        raise ValueError("Use a positive width.")
    return [None if i+1 < width else sum(samples[i+1-width:i+1]) / width
            for i in range(len(samples))]


def replay(speed=10):
    """Four positive readings before t=0. Speed is a positive magnitude."""
    if not math.isfinite(speed) or speed <= 0:
        raise ValueError("Use a finite positive speed.")
    for label, tail in (("A", [-speed]+[10]*4), ("B", [-speed]*5)):
        raw = [10]*4 + tail
        short, long = smooth(raw, 3), smooth(raw, 5)
        for i in range(4, len(raw)):
            yield label, (i-4)*10, raw[i], short[i], long[i], median(raw[i-2:i+1])


def vibration(frequency, amplitude=3):
    return [10 + amplitude*math.cos(2*math.pi*frequency*n/100) for n in range(20)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--speed", type=float, default=10,
                        help="Magnitude of the negative speed, in degrees per second.")
    args = parser.parse_args()
    if not math.isfinite(args.speed) or args.speed <= 0:
        parser.error("Use a finite positive speed.")
    print("Synthetic records at 100 Hz. Speeds in degrees per second.")
    print("Log    ms      raw     mean 3     mean 5   median 3")
    for label, t, x, short, long, mid in replay(args.speed):
        print(f"{label} {t:7d} {x:8.2f} {short:10.3f} {long:10.3f} {mid:10.3f}")
    print("Vibration added to 10 deg/s. Compare each full-window mean with 10.")
    for f in (20, 50):
        ys = smooth(vibration(f), 5)[4:]
        print(f"{f} Hz     maximum deviation {max(abs(y-10) for y in ys):.6f} deg/s")


if __name__ == "__main__":
    main()
