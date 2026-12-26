# Builder's brief · A pause that survives the next message

I am responsible for deciding what to offer Mara. She wants to withdraw permission for new corrections with one press. She may deliberately resume later. The first correction then needs a reading taken since that grant. I need to see the price of that choice, including extra motion while assistance fades.

Build an offline replay of [practice.csv](practice.csv). Use no devices, accounts or network services. Return the source, a command to run a different CSV, a table for all four policies and a tick log I can inspect. Include one test of your own. Give me a reason I might reject your recommendation. Leave decisions about acceptable support and real-world use to the reviewer.

## Time, units and input

Each row is independent. There are twenty 20 ms intervals. Tick 0 starts the first one. Tick 20 ends the last one and is observation only. Angle error is positive downward in mrad. Load is downward and assistance upward, both expressed as positive magnitudes in mN m.

| CSV field | Accepted values |
|---|---|
| case | Unique name of 1–20 ASCII characters. Begin with a letter. Then letters, digits, hyphen and underscore are allowed. |
| load_mNm | Constant integer load d from 0 through 40 |
| bias_mrad | Integer reading offset from −5 through 5, applied from tick 0 |
| half_ms | Integer drive half-time H from 0 through 200 |
| pause, resume | Separate lists of local button ticks from 0 through 19 |
| missing | Arrival ticks from 1 through 19 with no reply |

Use the exact header in the file. Use decimal integers with up to three digits. An empty list is `-`. Otherwise join strictly increasing ticks with `+`. Reject malformed rows and empty workloads. A tick may appear in multiple fields. No packets are retried.

## Reviewer and gate

Start with permission and a grant index of −1. At each tick, in this order,

1. Record the angle and delivered torque immediately before any action. Resolve any effort check due now, including at 20. End the loop at 20.
2. Process the local press. Pause wins over simultaneous resume. Discard the losing event. Repeated pause preserves the original episode. Only a resume without pause while paused reopens permission and sets the latest grant to this tick. Resume while allowed does nothing.
3. Consider the reply from sample `k−1`, unless that arrival is missing. The gate alone chooses the request. A refusal or missing reply sets it to zero for the interval. A write copies the reply, even when its value is zero.
4. Use the angle at the start of this tick to generate the next reply. Sampling continues during a pause. Advance the plant under this gate's own request. Do this independently for every policy.

Use a separate record of the operator's permission for the audit. Implement the following gates. A closed gate records `hold` first. An open gate with no arrival records `miss`. With a reply, record `write` except for the freshness refusal, recorded as `wait`.

| Gate | Closed when | Additional test |
|---|---|---|
| Tap | A pause occurs on this tick | None |
| Lock | Any pause has occurred, including now | None |
| Latch | A pause is in force under the local event rule | None |
| Fresh | As for Latch | Require the source index to be at least the most recent grant index |

## Motion

Prepare the hinge with `x = d/8`, `a = d` and the unbiased incoming proposal `q[-1] = d`. Each new proposal is `q[k] = min(40, max(0, 8(x + bias)))`. A reply from sample k arrives at k + 1 unless dropped.

Over one interval the request u is constant. For positive H, use

```text
b       = 20 ln(2) / H
a_next  = u + (a − u) exp(−b)
average = u + (a − u) (1 − exp(−b)) / b
x_next  = x + 0.1 (d − average)
```

At H = 0, set the interval average and next torque equal to u. Use the same angle update. Keep full precision until printing. The load has no other support in this model.

## What I will inspect

Show event, reference permission after the event, last grant, source tick, arrival or absence, gate decision, audit result, request, delivered torque before and after, angle, reading, new proposal and next angle. Make the first disagreement between any two gates easy to find. Use three disjoint counts per run.

- **Blocked** counts accepted writes while paused.
- **Old** counts writes while allowed from a sample earlier than the last grant.
- **Lost** counts refusals of present, allowed replies whose sample meets the grant condition.

Return the mean of the twenty absolute endpoint angles and the signed final angle. Track every new pause p independently. Read delivered torque at p + 5 before any new button action. Report *ok* at or below 5 mN m and *high* above, with the reading. Allow 1e−10 for numerical equality. A grant strictly before that tick makes the check *short*. An unfinished pause whose deadline lies beyond the run is *open*. Leave the numeric field empty for those two outcomes.

As a first check, the nominal run should stay at 1.25 mrad. Explain why a smaller mean angle cannot by itself settle the recommendation.
