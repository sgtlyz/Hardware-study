# Review 16 · The byte before the request

Open after filling in [Trial.pdf](Trial.pdf) and lab page 5. Keep your signed recommendation. When a calculation disagrees with yours, find the first event that differs. A wrong pickup and a wrong reply queue can produce the same final time.

All times below are milliseconds unless a column gives another unit. The lab uses exact 0.05 ms steps. A bracketed interval such as [14,19) includes 14 and excludes 19.

## Page 1 · The budget

### 1 · Put the deadline on the right event

The target is 2 + 80 = 82. The last write that preserves 60 of lead is at 22. From release the path gets 20, of which preparation, computation and final processing take 1 + 8 + 1. The two queues, the two transmissions and the wait for the host share 10.

A reply complete at 21.05 still needs one more millisecond. At 22.05 the local reviewer keeps HOLD. A simultaneous pause requires PAUSED immediately. There is no one-tick flash of the number. Checking age only when the final bit arrives would accept an answer with no useful display time left.

### 2 · Account for the bits

| Start | Bit 0 | Bit 1 | Bit 2 | Bit 3 | Bit 4 | Bit 5 | Bit 6 | Bit 7 | Stop |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |

The high data bits contribute 1 + 4 + 32 = 37. The start and stop bits consume time, so each byte takes 10 bit periods. At 100,000 bits/s this gives 100 µs. At twice the rate it gives 50 µs.

| Message | Body bytes | Total bytes | 100 kbit/s | 200 kbit/s |
|---|---|---|---|---|
| Request | 8 | 12 | 1.20 | 0.60 |
| Reply | 16 | 20 | 2.00 | 1.00 |
| Record | 16 | 20 | 2.00 | 1.00 |

If the same message bytes travel over Classical CAN, at most eight data bytes fit per frame. At least two frames go out and three come back. Headers for segmentation can raise that number. Rebuild the timing budget for a shared bus, including arbitration, stuffing and interframe gaps.

### 3 · Challenge a rate claim

A 20-byte record every 4 ms consumes 200 bits per 0.004 s, or 50 kbit/s. That is half of the outgoing link. Six records ahead occupy 120 bytes and cost 12 ms before even the first request bit. A generous lower bound on the complete age is 10 + 12 + 3.2 = 25.2 ms, assuming no host wait and no reply backlog. The failure follows even with those concessions.

**8 points.** Award 2 for the deadline, budget and pause, 3 for the character and message costs, and 3 for the long-run load and the counterexample.

## Page 2 · The missed read

### 4 · Locate the first possible write

With zero clock offset, round C up to a multiple of four, including C itself when it already is one.

| Case | S | C | P | G | D | E | W |
|---|---|---|---|---|---|---|---|
| idle | 3 | 4.2 | 8 | 16 | 16 | 18 | 19 |
| edge | 6.8 | 8 | 8 | 16 | 19 | 21 | 22 |
| extra | 6.9 | 8.1 | 12 | 20 | 23 | 25 | 26 |

Of the extra 4 ms, 0.1 is transmission ahead of the request. The other 3.9 is new waiting at the host. The controller can use *edge* for one reading, at 22.00. It can never use *extra*.

For Down = 30, W = P + 8 + 3 + 2 + 1 = P + 14. Timely service needs P ≤ 8, hence 3 + (Up + 12) × 0.1 ≤ 8. The largest Up is 38. At Up = 78 the last bit lands at 12 and W is 26. At 79 the last bit lands at 12.1, the poll is at 16, and W first reaches 30.

### 5 · Charge the record in progress

For a nonempty queue write q = 20k + b where k is the number of whole waiting records and 1 ≤ b ≤ 20 is the committed part. Subtract 1 before taking the remainder and put it back afterward. Thus b = 1 + ((q − 1) mod 20). An empty queue costs zero.

| q | 0 | 19 | 20 | 21 | 38 | 120 |
|---|---|---|---|---|---|---|
| b | 0 | 19 | 20 | 1 | 18 | 20 |

A queue with 21 bytes left has a single committed byte and one waiting record. That state is better for an urgent message than a queue with 20 committed bytes. This comparison holds the arrival instant fixed relative to each specified queue state.

### 6 · Try two changes

