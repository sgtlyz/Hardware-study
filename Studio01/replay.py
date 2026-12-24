"""Run with Python 3. Synthetic examples only. No hardware or network access."""
import argparse
import math


def calibrate(display, at_45, at_65=None):
    """Use one offset or fit an increasing straight line through two readings."""
    if at_65 is None:
        return display - at_45 + 45
    if at_65 <= at_45:
        raise ValueError("This model requires an increasing display.")
    return 45 + (display - at_45) * 20 / (at_65 - at_45)


def curved_error(angle):
    """Tuesday's hypothetical error in degrees. Monday has the opposite sign."""
    return (angle - 45) * (angle - 65) / 150


def trial(angle):
    """Displayed values at a known fixed angle under the two competing histories."""
    error = curved_error(angle)
    return (angle, angle), (angle - error, angle + error)


def smooth(samples, width):
    """Keep the timestamp of the newest sample in each complete window."""
    if not 1 <= width <= len(samples):
        raise ValueError("The window must fit in the log.")
    return [None if i + 1 < width else sum(samples[i+1-width:i+1]) / width
            for i in range(len(samples))]


def replay():
    """The four samples before time zero are +10 degrees per second."""
    for label, tail in (("A", [-10, 10, 10, 10]), ("B", [-10] * 4)):
        raw = [10] * 4 + tail
        short, long = smooth(raw, 3), smooth(raw, 5)
        for i in range(4, len(raw)):
            yield label, (i-4) * 10, raw[i], short[i], long[i]


def main():
    parser = argparse.ArgumentParser(description="Replay the synthetic trials on pages 3, 4 and 6.")
    parser.add_argument("--angle", type=float, default=70,
                        help="Known check angle in degrees, 45 to 73 inclusive.")
    angle = parser.parse_args().angle
    if not math.isfinite(angle) or not 45 <= angle <= 73:
        parser.error("Use 45 to 73 degrees so both hypothetical hinges can reach the check.")

    print("Synthetic readings in degrees")
    monday, tuesday = calibrate(77, 47), calibrate(77, 43)
    print(f"R3 corrected endpoints   {monday:g} -> {tuesday:g}")
    print(f"Stretch example          one block {calibrate(78,45):g}   "
          f"two blocks {calibrate(78,45,67):g}")
    print(f"Independent check at {angle:g} degrees")
    for name, pair in zip(("Accurate sensor", "Curved error"), trial(angle)):
        print(f"{name:<24} {pair[0]:.3f} -> {pair[1]:.3f}")
    print("The check angle was kept out of the fit. These are model predictions.")
    print("\nMotion logs in degrees per second. Each row uses data up to its timestamp.")
    print("Log     ms     raw     mean of 3     mean of 5")
    for label, time, raw, short, long in replay():
        print(f"{label} {time:7d} {raw:7d} {short:13.3f} {long:13.3f}")


if __name__ == "__main__":
    main()
