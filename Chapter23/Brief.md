# Commission · A clerk for a disputed restart

The technician wants to see why an old result still looks green. Build a read-only replay of the fictional records in [practice.csv](practice.csv). I need to identify the first place where a proposed restart loses its justification. I will decide whether a review is acceptable and keep a separate case.

Return a runnable program, one example and the complete event ledger. Include the original tick, raw event, resulting review number, setup, stage, request result and explanation. Print every blocked request. Preserve an old decision when new evidence arrives. Never send a command, infer willingness from movement, collect personal details or contact a participant.

## Inputs

Use a UTF-8 CSV with exactly `case,events` in that order. Case identifiers are unique, start with a lowercase ASCII letter and contain up to 31 lowercase letters, digits or underscores in total. Require at least one case. Validate an entire file before printing any verdict. Report invalid input.

Each record starts with a single H on setup A. Read 1–500 whitespace-separated ticks. Tags use positive decimal review numbers up to four digits, without leading zeros. A setup is A or B. The stamp w is one to four unsigned decimal digits in ms. Each tick is a single token or the exact two-token tie described below. Uppercase matters. Keep each row independent.

## Rule card

Before the first tick the review number is zero. Opening a new review adds one to the number, keeps the installed setup and clears every decision. The four stages are hold, reviewed, willing and signed.

| Example | Action |
|---|---|
| H, N, F | A halt from any observer, a refusal from the participant or new adverse evidence. Open a fresh hold. The clerk does not solicit a change of mind. |
| XA, XB | Install the named setup and open a fresh hold even if the letter is unchanged. |
| L, P | Record a logger repair or a limited pass. Leave the card unchanged. |
| V1A:94 | Independent packet for review 1 on A with commit stamp 94. Ignore a mismatched number or setup. Classify a matching packet as below. |
| Y1 | Only the participant's own fresh opt-in. Advance from reviewed to willing for review 1. |
| C1 | Only the chair's signature. Advance from willing to signed for review 1. |
| G1 | Request one simulated start. Admit a current signed request, then open the next hold immediately. Block all others without changing the card. |
| H+G1, N+G1 | Halt or refusal takes priority over any G, even a stale request. Block G and advance once. Either order around the plus sign means the same tick. Reject other combinations. |

Ignore a stale or early Y or C. Never queue it for later. Every eligible V replaces the previous report. For an accepted packet return to reviewed, even from signed. A matched open or late packet opens the next hold. If a stale report raises a genuine concern, a human reviewer supplies a separate F.

### Packet assumptions

For this exercise the reviewer attests that both write paths reach the witness, a normal positive request worked in a separate replay, and the limits, residual risks and unresolved findings have dispositions for the proposed scope. A new record cannot recreate a lost observation from an old incident. The review packet covers only the specified simulation.

Within the diagnostic replay, stop receipt s lies in [98,102] ms and last commit c lies in [w−3,w+3] ms. Allow every combination. No further permission exists inside that window. For a matching packet compute the full interval of c−s. If all differences are negative, accept the timing as *before*. If all are nonnegative, report *late*. Report *open* otherwise. Preserve the interval and the distinction between a violation and uncertainty. A tie violates the rule.

## Delivery checks

Show one permitted request and a retry. Demonstrate the change when a refusal is on the same tick. Preserve a wrong-setup report without treating it as evidence for this setup. Give me a test your program cannot perform, such as confirming that both probes cover the paths their labels claim. Leave my independent case and my final decision out of your work.