| Plan for extra | Charged up / down | S | C | P | G | D | E | W |
|---|---|---|---|---|---|---|---|---|
| Fast | 39 / 30 | 4.95 | 5.55 | 8 | 16 | 17.50 | 18.50 | 19.50 |
| Priority | 19 / 10 | 4.90 | 6.10 | 8 | 16 | 17 | 19 | 20 |

The backlog charges differ immediately. Priority starts the request a little earlier. Fast finishes sending it sooner. They still catch the same poll. Fast asks for rate support and timing margin at both ends. Priority asks the driver to keep control of waiting records. The person trying to reconstruct a release from the recording pays for any extra delay or overflow this creates.

**8 points.** Award 3 for the seven moments, 1 for the step and two thresholds, 2 for the residual formula and table, and 2 for the alternatives and who bears their cost.

## Page 3 · The clock boundary

### 7 · Diagnose a convincing timestamp

At 100 kbit/s the request ends at 3 + 32 × 0.1 = 6.20. With θ = −2.15 the host reads 4.05 then. The neighboring polls on the desk clock are 6.15 and 10.15. Pickup at 10.15 gives W = 10.15 + 8 + 40 × 0.1 + 1 = 23.15. True age is 21.15, so HOLD is required.

The mixed reviewer sees 23.15 − 2.15 − 2 = 19.00. It shows LOW at 23.15 through 24.15 inclusive. Those are 1 + (24.15 − 23.15)/0.05 = 21 false readings. At 24.20 the display finally clears.

Changing the offset by one whole period to +1.85 merely renumbers the polls. P and W stay fixed. The mixed age becomes 23.00 and this particular false view disappears. The local reviewer still shows HOLD. A procedure that can change its verdict when a clock is relabelled by a whole period deserves scrutiny.

### 8 · Recover what the log supports

The controller measured 12 − 3 = 9 ms away from home, including 7 − 6 = 1 ms at the host. That leaves eight for the two directions. With outbound delay x and inbound delay y, the observations say x + θ = 3 and y − θ = 5. Because both delays are nonnegative, −5 ≤ θ ≤ 3.

| x | y | θ | Host receipt | Local return |
|---|---|---|---|---|
| 4 | 4 | −1 | 3 + 4 − 1 = 6 | 7 + 1 + 4 = 12 |
| 1 | 7 | +2 | 3 + 1 + 2 = 6 | 7 − 2 + 7 = 12 |

Assuming x = y gives the midpoint −1. The true offset in the second row is +2. Unequal message lengths or a queue on just one side can produce asymmetry. A better local expiry test needs no midpoint at all.

### 9 · Test the priority promise

With one committed record at each end, Both pays at most 72 byte times, or 3.60 ms, plus at most 3.95 ms before the next poll. The maximum age is bounded by 10 + 3.60 + 3.95 = 17.55 ms.

For the changed driver choose 60 committed bytes each way and θ = +1.45. The request completes at 3 + 72 × 0.05 = 6.60. Host time then reads 8.05. The poll at 6.55 has passed, so pickup is at 10.55. W = 10.55 + 8 + 80 × 0.05 + 1 = 23.55. Age 21.55 violates service. The bench can emulate the changed commitment using Fast with 60 and 60, because FIFO then sends precisely those bytes first.

**8 points.** Award 3 for both clock readings, the wrong interval and the period shift, 3 for the probe and its two explanations, and 2 for the priority bound and a realizable failure.

## Page 4 · Freeze the design

### 10 · Compare with the local reviewer

| Case | Plain | Fast | Priority | Both |
|---|---|---|---|---|
| idle | 19.00 | 14.00 | 19.00 | 14.00 |
| edge | 22.00 | 19.50 | 20.00 | 18.50 |
| extra | 26.00 | 19.50 | 20.00 | 18.50 |
| bulk | 41.00 | 27.00 | 21.00 | 19.00 |
| phase | 23.15 | 17.15 | 23.15 | 17.15 |
| tap | 19.00 | 14.00 | 19.00 | 14.00 |
| Served / required | 2/5 | 4/5 | 4/5 | 5/5 |

In *tap*, Fast shows INSPECT with 2.43871 mm on [14,19). Plain never shows the number. It goes straight from HOLD to PAUSED at 19. Both plans acknowledge the pause immediately. That row is waived regardless of how much of the answer was visible.

Fast misses *bulk*. Priority misses *phase*. The former waited for every queued byte. The latter already gave one full record to each transmitter. Four successful releases out of five gives no basis for choosing between those failure mechanisms.

