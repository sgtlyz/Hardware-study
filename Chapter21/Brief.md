# Builder's brief · The last few centimetres

Mara can ask the support to stop while her mug is still in the air. I want to know how much assistance remains a tenth of a second later and how far the hinge has fallen. Keep both readings. If you return a single score I lose the reason for a failure.

Build an offline calculation from [practice.csv](practice.csv). Give me readable source, a way to run a new file and a short report. Work entirely on simulated inputs. I will choose a design and decide which pattern of use to trust.

## One demand

The local gate has already accepted a pause. It issues a zero request at time zero and blocks all further commands throughout this run. Start with a balanced hinge. Use milliseconds, mN·m for torque and mrad for downward angular travel.

- The downward load `d` is constant. Delivered upward torque starts at `d`. It stays there for `delay_ms`. From then on it halves every `H` milliseconds. Use `H = base_ms × scale / 100`. Compare Fast at 80 percent and Stock at 100 percent on exactly the same rows. Accept an optional custom scale from 1 to 200 percent.
- Downward velocity is the difference between load and delivered torque divided by 200. Integrate from pause to the 100 ms deadline. Show how you integrate, including the part before decay. The clock starts at pause even if assistance holds for a while.
- Pass when upward torque is at most 5 mN·m **and** downward travel is at most 5 mrad at the deadline. Keep the equality case. Compare before rounding. A numerical allowance of `1e-10` in each output's own units is acceptable. Report either excess or both.
- Give me a trace with the input row, actual half-time, both results to at least four decimal places and the reason for the verdict. Preserve the mix, load, base time and delay together.

## Input and accounting

Use the header `mix,load_mNm,base_ms,delay_ms,weight`. Mix names are case sensitive, begin with an ASCII letter and may contain ASCII letters, digits, hyphens and underscores. Allow at most 20 characters. Numeric CSV fields contain one to seven decimal digits without spaces or signs.

| Input | Inclusive range |
|---|---|
| Load | 0–40 |
| Base half-time | 1–200 |
| Delay | 0–100 |
| Weight | 0–1,000,000 |

Reject malformed rows, an empty table, duplicate conditions within a mix and a mix with no positive weight. A row with zero weight still deserves a physical verdict. For each design and mix, show passing weight, total weight and their ratio. Each weight describes relative use. Do not manufacture independent observations by repeating a row.

## A separate guarantee

For a requested range, vary the load from zero to a specified maximum, base time over a closed positive interval, and delay from zero to a specified maximum. The shop cares about loads 16–20. Explain when including smaller loads leaves the maxima unchanged. Start with maximum load 20, base times 45–55 and zero delay. Accept other ranges within the table limits.

Report the maximum effort and maximum travel separately. Give a condition attaining each and a reason that covers the interior. A failing example is enough to reject a guarantee. A finite sample of passing examples needs another argument. Keep the ranges used for this calculation separate from the weights.

## Tests I will inspect

At load 20, half-time 50 and zero delay, the remaining effort is exactly 5. At a delay of 100 the load stays balanced all the way. Doubling a load should double both readings at fixed times. Multiplying all weights in one mix by seven should leave every success fraction unchanged.

Send me one more test that could expose a mistake in your own implementation. End with one observation that would call the assumed physics into question. Leave the decision about acceptable motion to the reviewer.
