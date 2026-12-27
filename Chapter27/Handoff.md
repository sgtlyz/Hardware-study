# Leave this with the part

Copy this page into your own project. Keep the evidence where the reviewer can open it. Mark each artifact as observed, calculated, simulated or supplied. Do not put a private trial into the builder's brief.

| Field | Record |
|---|---|
| Owner, intended user, revision, date | |
| Intended task, operating limits and excluded uses | |
| Parts on hand, purchases, build time and reset time | |
| Drawing, datum, actual dimensions and assembly order | |
| Alternative considered and condition that would reverse the choice | |
| Procedure, allowed tool, exact arguments and delivery id | |
| Independent calculation and unresolved premise | |
| Raw record, changed condition and first disagreement | |
| Service task, lost reference or intervention | |
| Permitted use, withheld use, next owner and reopening condition | |
| Paper only, self-test or independent reproduction | |

## Reproduction card for the loose lead

1. Keep Chapters 24–27 together for the local MCP exercise. The direct calculation needs only [clearance.py](clearance.py) and [cases.json](cases.json). From Chapter27 run `python clearance.py --case B`. Compare 39² with 66² − 59². Expect COVERED and a downward-rounded 970 hundredths of a millimetre.
2. Read [the procedure](span-review/SKILL.md). Run `python adapter.py --case B --trace` and then `python adapter.py --case B --allow --trace`. Keep separate records. Find the arguments in the second trace. Check the response id and the arithmetic independently. Only the second profile sends a span.
3. Take the B object alone, change length_max_mm to 72 and save it as a local input. Keep the other fields unchanged. Check the new result. A loss of coverage calls for an inspection of the grip. The calculation cannot tell you whether the cord slipped.
4. Follow [the drawing](Build.pdf). Record the card and cord edges, marks, direction and replacement time on a new copy of [Log.csv](Log.csv). The observer chooses a fresh installation and signs the prediction before measuring. Preserve the original record. Leave all physical results blank until someone actually performs the work.

## Last entry

Write the two sentences you would be willing to send to the person taking over. The first states what they may do today. The second names a specific observation that would make you withdraw that permission. Attach one image or sketch that makes the relevant assumption visible.
