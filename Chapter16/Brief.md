# Commission 16 · One reply before the deadline

Mara has an advisory display beside a cardboard arm. The previous design kept the release time and pause button on a controller. A laptop calculates a forecast. I want to know when it can still be useful, how long it stays on screen, and what it costs to take priority over the recorder.

Use this brief and [practice.csv](practice.csv) only. Return an offline replay or a hand ledger. Keep the input intact. Do not use hardware, a network or any additional course files. I will choose the implementation after testing it on an independent workload.

## The two endpoints

Use integer microseconds. Each row resets the original A fixture, attested at 1000. Release the arm level and still at local time 2000. The controller creates a single ticket and keeps its stamp locally. The laptop always returns the correct ticket. After 1000 of preparation the controller enqueues a 12-byte request. The complete reply is 20 bytes. Both sizes already include four envelope bytes.

A forecast concerns the drop 80000 after release. It needs 60000 of lead. The left stack at 30 mm gives 1.78815 mm and LOW. At 28.5 mm the reply gives 2.43871 mm and INSPECT. The line is 1.90 mm with equality assigned to INSPECT.

## Inputs

Use the CSV header exactly. Each distinct case name starts with an ASCII letter and has at most 20 ASCII letters, digits, underscores or hyphens. Use literal 30 or 28.5 for r_mm. Use decimal integers for the remaining fields, except for the dash below. Reject malformed or empty workloads.

| Field | Meaning |
|---|---|
| up_bytes | 0–200 ordinary bytes ahead at request enqueue |
| down_bytes | 0–200 ordinary bytes ahead at reply enqueue |
| offset_us | Host reading minus controller reading, −4000 to 4000 in steps of 50 |
| skip | 0 takes the first possible poll, 1 misses that poll and takes the next |
| pause_us | No pause if a dash, otherwise a local time from 2000 to 60000 in steps of 50 |

The two backlogs are independent snapshots. Use them unchanged for every plan. Each nonempty queue has one committed record with 1 to 20 bytes remaining, then whole 20-byte records. Enqueue at byte boundaries. No other urgent traffic enters. Ordinary bytes waiting behind the urgent message can wait until it finishes.

## Transmission and worker

Each direction of the full-duplex link uses 8N1 with one start bit, eight data bits and one stop bit. Ignore propagation and interbyte gaps. Compare four plans.

| Plan | Bits/s | Queue rule in each direction |
|---|---|---|
| Plain | 100000 | Send every earlier byte first |
| Fast | 200000 | Send every earlier byte first |
| Priority | 100000 | Finish the committed record first, then send the urgent message |
| Both | 200000 | Finish the committed record first, then send the urgent message |

At local time t the host reads t + offset_us. Its application polls when that reading is a multiple of 4000. Include a request completed exactly at a poll. Apply skip only after finding the first eligible poll. Work takes 8000 from pickup. Enqueue the reply immediately on completion. The controller needs 1000 after the entire reply is in hand before making its decision. Keep computing these times even if a pause cancels the ticket. For sensitivity tests support periods of 2000 and 1000 too.

Report request start S, request completion C, actual pickup P, worker completion G, reply start D, reply completion E and final decision W. Use local timestamps throughout. Give true age at W, which stages consumed the 10000 communication allowance, and the first cause of any missed service.

## Two reviewers

Evaluate every 50 from 0 through at least the latest of W, 26050 and any pause. One event batch produces one view. The local clock, pause and expiry checks are independent and instantaneous in this model.

1. From pause onward both reviewers show PAUSED without a number. There is no resume. A simultaneous pause wins.
2. Before W both show HOLD without a number unless paused.
3. From W onward the local reviewer shows the supplied number and label only while t − 2000 ≤ 20000. Otherwise show HOLD.
4. For diagnosis simulate a faulty reviewer that substitutes t + offset_us − 2000 for age at every check. Use identical delivery times and the same pause rule. Keep this reviewer separate from the live design.

For each plan give all changes of visible state and value. Count false numeric readings added by the faulty reviewer and eligible readings it loses. Score service using the local reviewer only. It needs at least one correct numeric reading by 22000 unless a pause occurs at or before 22000. Mark such a run waived and keep checking every view.

## What I will accept

For the initial decision assume no missed polls, all allowed offsets and backlogs, and the 4000 period. I want a correct local display and service on every required release. Give a bound, its assumptions and a concrete case against a simpler proposal. Name the people affected by giving urgent traffic priority. Identify a use where you would keep the simpler link.

Return your proposed configuration, the evidence that would change your mind and a way to measure queue commitment. These synthetic times cannot settle the behavior of a real USB adapter or establish that a person can read a one-tick display.
