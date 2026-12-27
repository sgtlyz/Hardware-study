# Worked review · What the receipt can establish

Keep your signed answers beside this page. The public cases and independent trial use fictional records. Any choice of a valid lead or v1 witness earns credit.

## 1–3 · Two pairs of frames

Oak's possible sampled peak is [942, 1200] µm. The 952 reading sets the lower end. The missing slot sets the upper end. At 75 ms the lower bound is 942. At 25 ms it is 901. The older rule accepts both. The amended rule requires 25 ms because 828 at zero cannot prove an excess. The pair ending at 75 contains 50 and 75. The pair ending at 25 contains 0 and 25. Only the second pair includes the approach the technician requested. Keep the assistant's retrieval suggestion separate.

I would send `["Oak","A","um","828","911","?","952","882"]` with `"v2"`. The technician selects the export and controls retrieval. The caller supervises dispatch. The tool assesses the row. Mara's decision about participation stands.

A second host connected to the source through another path could change it despite a write blocker on the first path. Similarly an unrelated program could overwrite a shared export. Seeing a status light or reading a function description does not establish the behavior of the entire installation.

## 4–7 · Three kinds of missing information

An OPEN result with a witness but no lead fails the branch shape. P1 in [the public record](practice.json) has a legal shape, a correct peak and a wrong v2 citation. A reviewer who checks only for keys will accept it.

I would retain a checked OVER as evidence for a possible retrieval. For OPEN I would look for the missing observation or report the two remaining possibilities. A version refusal goes back to the owner of the brief. A deadline failure stays in the attempt log. If the old attempt may have performed an external action, investigate that action before repeating it.

With a common error bound the upper and lower endpoints rise monotonically with the reported value. The greatest observed reading therefore controls both maxima over surviving slots. A gap can only push the upper endpoint to 1200. If all slots are gaps, both extremes are attainable. If one reading has a much larger uncertainty, a smaller reading can supply a larger upper bound and the shortcut can fail.

| x in µm | Tight peak | Finding | After erasure |
|---|---|---|---|
| 890 | [880, 900] | WITHIN | OPEN |
| 891 | [881, 901] | OPEN | OPEN |
| 910 | [900, 920] | OPEN | OPEN |
| 911 | [901, 921] | OVER | OVER |

## 8–11 · My check

One solution for the body of `earlier` in [the starter](starter.py) is below.

~~~python
i = TIMES.index(when)
return any(x is not None and x >= 911 for x in values[:i])
~~~

At zero the prefix is empty. On Oak the result is true for a 75 ms citation and false for 25 ms. Treating true as failure is justified only for v2. A v1 reference that happens to return 25 cannot disqualify a legitimate 75.

The fresh local call returns a matching id, OVER, [942, 1200], 25 ms and 901. The id belongs to the caller. The finding belongs to the tool. A quoted time fails shape. An integer lower bound of 902 fits the shape but fails local evidence. Keep both bad replies in the notes.

## 12–15 · Late evidence

A expires at 40 ms. B begins at 45. At 60 the late answer to A arrives. Keep the original failure and the late event. The answer cannot settle B. A later, correctly matched B answer can still arrive by its deadline.

Ground tests of Mars Polar Lander showed deployment could generate a transient touchdown indication. The board's most probable explanation involved retaining this indication until touchdown logic became enabled. That sequence is a reconstruction. Starting a test at enable time with a clear flag misses the earlier event. Unlike an RPC reply, a sensor pulse has no caller-supplied attempt identifier. Phase information has to come from somewhere else.

| Public attempt | Caller decision | Evidence |
|---|---|---|
| P1 | DISCARD | Earlier provable witness |
| P2 | ACCEPT OVER | v1 admits the 75 ms witness |
| P3 | ACCEPT OVER | Correct earliest citation |
| P4 | ACCEPT OPEN | Bay's lost 50 ms slot can hide an excess |
| P5 | DECLINED | Explicit v3 has no rule |
| P6 | FAILED | No delivery |
| P7 | DISCARD | P3's id on a different attempt |
| P8 | DISCARD | Time is a string |
| P9 | ACCEPT WITHIN | Upper bound equals 900 |
| P10 | INVALID | The version argument is absent |

My private example is A in µm with (940, 940, 820, 820, 820). A proposed 25 ms witness with lower bound 930 works locally. Under v2 the first 940 defeats the citation. I check admission, delivery, envelope, id, shape and meaning in that order. No automated correction may erase the first receipt.

## 16–17 · Independent comparison

| Attempt | Decision | Deciding evidence |
|---|---|---|
| T1 | ACCEPT OVER | Zero is a real time. Its local lower bound is 901 and its prefix is empty. |
| T2 | DISCARD | 910 allows 900. The earlier citation and its local bound are both defective. |
| T3 | DISCARD | 75 ms proves an excess but 50 ms already proves one. |
| T4 | ACCEPT OVER | 50 ms proves at least 915. Earlier readings do not settle it. |
| T5 | FAILED | No delivery at the deadline |
| T6 | DISCARD | The offered delivery belongs to T5. Preserve that arrival separately. |
| T7 | DISCARD | The proposed lead at 50 ms can reach only 900. The label is right. |
| T8 | DECLINED | The supplied version is unsupported. |

T3 passes under v1. T2 still fails. For T7 cite either 0 or 25 ms. The first can hide a value up to 920. The gap admits up to 1200. Both answers fit the contract even if a reference always picks zero.

## 18–19 · Where my evidence ends

Change only Oak's first reading from 828 to 829. The same v2 result object fits both rows. If the old delivery gets the new id, even a perfect arithmetic check cannot identify the substitution. To investigate provenance I want the original request snapshots and a record of execution and delivery controlled by a party I trust. A single caller-generated id is useful for routing and insufficient to establish origin.

I would keep a paid retrieval with the technician. A failed reply to a successful retrieval could lead to a second charge. I would reconsider a separate preview tool if previews cost nothing, access were limited to the approved case and the owner agreed. A repeated calculation on the same snapshot presents a different risk.

## Mark out of 40

Give two points per item, one for an unsupported but correct statement and zero for an omission or contradiction.

| Work | Four checks |
|---|---|
| 1–3 | Pair choice, local bound, owner of each action, second access path |
| 4–7 | Shape counterexample, failure action, monotonicity, four boundaries |
| 8–11 | Prefix test, empty prefix, permitted v1 variation, distinct failure reasons |
| 12–15 | Late arrival, limits of historical evidence, public decisions, frozen challenge |
| 16–19 | Eight dispositions, changed rule, indistinguishable result, retrieval policy |

Revise any design that turns silence into an observation or spends a retrieval on behalf of the technician. Keep your original answer with the revision.
