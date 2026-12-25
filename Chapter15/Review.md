# Review 15 · The last number on the screen

Open after completing [Trial.pdf](Trial.pdf) and lab page 5. Keep your original recommendation in front of you. If it changes, mark the first observation that changed it.

## Page 1 · A display that can withdraw advice

### 1 · Reconstruct a failure

The target is at 2 + 80 = 82 ms. Keep at least 60 ms of lead, so 82 − 60 = 22 ms is eligible. At 23 ms only 59 ms remain. The reply at 7 ms does not restart either clock.

| View | 8 ms | 22 ms | 23 ms | 208 ms |
|---|---|---|---|---|
| Required, no pause | LOW | LOW | HOLD | HOLD |
| Host, no pause | LOW | LOW | LOW | HOLD |
| Required, pause at 8 | PAUSED | PAUSED | PAUSED | PAUSED |
| Host, pause at 8 | LOW | LOW | LOW | PAUSED |

Every LOW here carries 1.78815 mm. Without a pause the wrong interval is [23,208), or 185 readings. With a pause it is [8,208), or 200 readings. Every wrong view in the second run shows an ineligible number and misses a pause. Adding the two labels would count the same 200 readings twice.

### 2 · Draw the boundary

For the simplest live design I would wire the release contact and pause input to a local controller. Its timer stamps release, creates the ticket and checks age on every read. The laptop accepts a copy of the ticket, evaluates G1 and sends a candidate back. Only the controller can write to the local display. The laptop can keep a history labelled with its observation time.

If the laptop freezes before sending its result, the local clock can still expire the ticket. In *waiting* the display correctly stays at HOLD and Mara gets no forecast. If the controller takes its power from the laptop and the port turns off, we have lost the assumed independent path. The same problem arises if the display routine waits indefinitely for a host acknowledgment.

**8 points.** Award 2 for the three time boundaries, 2 for the table, 1 for the intervals and overlap, 2 for a complete assignment of responsibilities and 1 for a dependency and an unavailable but correct view.

## Page 2 · The processor

### 3 · Average demand

Over a representative 40 ms period the work totals 10 input slots, 8 filter slots, 8 prediction slots and 4 logging slots. That is 30 CPU ms in 40 elapsed ms, or 75%. We count the critical section once as part of the logging work. The prediction budget corresponds to 0.008 s × 16,000,000 cycles/s = 128,000 cycles. This is a proposed execution allowance. Instructions can take several cycles. Neither the count nor the long-run average locates the idle time relative to Mara’s deadline.

### 4 · Count the competing jobs

Until completion, input arrives at 0, 4, 8, … strictly below W. That gives ⌈W/4⌉ arrivals. At exactly 20 ms only 0, 4, 8, 12 and 16 count. An arrival at 20 can affect the next slot only. Count F in the same way. The lock holder needs B units of processor service. Its elapsed wait may include I and F, so using elapsed lock time and then adding I and F again would overcharge.

Begin with W₀ = 8 + B. Iterate Wₙ₊₁ = 8 + B + ⌈Wₙ/4⌉ + ⌈Wₙ/5⌉. The first guess counts unavoidable work. The update is monotone and cannot jump past a fixed point above the guess. Even with B = 4, the update at 40 gives 30, so the integer sequence is bounded. In the stated schedule the first fixed point accounts for every occupied slot up to completion. No older job, suspension or idle slot is left to explain.

| B in CPU ms | Guesses in ms | W in ms | Delivery on desk clock |
|---|---|---|---|
| 0 | 8, 12, 14, 15 | 15 | 17 |
| 1 | 9, 14, 16, 17, 18 | 18 | 20 |
| 2 | 10, 15, 17, 19 | 19 | 21 |
| 3 | 11, 17, 20 | 20 | 22 |
| 4 | 12, 18, 21, 23 | 23 | 25 |

### 5 · Check independently

Read each group left to right, one letter per 1 ms slot. Time here starts at release.

| Elapsed interval | B = 3 | B = 4 |
|---|---|---|
| [0,5) | I F L L I | I F L L I |
| [5,10) | F L P I P | F L L I P |
| [10,15) | F P I P P | F P I P P |
| [15,20) | F I P P P | F I P P P |
| [20,23) | Finished | I F P |

At B = 3 the lock opens at 7 ms. At B = 4 it opens at 8 ms, just as I arrives. By 20 ms P has completed seven slots in the second run. Both I and F arrive at 20, so the last slot of P ends at 23. Of B = 1, 3, 4, only B = 1 still works with an additional 2 ms of elapsed delay after execution. Its response becomes 18 + 2 = 20 ms.

