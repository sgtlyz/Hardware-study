# Studio IV · Service record 06

Open after signing the prediction in [Project.md](Project.md). The record below is synthetic. The normal replay supplies the history up to tick 6. This sheet introduces one additional fault outside the four gate policies.

The local gate process restarted between decisions 5 and 6. The worker kept computing. The independent clock, operator log, torque observer and drive stayed up. The event logger recorded the pause at 4 and no later button press. The output observer and the last writer report the following. All torque values are in mN m. The last two columns are sampled **before** the decision.

| Tick | Local input | Arriving source | Proposal | Drive write accepted | Request | Torque | Angle in mrad |
|---|---|---:|---:|---|---:|---:|---:|
| 4 | P | 3 | 10.00000 | No | 0 | 10.00000 | 1.25000 |
| 5 | — | 4 | 10.00000 | No | 0 | 7.57858 | 1.37666 |
| 6 | — | 5 | 11.01327 | Yes | 11.01327 | 5.74349 | 1.71479 |
| 7 | — | 6 | 13.71831 | Record ends before decision | — | 7.01952 | 2.07369 |

Stop here. Underline the first field you would contest. Give two explanations for it. Ask for a record that would separate those explanations. Compute both possible endings of interval 6 before opening the note.

<details>
<summary>Service note and worked diagnosis</summary>

The local gate's startup record shows an enabled state with grant −1, copied from a normal start. The original pause survived only in the independent log. The trace of writer identity attributes the accepted drive write to this restarted gate. The pending sample came from the uninterrupted worker.

Before obtaining those records, a second writer bypassing a correctly paused gate could also have explained the accepted request. A rising torque by itself could suggest a disturbance or a measurement problem. Here the first contradiction is already in the accepted write at 120 ms. Its starting torque still agrees with an ordinary decay. With a sustained zero request the assumed exponential can only decrease.

| Reconstruct tick 6 | Pause retained | Recorded restart |
|---|---:|---:|
| Request | 0 | 11.01327 |
| Mean delivered torque | 5.01603 | 6.41095 |
| Torque at 140 ms | 4.35275 | 7.01952 |
| Angle at 140 ms | 2.21319 | 2.07369 |

The smaller error in the right column is a consequence of applying upward assistance too early. At 140 ms both hinges are still moving downward. An increase in upward torque alone does not show upward motion. The report of a second lift needs its own motion evidence.

To reproduce this one extra interval from the chapter folder, use the factors on the project sheet or run this snippet with Python 3.

```python
from pathlib import Path
from agency import advance, read, simulate

case = next(c for c in read(Path("practice.csv")) if c.name == "hold")
r = simulate(case, "fresh").rows[6]
for request in (0, r.incoming):
    x, a, mean = advance(r.x, r.before, request, case.load, case.half)
    print(f"request {request:.5f}  mean {mean:.5f}  end torque {a:.5f}  angle {x:.5f}")
```

The induction in the lecture covered the events P, R and silence. A restart that discards state supplies an extra transition. Retain the normal gate rule for further simulation. Reject the present startup behavior. One possible builder amendment follows.

> If permission cannot be recovered after a restart, inhibit corrections, report the uncertainty and require a deliberate new local grant followed by a qualifying sample.

This rule can interrupt legitimate ongoing assistance. In an unsupported task that cost may itself be unacceptable. No fixture or hand takes the load in this calculation. Before contact the shelf carries none of the mug's weight. A separate design discussion with Mara is needed before choosing a physical response.

For Mara, a possible message is “The controller restarted and sent a correction while your pause was still in force. You can flag that action and keep the next trial on hold.”

For Chapter 20, keep the load, lag and pause fixed. Inject a restart before the arrival at 6. Reject any write at ticks 6–19 if permission never returns. Retain the independent effort check at tick 9. Under continuous zero request from 4 it should still read 2.5 mN m. Repeat with a local R at 10 and a healthy link. Reject the pre-grant arrival at 10 and require the first accepted sample at 11 to be sample 10. This second run exposes a permanent lockout.

A single successful rerun only supports this recovery scenario. The next reviewer can vary restart time, corrupt a stored grant or interrupt the observer instead.

</details>

[Return to the review](Project.md) · [Chapter guide](README.md)
