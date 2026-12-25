# Worked review · Who should withdraw the answer?

Use this after signing lab page 4 and completing [the reserved trial](Trial.pdf). A replay can verify what the receiver did with a record. The record cannot prove that every change on the desk reached the receiver.

## Page 1 · A message can be correct and still be unusable

**1.** At 2 ms request a B30 forecast for the attested synthetic A fixture. In one history leave it alone. In the other replace the washer at 5 ms. In both, receive 1.78815 mm at 7 ms. The first case requires LOW. The second requires HOLD. The same numeric reply is entirely compatible with both histories.

The estimator can pass a known B30 calculation. The mailbox can pass an exact round trip. The display can place 1.78815 below 1.90. An end-to-end test changes the setup between request and reply and checks that the reply never appears as current advice. I would have the installer withdraw the old tag and retire the displayed result **before loosening the pin**. If the procedure only logs completed work, the advice could remain visible during disassembly.

**2.** The condition is

$$
a(h_1)=a(h_2)\ \Longrightarrow\ D(h_1)=D(h_2).
$$

A receiver using only the preserved information gives equal answers on equal inputs. Conversely, group histories by their preserved value. If every member of each group needs the same answer, assign that answer to the group. This defines a receiver on all reachable groups.

Four distinct modes require two bits for a fixed-length code. Now issue a and wait in one history. Issue a, then supersede it with b in the other. Both screens say HOLD. Feed both a timely valid reply for a. Only the first should show a number. The current ticket belongs in memory even when no value is visible.

## Page 2 · A decision about a ruler

**3.** With coordinates from the left edge, the stack, pivot and single coin sit at 60, 90 and 165 mm. The radius to the left is 90 − 60 = 30 mm. The right radius is 165 − 90 = 75 mm. The correct gravity arm is 105 − 3(30) = +15 mm. Using the left-edge reading as the radius gives −75 mm. Both inputs carry the right dimension. Their reference points differ.

For the entire interval to fit we need $r-0.5\ge28$ and $r+0.5\le33$. This leaves [28.5, 32.5] mm. At 28.2 the low endpoint is 27.7 mm, so request a better reading. At 30.0 the interval fits. Passing this domain check says nothing about whether all radii in that interval give the same inspection decision.

**4.** A single worksheet works if someone can exclude changes until the answer is used and retired. A live service can allow changes, but the reviewer now depends on hearing about them. Here is one defensible division of responsibility.

| Decision | Who takes it | Test from the other side |
|---|---|---|
| Ruler origin and direction | Setup recorder | Reverse the scale on a 245 mm strip. The same marks now read 185 and 155 mm from the right. The left radius must still be 30 mm. |
| Inspection threshold | Reviewer | Move the line to 1.75 mm. The same 1.78815 mm should now produce INSPECT without a new formula. |
| Interruption | Local owner of the display | Delay every predictor reply, issue a pause and check that no numerical view appears until resume and a new valid result. |

An equally defensible design can recompute the forecast locally if it can still handle interruptions. It takes on the cost of keeping its copy of G1 current.

**5.** Y accepts every old radius and provides a tighter rounding guarantee there. X rejects 28.5 mm. The old precondition must imply the replacement's precondition. On that old domain the new guarantee must imply the old one. A wider numerical domain carries no evidence of successful transfer to another mounting.

My immutable ticket reads as follows.

| Field | Value |
|---|---|
| Source and identity | Synthetic A, attested installation 1, release a |
| Geometry | B, single at +75 mm, three at −30 mm, dot at +100 mm from pin |
| Release | Level, at rest, no push, free path, t₀ = 2 ms on the shared clock |
| Request | G1, vertical drop in mm positive down at t₀ + 80 ms = 82 ms |
| Use | At most 20 ms old, last eligible time 22 ms, inspection at ≥ 1.90 mm |

## Page 3 · Public run

**6.** A dash in the drop column means there is no value to use. It is distinct from a valid decimal equal to zero.

| ms | Installation | ID | View | Drop (mm) | Reason |
|---:|---:|---|---|---:|---|
| 0 | 1 | — | HOLD | — | A mounted |
| 1 | 1 | — | HOLD | — | Evidence accepted, no request |
| 2 | 1 | a | HOLD | — | Waiting |
| 7 | 1 | a | LOW | 1.78815 | First matching reply |
| 22 | 1 | a | LOW | 1.78815 | Age 20 |
| 23 | 1 | — | HOLD | — | Age 21 |
| 25 | 1 | b | HOLD | — | New release |
| 30 | 1 | b | INSPECT | 2.43871 | Above the line |
| 32 | 1 | c | HOLD | — | New request retires b |
| 34 | 2 | — | HOLD | — | Mounting S retires c |
| 35 | 2 | — | HOLD | — | Reply to c ignored |
| 36 | 2 | — | HOLD | — | Cannot attest S |
| 38 | 2 | — | HOLD | — | Release d declined |
| 40 | 2 | — | HOLD | — | No open ticket for d |
| 42 | 2 | — | PAUSED | — | Interruption |
| 44 | 2 | — | HOLD | — | Resume does not establish evidence |

