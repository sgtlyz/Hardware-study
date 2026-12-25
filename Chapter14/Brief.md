# Commission · Withdraw a forecast when its release no longer counts

I am using a simulation to decide which settings of a drawing support deserve a closer look. Someone can change the mounting while a calculation is running. I want to see the first usable answer promptly, and I want it gone as soon as its assumptions fail. An interruption has priority over advice.

Build a small offline receiver for [practice.csv](practice.csv). You may work on paper. A program should accept another trace in the same format. I will keep the second trace and run it myself. Do not connect to hardware, generate commands, read other folders or edit the inputs.

## Our agreement

The only live information available at each instant is the history through that instant, including the entire current batch. The fixture is simulated. A reviewer can attest that a replay has restored the original A configuration. The label alone establishes nothing. A new physical washer would require separate evidence.

- Use a single exact clock in integer milliseconds. The target is 80 ms after release. Keep at least 60 ms of lead, counting from release to **use**. A ticket is current through age 20 ms inclusive. Check expiry even during silence. For this offline task a tick asks for the view at that instant.
- The dot sits 100 mm to the right of the pin. Positive drop is down. G1 covers the synthetic A comparison at station B, one coin 75 mm right and three coins centred 28–33 mm left. The word `level` promises a level release from rest, no push and a free path. Record each admitted release with the current installation number, unique ID, geometry, start, release time, G1 and its horizon. Fixed fields may live in the contract.
- The estimator owes the G1 calculation on that domain, rounded to five decimal places. The receiver checks correspondence, fields and eligibility. It does **not** independently recompute the physics. Include a separate arithmetic test for B30, whose expected forecast is 1.78815 mm.
- Publish one view per distinct timestamp. Return time, installation number, live ID if present, mode, visible drop if present and a short reason. No ID means no ticket. Waiting has an ID but no drop. Never substitute a number for missing evidence.

| Event | Detail in order | Required effect |
|---|---|---|
| mount | label | Increase installation number even when the label repeats. Revoke evidence and retire the ticket and drop. This also applies while paused. |
| attest | empty | Clear the old ticket and drop. Only label A earns evidence from this simulated review. |
| release | ID, station, radius in mm, start | Always retire the preceding result. Open one ticket only on an attested A with B, radius in range and level start. |
| reply | ID, drop, unit, horizon in ms, revision | Act only on the first reply for the current waiting ID. Require a decimal in [0, 3.5), literal mm, 80 and G1. If any check fails cancel that ticket. Ignore unrelated and duplicate replies. |
| tick | empty | Check time and show the current view. |
| pause | empty | Retire the ticket and value. Stay paused until resume. Retain setup evidence unless a mount occurs. |
| resume | empty | When paused, return to running with no ticket. While running do nothing. |

Start running at installation 0, with no evidence, no ticket and no number. While paused ignore attestations, releases and replies. Only a pause and a reply may share a timestamp. Handle the pause first in either file order. Publish once after both. Expire old tickets before processing any batch.

Show **PAUSED** during interruption. Otherwise use **HOLD** whenever the number is absent. A valid reply must become visible in that very batch. Show **INSPECT** at or above 1.90 mm and **LOW** below it. Compare the transmitted decimal before any display rounding. Both numeric modes retain the ticket and the number until retirement. These are advisory results for the study.

## Trace format and tests

The UTF-8 CSV has exactly three columns named `t_ms,event,detail`. Split nonempty detail on whitespace. Times have one to nine ASCII digits, in nondecreasing order. IDs and labels have 1–20 ASCII letters, digits, underscores or hyphens. They are case-sensitive. Decimal fields use one to four digits before an optional point and one to five digits after it. Treat a malformed decimal as unsupported evidence. A missing field is a structural error.

Reject an empty file, a bad header, malformed row, unknown event, wrong field count, illegal tie, decreasing time, reused release ID or reply without an earlier release. Even a rejected release consumes its ID. A reply to such a release has no live ticket. Structural checks may precede replay. They must never supply future information to a decision.

Give me the public run, one test that forces a useful answer and one that forces withdrawal. Name one circumstance in which this design would faithfully display the wrong advice. Leave your first version intact when I return a counterexample.