If the extra cost runs on the same processor before P finishes, count interference again. For example, increasing P itself from 8 to 10 CPU ms with B = 1 gives the same recurrence as the original B = 3 case. There need not be a one-to-one relation between additional CPU service and additional latency.

**8 points.** Award 2 for utilization, cycles and the distinction between them and response, 2 for the recurrence and endpoint, 2 for iterations and absolute arrivals, and 2 for both schedules, the jump and the overhead decision.

## Page 3 · A recorder that fills

### 6 · Close the budget

Common allocations total 640 + 384 + 2 × 64 + 256 = 1408 bytes, including the reserve. Keep the prediction workspace live throughout the recording. A 32-slot ring needs 512 bytes.

| After reserve | Split | Local or Short |
|---|---|---|
| Bytes available for the ring | 640 | 256 |
| Maximum 16-byte records | 40 | 16 |
| Margin with 32 slots | +128 bytes | −256 bytes |

A negative margin rejects the layout. The maximum rings use all of the available allocation. The reserve remains intact. An implementation that uses an empty slot to distinguish full from empty would lose one usable record unless the design changes.

### 7 · Fill the queue

The stamps are 0, 4, …, 196 ms. Fifty records need 800 bytes. The next record at 200 lies outside the test.

| Plan | Lost | Keep newest | Keep earliest instead |
|---|---|---|---|
| Split | 10 | 40 through 196 ms | 0 through 156 ms |
| Local or Short | 34 | 136 through 196 ms | 0 through 60 ms |

Waiting for space under the lock introduces a device wait whose duration depends on the host. The bounded CPU service B no longer bounds the delay in the recurrence. A local prediction could again depend on laptop recovery.

If every sample must survive a 200 ms outage, I would require space for all 800 bytes and a bound on the next drain. Short needs 544 more recording bytes at the specified rate. A longer unbounded outage would defeat any fixed-size recorder. For the live rehearsal I would overwrite old telemetry, increment a loss counter in the state allocation and mark the gap when exporting the log. Keep the pause and release state outside this expendable ring.

There is a reason to object to that choice. Mara may want to diagnose the instant of release, precisely the part the rolling ring discards. A recorder that freezes its first 16 entries answers a different question at the same memory cost.

### 8 · A small neural model

The two weight matrices have 12 × 16 + 16 × 1 = 208 bytes. Seventeen biases need 68 bytes. Total parameter storage is 276 bytes. A flash-resident representation may still require SRAM for activations, accumulators and a deeper stack. A RAM copy of all parameters alone would exceed Short’s 256 available bytes even with an empty ring, given the other allocations.

I would measure execution cost again and compare drops and threshold decisions on independent installations, particularly near 1.90 mm. A new approximation inherits neither the original numerical outputs nor evidence about a changed washer.

**8 points.** Award 2 for the complete memory table, 2 for losses and retained ranges, 2 for the broken assumption and both remedies, and 2 for the parameter count, omitted costs and a testable claim.

## Page 4 · A recommendation before the trial

### 9 · Compare the four designs

These are delivery times on the desk clock. A reply can arrive after it has ceased to be useful.

| Case | Host and Split | Local | Short | Required | Failure |
|---|---|---|---|---|---|
| clear | 7 | 17 | 17 | Yes | None |
| silent | 7 | 20 | 20 | Yes | Host holds LOW from 23 through 207 |
| interrupt | 7 | 20 | 20 | No | Host misses PAUSED from 8 through 207 |
| waiting | 208 | 21 | 20 | Yes | Host and Split have no timely number |
| last | 22 | 22 | 20 | Yes | None under the one-tick rule |
| busy | 7 | 25 | 20 | Yes | Local finishes late |

| Plan | Wrong | Stale | Missed pause | Served / required |
|---|---|---|---|---|
| Host | 385 | 385 | 200 | 4/5 |
| Split | 0 | 0 | 0 | 4/5 |
| Local | 0 | 0 | 0 | 4/5 |
| Short | 0 | 0 | 0 | 5/5 |

The first Host failure in file order is *silent*. The first by time within an individual run is *interrupt*. A service failure becomes certain once the 22 ms reading has passed. In *last*, changing the required time on screen from one tick to two would change the scores even with exactly the same execution trace.

### 10 · Freeze the decision

My signed proposal would be Short, with a 16-slot ring that counts overwrites and retains the newest telemetry. Copy the shared record under the lock, give the waiting prediction access before reacquisition, and let the logger format its private copy later. I accept losing the beginning of a long log only for this live use. I would reopen the decision if the display, handoff and other delays together exceeded 2 ms at the worst release or if Mara needed the lost records to reconstruct the motion.

