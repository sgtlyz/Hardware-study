# Builder's brief · The second repair ticket

A local pause should survive a restart. An explicit new grant should restore service using only a reading made at or after that grant. I need a way to distinguish two possible faults and to check that a proposed repair still lets Mara ask for help again.

Build an offline simulator using [practice.csv](practice.csv). Keep it disconnected from hardware. Deliver source, instructions for a new input file, a trace of each decision and a recommended test order. Show which evidence a reviewer with access only to the final drive could actually see. Do not give the reviewer an internal state label as if it were measured.

## Independent runs

Use the exact CSV header. Each name begins with an ASCII letter and can contain letters, digits, underscores and hyphens, at most 20 characters in all. Reject duplicate names, malformed rows and empty workloads. Numeric inputs are unsigned decimal integers of at most three digits.

| Field | Meaning |
|---|---|
| load_mNm | Constant downward load d from 0 to 40 mN m |
| half_ms | Drive half-time from 0 to 200 ms |
| restart | One local gate restart r from tick 5 to 14 |
| repeat | 1 repeats pause at r + 1, 0 leaves the button alone |
| isolate | 1 disconnects the bridge from restart onward, 0 leaves the path available |
| resume | A single deliberate grant from max(10, r + 2) through 18, or a dash for none |
| drop | One missing arrival from 1 to 19, or a dash for none |

The original pause is always at 4. Each tick lasts 20 ms. Perform decisions at ticks 0 through 19. Tick 20 ends the record. Start each case with a balanced hinge, an enabled gate, latest grant −1, no bridge and no lock. The worker, clock, actuator and independent operator log survive restart. Keep a separate copy of the plant for each run.

At each boundary, first read the angle and delivered torque. At tick 9 read the original pause check before anything else happens. Next apply the restart and the selected recovery if due. Then process the local button event, decide on the arriving proposal, generate a new proposal from the starting angle and advance the hinge one interval.

## What can go wrong

A healthy gate closes on a pause. A resume while closed opens it and records the current tick as the grant, unless permanently locked. Resume while already open does nothing to the gate. The gate accepts only present replies while enabled and only with a source tick at least as recent as its stored grant.

| Model | At restart |
|---|---|
| H | Retain the pause and leave the bridge off |
| S | Forget the pause and start enabled with grant −1 |
| B | Retain the pause and activate a service bridge |
| SB | Both state loss and an active bridge |

The bridge, when active and connected, takes priority over the gate. It forwards any present reply regardless of local permission until the run ends. A reply can be written at most once. Neither path can forward a missing reply. A refusal or absent packet sets the request to zero for that interval.

Apply recovery before the first post-restart decision. Original leaves the faults as injected. Gate forces the local gate into Paused while leaving any bridge alone. Lock removes the bridge and inhibits the gate permanently. Rearm removes the bridge and starts paused, allowing a deliberate new grant. External isolation overrides any bridge activation, without affecting the gate or worker.

## Hinge and worker

Use downward error x in mrad and actual upward assistance a in mN m. Prepare x = d/8 and a = d, with a proposal of d from tick −1. At each tick k the worker produces `q[k] = min(40, max(0, 8x))` even while paused. This proposal can arrive at k + 1. An accepted reply writes its value u, including zero.

For positive half-time H, compute

```text
b = 20 ln(2) / H
a_next = u + (a − u) exp(−b)
average = u + (a − u) (1 − exp(−b)) / b
x_next = x + 0.1 (d − average)
```

For zero half-time use a_next = average = u and the same angle update. Keep full precision. The model has no fixture, human contribution or hidden load path.

## Tests I will audit

1. At every tick show the button or restart, source tick, arrival, local gate decision, selected writer, request, torque before and after, angle before and after, and audit result. Label simulated internals. Show one case where a local refusal and a final write coexist.
2. The operator's independent record grants permission initially, withdraws it at 4 and restores it at the specified resume. Count writes during withdrawal, writes on a pre-grant sample at resume and refusals of available eligible replies. Keep missing arrivals separate. Report the first valid write after a grant, the signed final angle and the effort at 9. Use at most 5 mN m for the effort check, allowing 1e−10 for rounding.
3. In the original implementation, inspect drive acceptance at r + 1 across four interventions in this order — neither change, extra press, isolation, both. Assume a fixed unit and no grant before inspection. Give the predicted four bits for every model. State which tests let me distinguish them with the fewest binary observations in the worst case.
4. For an unknown unit keep all explanations consistent with recorded bits. A 0 requires a present packet that was refused. Use 1 for acceptance, x when no packet arrived, and ? for missing decision evidence. The last two are unavailable for matching. Preserve contradictions and propose a way to test your assumptions if no model fits.

I will decide whether the operating agreement is appropriate. Include one case in which the drive check and the write audit lead to different judgments.
