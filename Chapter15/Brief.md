# Commission 15 · A display that can withdraw a forecast

Mara rehearses a release with a cardboard arm. The laptop occasionally stops publishing. She still needs the display to acknowledge a pause, and she wants an on-time forecast whenever she lets the release continue. Design a replay that lets me judge these promises separately. I will choose the machine and the loss policy.

Use this brief and [practice.csv](practice.csv) as your entire input. A paper ledger or an offline program is fine. Keep the input unchanged. Do not connect to hardware, use a network or look for other cases. The apparatus is advisory and has no actuator.

## One clock and one release

Use integer milliseconds, starting fresh for each row. At 0 ms the A fixture is mounted. It is attested at 1 ms. The arm is released level and still at 2 ms, creating one ticket. There is no other release or remount. The answer predicts the downward displacement of a mark 80 ms after release. Mara needs at least 60 ms of lead.

| Radius of the left stack | Supplied G1 reply | Eligible view |
|---|---|---|
| 30 mm | 1.78815 mm | LOW |
| 28.5 mm | 2.43871 mm | INSPECT |

The dividing line is 1.90 mm, with equality assigned to INSPECT. Use the supplied values exactly. At each integer instant take all events together and form one view.

1. At and after a pause, show PAUSED without a number. There is no resume. Pause wins a tie with a reply or recovery.
2. Otherwise show the eligible view and value from delivery through 22 ms inclusive. A late reply gets no time on screen.
3. At every other time show HOLD without a number. The clock keeps moving in silence.

## Inputs and fault

The CSV header is exact. Each case name is unique, begins with an ASCII letter and uses up to 20 letters, digits, underscores or hyphens in total. The radius field is exactly 30 or 28.5. Use one to four decimal digits for integer fields. Reject invalid rows and empty workloads. Do not infer missing timings.

| Field | Meaning |
|---|---|
| ready_ms | Desk time when the host result is ready, 3–500 |
| start_ms | First desk time the host cannot publish, 3–500 |
| duration_ms | Length of the outage, 0–500 |
| pause_ms | First pause instant, 3–500, or a dash for none |
| block_ms | Remaining CPU time B under the logger’s lock, 0–4 |

Let s be the start and e the sum of start and duration. On [s,e) the host cannot publish. If the reply becomes ready in that interval the host delivers it at e. Otherwise delivery equals ready time. Duration zero leaves publication unchanged. Assume the host has caught up on every event before its first view at e. No other fault occurs. The local clock, display and pause input remain powered.

## Compare these plans

| Plan | Delivery | What the observer sees |
|---|---|---|
| Host | Host delivery above | Freeze the previous pixels on [s,e). Otherwise show the current decision. |
| Split | Same host delivery | A local reviewer always shows the current decision. |
| Local | Release time plus worker response W(B) | Same local reviewer |
| Short | Release time plus W(min(B,1)) | Same local reviewer |

Calculate the worker’s completion even if a pause makes the answer unusable. Treat the local reviewer as an independent event path with zero added delay. List the evidence we would need before carrying that assumption to a board.

## One processor

Restart the worker’s clock at release. Use preemptive priority on whole 1 ms boundaries. Input I takes 1 CPU ms every 4 ms and filter F takes 1 every 5 ms. Both first arrive at zero. There are no earlier input or filter jobs. The prediction P takes 8 CPU ms every 40 ms. The logger L uses 4 every 40 ms, of which B remains under a lock already held at release. The model includes dispatch time and has no other waits or jitter.

At each boundary add arrivals, then run the first ready job in this order. Serve I, F, the lock holder until it releases, P, then other logging work. Stop at P’s first completion. An arrival exactly at completion cannot delay that completion. Short copies a small record and hands off the lock to P before doing other logging. The change caps blocking at 1 CPU ms. Total logging CPU time stays at 4. Check the schedule independently by counting higher-priority releases inside a proposed response interval.

## One recorder

Independently budget 2048 bytes of SRAM. Keep 640 for state and drivers including counters, 384 for the stack, two 64-byte message buffers and 256 in reserve. Local and Short also need 384 bytes of prediction workspace. Use every slot of a ring. Start it empty. Enqueue 16 bytes at 0 ms and every 4 ms during [0,200) with no drain. Show how many records fit, which timestamps survive and how many were lost if you keep the newest records. A full ring must never stall a live prediction.

## What to return

For every case and plan give delivery time, visible intervals and the first wrong instant, if any. Compare with the ideal decision using **that plan’s own delivery**. Read from t = 0 through one tick past the latest of 23 ms, recovery, delivery and any pause. Count wrong modes once per tick. Separately count wrong numeric views and missed PAUSED acknowledgments. A reading can appear in both subtotals.

Service means at least one correct numeric reading by 22 ms. Mark service waived if a pause occurred by 22 ms, even if a number appeared earlier. Keep scoring every mode. Report served and required counts separately.

Return the worker schedules for B from 0 through 4, the memory ledger and a short case for the least complex design that meets the live requirements. I require zero wrong views, every required release served, memory within budget and explicit loss accounting. Name one change in the request that would let you simplify the machine. Label all timing and storage assumptions. I will test the design on a second workload before accepting it.