**7.** Starting the 20 ms allowance on arrival at 7 ms makes 28 ms the first invalid integer time. Starting it at release gives 23 ms. The former rule permits five extra milliseconds. With ±2 ms error in the clock difference, require $a-2\ge0$ and $a+2\le20$. Indicated ages in [2, 18] ms qualify. At 19 ms the true age could be 21 ms.

## Page 4 · Three different failures

**8a.** With the first reply moved to 24 ms, all three requested views are HOLD. At 22 ms ticket a is still pending. At 23 it expires. At 24 the reply is ignored. A policy measuring only time since arrival would treat the answer as brand new at 24 ms, leaving just 58 ms until the target.

**8b.** At 7 ms a drop of 1.95000 mm has a valid ticket, units, range, horizon and revision. The receiver shows INSPECT. At B30 the denominator is 20325 and the effective arm is 13 mm. The independent calculation gives

$$
0.8905789682(3139.2)(13)/20325=1.7881511\ldots\ \mathrm{mm}.
$$

The sender failed its calculation contract. A caller who checks only a field named “mm” has the same blind spot as a check that accepts an unconverted number because the file header looks right.

**8c.** Without the mounting report, c is three milliseconds old at 35 ms and belongs to the installation the reviewer still knows. The display shows LOW. Adding more checks on those same bits will not distinguish a silent remount from an untouched pin. A tag over the fastener could force the installer to handle the old prediction. A person could also put the tag back afterwards without ever reading it. Test the proposed procedure by asking a second person to replace the washer using only the written instructions.

**9.** I would sign both of these claims.

- If a number appears, the current installation has supporting evidence. The active ticket, in its allowed time interval, has a valid first matching reply and the operator has not paused.
- When an eligible first reply arrives for a waiting ticket without a simultaneous pause, publish its value and class in the same batch.

The second clause rejects a permanently blank screen. A pause and reply at one time yield exactly one PAUSED view. File order cannot decide which message wins.

## Page 5 · Reserved installation

**10.** There are 20 events, 19 distinct instants and two numeric views.

| ms | Installation | ID | View | Drop (mm) |
|---:|---:|---|---|---:|
| 0 | 1 | — | HOLD | — |
| 1 | 1 | — | HOLD | — |
| 2 | 1 | p | HOLD | — |
| 4 | 2 | — | HOLD | — |
| 6 | 3 | — | HOLD | — |
| 7 | 3 | — | HOLD | — |
| 8 | 3 | q | HOLD | — |
| 9 | 3 | q | HOLD | — |
| 11 | 3 | q | INSPECT | 2.43871 |
| 13 | 3 | r | HOLD | — |
| 15 | 3 | — | PAUSED | — |
| 16 | 3 | — | HOLD | — |
| 17 | 3 | — | HOLD | — |
| 19 | 3 | s | HOLD | — |
| 21 | 3 | — | HOLD | — |
| 22 | 3 | — | HOLD | — |
| 23 | 3 | t | HOLD | — |
| 43 | 3 | t | LOW | 1.78815 |
| 44 | 3 | — | HOLD | — |

At 9 ms the old reply is only seven milliseconds old. The label is A again. A rule matching on age and label alone can accept p and bury q. The first failure of that rule is already visible at 9 ms. Keeping a unique ID and retiring p on the first remount prevents this mistake.

At 15 ms publish PAUSED once. Publishing LOW and then PAUSED would pass a test observing only the final frame. Resume at 16 ms does not revive r. A new eligible release and matching reply are required. The wrong unit at 21 ms cancels s and the attempt at 22 ms cannot repair it. The reply for t arrives at the last allowed instant, 43 ms. One millisecond later the value is too old.

**11.** Initially there is no number. Only the first matching, eligible reply can create one. A new release, mounting, attestation, invalid first reply, pause or expiry clears it. Unrelated and duplicate replies cannot create or replace it. Resume opens no ticket. A tick either expires the existing ticket or preserves a still eligible state. This proves the first claim for each publication under the reporting and clock assumptions. If a mounting change goes unreported, the argument applies to the recorded installation alone.

For a static layout comparison I would keep a paper tag and the guide. That service relinquishes the live timing promise. If Mara needed an uninterrupted preview while moving between interior marks, I would reconsider the live option after testing both interruptions and the cost of nuisance inspections. Nothing in the log measures that cost.

**12.** I would put a release timestamp, deadline check and pause handling with the local display owner. The laptop may calculate the forecast. Let a reply through at 7 ms and freeze the laptop until 207 ms. With no new packets, require the value at 22 ms and its absence at 23 ms. Repeat with a local pause at 8 ms. The display must withdraw the value immediately in that batch. A display driven entirely by the frozen laptop would need another mechanism or a weaker promise.

## Marking guide

| Lab page | Eight points on each page |
|---|---|
| 1 | Two histories and cross-component test 3, abstraction argument 3, mode bits and memory example 2 |
| 2 | Coordinates and range 2, responsibilities and alternatives 3, replacement and ticket 3 |
| 3 | Full public trace including hidden IDs 5, expiry and clock bounds 3 |
| 4 | Three separate faults 5, two obligations and tie policy 3 |
| 5 | Trial ledger and first failure 4, invariant and its limit 2, alternative and silent-host test 2 |

A correct diagnosis of a failed first version earns credit. Keep the implementation verdict separate from the 40-point learning score. The signed test accepts zero mismatches. A revised design needs a new test chosen by a reviewer.
