# Builder's brief · A pause beside a shelf

I need an offline tool that can tell me what the shop's instruments establish about a pause and what the side camera establishes about the mug. Keep these conclusions separate. I will decide whether the person wanted that action.

Return readable source, an example run on [practice.csv](practice.csv), instructions for a new file and a trace for each decision. Preserve the original case name, times, readings, assumed bounds and units. Never connect to a device. No network or cloud service is needed.

## Three questions for the tool

**Exact inputs.** Give me a separate way to test the controller's comparison. The inputs are exact, timely, nonnegative integer torque and travel values in µN·m and µrad. Both must be at most 5000. The supplied display routine first replaces each value `z` with `floor((z+50)/100)` and accepts when both results are at most 50. Return both verdicts. Use an independent comparison for the reference. I will supply my own probes.

**Instrument record.** The button event is time zero. At 100 ms upward torque must be at most 5000 µN·m and downward travel since the button must be at most 5000 µrad. An observation at any other time is `off-time` for this purpose. Still show the actual intervals at its timestamp.

- Torque error is bounded by 100 µN·m. Each angle reading has error at most 50 µrad in addition to a common unknown mounting offset. Assume the mount does not move between reads. Positive rotation is downward.
- Give the intervals consistent with these assumptions. Return `pass` only if every possible pair satisfies both limits. Return `fail` when at least one channel is certainly above its limit. Otherwise return `open`. Keep equality. Use no probabilistic interpretation of the error bounds.

**Camera record.** The camera clock is also referenced to the button. It can capture the right instant even when the other logger misses it. The synthetic frames are exact. The alignment request allows at most 900 µm of downward drop at every instant through 100 ms. The motion between frames is continuous. A supplied speed limit bounds change in either direction, including between observations. Do not assume that the drop can only grow.

Report the largest observed drop. Check whether every consecutive pair can satisfy the speed bound. If any cannot, return `conflict` for the camera and retain the offending pair. Otherwise return `crossed` if any observed drop exceeds 900, `clear` if every allowed path stays within the limit, and `open` in the remaining cases. A possible crossing is insufficient evidence that one happened.

Give a tight upper bound on each gap's peak, or explain why none is finite. Show a path that reaches a finite bound. Include zero speed and a way to withdraw the speed assumption without editing the source.

## File contract

Use UTF-8 CSV and the exact header in the practice file. Each line contains one case. The file contains at least one case.

| Field | Meaning and allowed range |
|---|---|
| `case` | Unique name, starts with a lowercase ASCII letter. Up to 20 lowercase ASCII letters, digits, underscores or hyphens in all |
| `end_ms` | Instrument timestamp, 1 through 1000 ms |
| `a_uNm` | Upward torque, 0 through 1,000,000 µN·m |
| `q0_urad`, `qend_urad` | Encoder readings at pause and instrument timestamp, −1,000,000 through 1,000,000 µrad |
| `speed_um_per_ms` | Absolute speed bound, 0 through 1,000,000 µm/ms. A question mark withdraws it |
| `frames_ms_um` | Pairs such as `0:0\|50:255\|100:837`. A vertical bar separates pairs. Each gives time in ms and drop in µm |

Use one to seven ASCII digits for integers with an optional leading minus, no spaces. Frame times increase strictly from 0 through 100 with first pair `0:0` and last time 100. Signed drops are allowed from −1,000,000 through 1,000,000. A missing interior frame is omitted. Reject malformed data, duplicate names and incomplete endpoints. A disagreement between valid data and an assumed speed is a result worth reporting.

## Review conditions

Add the same constant to both angle readings and show me what changes. Remove one interior camera frame from a compatible record. Explain whether this could reduce the largest possible drop. Give one test that would have caught a mistake in your own calculation.

Leave me the entire record even on failure. The report must make it possible to dispute a measurement, a program or a requirement separately.
