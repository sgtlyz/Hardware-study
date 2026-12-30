# Six reviews for the motion bench

For the current course use [the six SO-101 reviews](../SO101/Reviews.md). Review 4 below is also the motor requirement for that route. The other five reviews here cover the original bench.

Start a [record](Record.md) at every change. Use **replay**, **bench** or **independent** for each claim. Reserve independent for another person's reproduction. Choose limits before observing a run. The limits below are teaching targets that you may tighten with a written reason. A failed target starts a revision. Missing equipment leaves the corresponding test open.

## Review 1

Use [Chapter 01 lab page 2](../Chapter01/Lab.pdf) and [guide page 1](Guide.pdf). Keep meter-only and loaded readings with the actual supply voltage and tolerance calculation. Save the zero burst, a second angle burst, a short manual reversal and matching video. State whether the reference moved, the electronics changed or the result is undecidable. A wrong prediction with a measured cause is useful evidence.

## Review 2

Submit a dimensioned SOLIDWORKS assembly and a physical coupon, a picture of the connected plug, two competing cable routes and an as-built measurement. Change one dimension after the first fitting. Recheck the original interference through the entire sweep. Keep the passive arm and its release log separate. A screen capture cannot establish physical clearance.

## Review 3

Calibrate once at zero. Reserve an unseen mounting for an independent test without re-zeroing. At 15°, 27° and 40°, take three bursts on each of two mountings. Compare the raw estimate, a calibrated estimate and the protractor. Target a worst absolute error of 3° or less including reference uncertainty. Reject a moving capture. Require slow, hold and fast respectively in all six sets of three. Report every refusal. A bias shared by all samples will survive averaging.

## Review 4

Follow [guide pages 3–5](Guide.pdf) in order. Retain a pin audit, PWM scope trace, independent enable-release trace, shaft film, startup pulse and a fixed-duty baseline. Establish a feasible bias at both speeds before feedback. Tune gains at 20 rpm only. Freeze them before testing 35 rpm. Compare fixed duty, P and PI using the same bias at each target. Randomize three repeats of each condition per target. Count every start, including aborts. Cool and inspect between runs.

For each full run calculate mean absolute error over intervals starting at or after 1.5 s, peak absolute error, intervals at each duty limit and turns. Target final error at most 3 rpm with no early trip. Require the independent film and integrated count to agree within the declared frame and marking uncertainty. If they disagree, withhold the speed claim. Pick the simplest controller justified by the complete table. One improvement at a single target cannot settle the choice.

**Read a duty row.** Each RUN command covers the interval from its timestamp to the next one. Count each interval once, including the first. The final DONE zero has no interval. The [scorer](review.py) reports zero and 140 separately and sums them in `at_limit_intervals`. Rounding alone can put a command on a limit. To establish clipping, reconstruct the request before rounding.

**Align the film.** Use a shared timing cue visible on film with a known offset to the first PWM edge. The serial table arrives after the stop. In a constant-rate 60 fps example, a start at frame 120 and a logged cutoff at 2.000 s put the last observation at frame 240. Exclude later coast. If each endpoint is uncertain by half a frame and speed near both stays below 36 rpm, timing alone can account for 36 / (60 × 60) = 0.010 turn. Include cue offset uncertainty and mark-reading error too. Without a reliable cue, leave agreement open.

The [host replay](replay.cpp) accepts an optional target of `20` or `35` rpm. This changes the reference only. The toy bias stays fixed. Use `python -B checks.py --cpp` in this folder to verify both scores if g++ is available.

## Review 5

Demonstrate the physical release path with the motor disconnected before testing an early operator release under guard. Report scope timing and filmed coast separately. In host tests inject a late interval, no edges, invalid transition, reverse motion and fault input. A live disconnection, jam or induced short is prohibited. List what each test cannot reveal. Repeat one accepted condition on a new installation and preserve all failed starts. Describe who can halt work, isolate the supply and authorize another attempt.

## Review 6

Build the service harness and review a KiCad board as described on [page 6](Guide.pdf). Deliver editable schematic and board, ERC and DRC results, a full-scale connector print, a continuity sheet and a photo of the actual harness. Identify which parts were fabricated. A layout alone earns design evidence only.

Have a reviewer pick one pose inside each band and one in the gap, in private. Predict outcomes from the independent angle reference with uncertainty. Allow no command when the reference interval crosses a boundary. Preserve the first three attempts. The operator may run only an already commissioned speed after manual confirmation. Compare the cue with a printed indicator using a blinded recording. Could a technician reliably tell the two speeds apart? Keep a simpler design if it wins.

Hand over the [skill](motion-review/SKILL.md), one permitted log, a withheld case, a changed brief and the first human intervention. Use the [40-point defense](../Chapter27/StudioReview.md) with the same evidence levels. Defend separately the angle, the local speed loop and the usefulness of the cue. A complete bench submission includes physical evidence at all six gates. A carefully documented hold still earns analysis credit.

[Workshop](README.md) · [Course map](../README.md)
