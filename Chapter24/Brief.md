# Commission 01 · A read-only review of an alignment record

**Client** · The technician has a short list of saved clips and time to retrieve one of them. I need to distinguish a proven excess from an open question before I choose. A false alarm wastes a retrieval. An unsupported clearance can bury the only useful record. Leave the original export intact.

## First reply

Before coding, give me two reasonable readings of “flag any alignment run where the cup dropped more than 900 micrometres.” Predict both outputs on the same incomplete row. Tell me which additional observation would settle their disagreement. Wait for me to choose the meaning.

## Reference v1 · After the decision

Build a read-only calculation for a supplied row. Return evidence about the five scheduled instants. I will decide which clip to retrieve. Do not search the archive, operate a device, change a file, infer consent or authorize a run.

Use the following export and [public examples](practice.csv). The first field is an identifier beginning with an ASCII letter followed by up to 31 ASCII letters, digits, hyphens or underscores. This is the exact CSV header in time order.

~~~csv
case,setup,unit,t0,t25,t50,t75,t100
~~~

- Only setup A (alignment) and unit `um` (micrometres) are in scope. Each scheduled time in milliseconds has a reading or a literal `?`. Accept canonical decimal integers 0 through 1200, no extra zeros, signs, whitespace or fractions. Treat a missing field, empty string or shifted header as an error.
- Each true downward position is an integer from 0 through 1200 relative to the fixed datum. Every reported value differs from its true position by at most 10. A lost reading imposes no additional constraint. All combinations of allowed positions are admissible. Never add a speed bound or carry forward an old value.
- For a valid row, return its identity, A, the contract version, the five scheduled times in ms, the tight lower and upper bounds on the sampled peak in µm and exactly one finding from the table. Do not make a claim about the motion between instants.

| Finding | Required meaning and evidence |
|---|---|
| OVER | Every admissible history exceeds 900 at some scheduled time. Cite any scheduled frame whose lower bound exceeds 900. Include its time and local lower bound. |
| WITHIN | Every admissible history remains at or below 900 at all five slots. Show the upper bound in the returned pair. |
| OPEN | Both outcomes remain possible. Give one lead, a slot whose upper bound exceeds 900. Leave the witness empty. |

Reject an unknown contract, an out-of-scope setup, unsupported units or a malformed row. Return REJECT and the first reason with the case name if usable. Give no peak, witness or lead. Check version, row width, identity, setup, unit and slots in that order. For batches reject unreadable CSV, an incorrect header, an empty batch or repeated identifiers before reporting any findings.

Use any language, layout or search order. Provide a way to reproduce both a definitive and an inconclusive answer without network access. Name a camera assumption the program cannot verify.

## What I will check

Lip's upper bound reaches exactly 900. Gap leaves two possibilities. Reed is incomplete but one frame suffices. Pad is outside the task. I will also check a record of my own, including its evidence and the absence of changes to the source. Keep your first reply and any amendment separate.