### 11 · Sign the design

I would retain the local ticket, the independent pause path and Both with 4 ms polling. Of the offered plans it is the only one with a proof for the initial contract. Each other plan has a counterexample in the table. I would measure commitment in each driver, check that the bit rate works at both endpoints and inspect the intervals between actual host reads.

If Mara can accept an occasional missing forecast, the unchanged FIFO path with local expiry is a defensible lower-maintenance choice. She keeps an honest display and gives up the full availability claim. If she needs a readable record, put a dated result in a history panel separate from the live indicator. The first design asks for one 50 µs reading and cannot certify usability.

**8 points.** Award 3 for the table, 2 for the pause intervals and the two causes behind the tied score, 2 for the contract and assumptions, and 1 for a simpler alternative with a named concession.

## Page 5 · Review the second installation

### 12 · Separate availability from stale advice

| Case | Plain | Fast | Priority | Both |
|---|---|---|---|---|
| copper | 23.00 | 18.00 | 23.00 | 18.00 |
| wake | 25.55 | 23.55 | 25.55 | 23.55 |
| stamp | 19.10 | 17.30 | 19.10 | 17.30 |
| tie | 25.55 | 23.55 | 25.55 | 23.55 |
| drain | 25.90 | 18.85 | 17.90 | 16.85 |
| after | 22.00 | 16.00 | 22.00 | 16.00 |
| Served / required | 2/5 | 4/5 | 3/5 | 4/5 |

For *wake* the request on Both completes at 4.60. The last poll was 4.55. The next at 8.55 is skipped. Pickup is at 12.55 and completion at 23.55. The original promise assumed no missed reads. Local expiry still protects the display and the local pause path is available.

| Both | At W | First blank after a number | Added ticks | Lost ticks |
|---|---|---|---|---|
| copper | LOW | 22.05 | 0 | 0 |
| wake | HOLD | No number | 0 | 0 |
| stamp | LOW | 22.05 | 50 | 0 |
| tie | PAUSED | No number | 0 | 0 |
| drain | INSPECT | 22.05 | 0 | 24 |
| after | LOW | 22.05, PAUSED | 0 | 0 |

In *stamp*, a 2.50 ms lag extends LOW from 22.05 through 24.50. In *drain*, the mixed clock is 1.20 ms ahead. It suppresses the readings from 20.85 through 22.00. In *after*, local pause at 22.05 prevents an extra number on either clock. The service decision is already due. In *tie*, pause at 22.00 waives service, the only waiver. The host continues its work after that pause.

### 13 · Renegotiate the timing budget

With at most one skipped poll, the longest grid wait is (T − 0.05) + T. Both requires 10 + 3.60 + 2T − 0.05 ≤ 20, or T ≤ 3.225 ms. Choose 2 ms among the offered settings. This restores a bound of 17.55 ms at 500 checks per second. The original 4 ms setting used 250.

At 100 kbit/s Priority needs 10 + 7.20 + 2T − 0.05 ≤ 20. This gives T ≤ 1.425 ms, so choose 1 ms and get 19.15 ms at 1,000 checks per second. This design is attractive if the link cannot run fast enough. Extra checks can cost energy or compete with other work. The assumed limit of one missed read needs testing again. Even a perfect score on the second table at a shorter period would not establish a bound on its own.

### 14 · Take a trace into feedback

I would compare the instant a software queue admits a message with the first start bit on the wire. Fill the driver with several log records, launch the request at different byte boundaries, and count how many ordinary bytes leave after the request is pending. More than 20 on either side would disprove the priority assumption. Record the host read, release contact and visible display transition on a shared timebase. Pause while the write is pending and check the actual mode.

At 5 Hz the period is 200 ms. A fixed delay d contributes a lag of 360° × d / 200 ms. This gives 21.6° at 12 ms and 36° at 20 ms. Both can pass the same deadline. The pass count drops the 14.4° difference and the order in which delays occurred. Preserve the sequence for the next chapter.

**8 points.** Award 2 for the decision ledger and missed poll, 2 for the clock audit and pause boundary, 2 for the revised bound and alternative, and 2 for a measurement that could refute the proposal and the phase calculation.

Add the five scores for a total out of 40. Keep the original ledger beside the revision. A reader should be able to point to the single assumption that changed.

[Chapter 16](README.md) · [Course map](../README.md)
