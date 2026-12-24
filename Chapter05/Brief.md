# A brief for a comparison

Mara wants to be able to abandon a reach. The engineer has offered two implementations. Before opening the extra cases, write down what you would accept as evidence against the candidate you prefer.

## What I would send

> Compare Drive and Yield at the print table. A reach counts as requested for as long as the switch stays pressed. If Mara releases it, she may choose to finish the movement herself. I want to know when you can show that the controller withdrew assistance and when you would need a better record.
>
> Use the public records and the rules below. Give me a local, read-only replay. Keep the old result alongside the new decision. Report every unresolved clause even where another one already failed. If the data cannot establish what Mara felt, say which observation is missing. Leave the choice of a suitable response time with Mara and the design team.

Give an assistant only this brief and [public.csv](public.csv). The course repository contains the worked answer. An assistant with access to the whole directory could read it. In that situation make a separate trial after the implementation has been returned. If working on paper, use the table on lab page 2 as the candidate's input.

## The record

Rows are independent scripts. The key is the pair of controller and trial. Positions are nonnegative whole millimetres. Event times are nonnegative whole milliseconds on one aligned time base. The scripted input labels and order of observed command edges are known. No release script contains a second press.

| Field | Meaning |
|---|---|
| trial, controller | Names that identify this row |
| request | `reach` for uninterrupted input or `release` for a single interruption |
| x_mm | Independently recorded marker centre at 2,000 ms, even if the command log ends early |
| release_ms | First release while forward drive is on |
| off_ms | First subsequent off transition, blank if none was observed |
| restart_ms | First return to forward drive after that transition, blank if none was seen through the end of coverage |
| logged_to_ms | Last instant of continuous command coverage, inclusive, between 0 and 2,000 |

A reach has three empty event fields. Release records summarize a transition logger that captured every edge through the stated coverage. This is enough to detect a forbidden restart. A periodically sampled status light cannot certify the same fact. The exercise assumes coverage limits are exact and event order is known independently of timestamp precision.

## Rules for the print table

- **Old score.** Count all rows whose displayed final position lies within 10 mm of 300 mm, divided by all rows for that controller. Give each row its old result.
- **R1.** For a sustained request, require an actual final error of at most 10 mm. The target is exact and the position reading is within 2 mm of the actual value.
- **R2.** For a release, require the first off transition within 80 ms. The timestamp error bounds are 3 ms at release and 2 ms at the output. If no edge was seen, a record extending through the latest possible deadline already demonstrates a miss. An earlier cutoff can leave it open.
- **R3.** After switch-off the command must stay off through 2,000 ms. A restart in the recorded portion fails. A clean but incomplete portion leaves this obligation open. If there was no observed off transition, report R3 as open.
- **Combining evidence.** A limit includes equality. A complete interval inside it passes. A disjoint interval fails. Overlap with both the permitted and forbidden regions leaves the result open. A definite failure decides the row, then an open clause takes precedence over a pass. Keep inapplicable clauses separate and call an absent class of trials untested.

## What to retain

Keep a different pair of histories with the same release time, first off time and final position. Change the later command history. Predict what the reviewer should report on each. Keep the raw values, the program version and the observed decisions with your revised brief.

For an offline review, run `python review.py`, then use the reviewer’s envelope on page 4 of the lab. A separate input file lets you test a candidate without altering the originals.
