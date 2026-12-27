"""Make one check yourself. Work on a copy. Run with python starter.py."""
from review import TIMES


def earlier(values, when):
    """Return True iff a strictly earlier frame already proves an excess.

    values has five integers or None. when is a scheduled time in ms.
    You may assume the caller has already checked the shape and local bound.
    """
    # Replace the following line. Do not call the producer or its reviewer.
    raise NotImplementedError("Write your rule after lab question 8")


if __name__ == "__main__":
    cases = [
        ([828, 911, None, 952, 882], 75, True),
        ([828, 911, None, 952, 882], 25, False),
        ([950, 960, 960, 960, 960], 0, False),
        ([910, None, 951, 800, 880], 50, False),
    ]
    for values, t, expected in cases:
        got = earlier(values, t)
        if got is not expected:
            raise AssertionError((values, t, got, expected))
    print("Four public checks passed. Keep one more of your own.")