For a live display that may stay blank in an outage, Split is attractive. It avoids maintaining a local implementation of G1 and keeps 24 more records. For a comparison of drawings at lunch I would print two dated predictions with their fixture assumptions. No one would mistake them for an instrument following the arm.

**8 points.** Award 3 for the public ledger, 2 for distinguishing wrong views from missed service, 2 for a signed choice including capacity, losses and a reversal condition, and 1 for a simpler design with an explicit change in purpose.

## Page 5 · Review the independent workload

### 11 · Explain the reserved cases

| Case | Host and Split | Local | Short | Required | Plans missing service |
|---|---|---|---|---|---|
| frost | 6 | 22 | 20 | No | Waived |
| stutter | 23 | 25 | 20 | Yes | Host, Split, Local |
| return | 22 | 22 | 20 | No | Waived |
| overlap | 7 | 21 | 20 | Yes | None |
| quiet | 207 | 25 | 20 | No | Waived |
| late | 24 | 25 | 20 | Yes | Host, Split, Local |

| Case | Host wrong | Host stale | Missed pause | What the observer sees |
|---|---|---|---|---|
| frost | 16 | 16 | 16 | INSPECT persists on [14,30) after the pause |
| stutter | 0 | 0 | 0 | Recovery at 23 gives HOLD |
| return | 0 | 0 | 0 | Recovery at 22 gives PAUSED |
| overlap | 0 | 0 | 0 | LOW remains eligible until after recovery |
| quiet | 197 | 0 | 197 | HOLD persists on [10,207) instead of PAUSED |
| late | 0 | 0 | 0 | HOLD throughout, even without a stall |

In *quiet* the reply was ready exactly at the start of the outage. No number ever appeared. A detector that watches only whether the screen has a number sees no change when the operator presses Pause. It would certify the entire 197-tick failure.

In *stutter* Short has already withdrawn LOW by recovery. In *return* Short shows INSPECT at 20 and 21, then PAUSED. The other plans receive their replies exactly at the pause and never show a number. In *overlap* the host recovers at 21, while the frozen view is still right.

| Plan | Wrong | Stale | Missed pause | Served / required |
|---|---|---|---|---|
| Host | 213 | 16 | 213 | 1/3 |
| Split | 0 | 0 | 0 | 1/3 |
| Local | 0 | 0 | 0 | 1/3 |
| Short | 0 | 0 | 0 | 3/3 |

### 12 · A proposed bench test

I would keep Short as a candidate for a bench trial. On a release with B ≥ 1 it uses 18 ms. An extra 3 ms of elapsed delay produces a response of 21 ms and a desk time of 23 ms. Availability fails on the first required trial, *stutter*. The ideal reviewer still withholds the expired number. If the extra 3 ms were processor work inside P, recomputing with 11 CPU ms and B capped at 1 gives W = 23 ms, an even later finish. A display driver that also blocks pause processing requires a separate test.

On a display-only bench I would put the release contact, a worker-start marker, a completion marker and a light sensor over a changing display patch on one time record. Put the patch in the same update as the mode. Observe the actual mode as well, since a flashing patch alone cannot distinguish HOLD from PAUSED. Keep the laptop silent through expiry. Sweep release phase across the longest lock, a full ring and input interrupts. Pause during a write, at recovery and between replies. Check for an extra flash of the candidate view at the tie.

A quick run with an empty queue can miss the blocking interval completely. Report the longest observed delay, instrument resolution and conditions. A measured maximum alone cannot justify a universal upper bound. The experiment also leaves a human question open. A view that lasts one millisecond may be useless to Mara even when it earns full service credit.

### 13 · Hand a budget to Chapter 16

Allow 20 − 8 − 2 = **10 ms for the request and reply together**. The directions may cost different amounts. A baud rate alone cannot tell us how long a record waits behind earlier traffic. This replay also gives no evidence about clock offset or time spent in a host queue.

**8 points.** Award 2 for the six arrival rows, 2 for the fault intervals, totals and tie, 1 for the revised timing verdict, 2 for a measurement plan that can detect a misleading fast run and 1 for the shared communication budget.

## Keep with the design

Add the five page scores for a total out of 40. Keep the first failed trace, the signed choice and any revision together. Before advancing, be able to draw one run where a correct screen gives Mara no answer and another where a correct number outlives its authority.

[Chapter 15](README.md) · [Course map](../README.md)
