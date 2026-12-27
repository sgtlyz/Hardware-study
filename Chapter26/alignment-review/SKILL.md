---
name: alignment-review
description: Review one supplied five-frame cup alignment record for a technician. Use for a saved synthetic strip with an explicit evidence rule and a request for a clip recommendation. Stop before retrieval or actuation.
metadata:
  version: "1.0"
---

# Review one saved strip

1. Ask the reviewer for the purpose, the exact row and the rule (v1 or v2). Keep the supplied strings intact. Do not infer a missing version. A well-formed unfamiliar version can be submitted for a checked refusal. Use a fresh record for a different purpose or a new attempt.
2. Open the [review slip](references/slip.md). Ask which operation the host exposes. Request at most one **assess_alignment** call on the approved row and version through the designated local host. Allow the host to assign the call id and enforce its current grant. If unavailable or withdrawn, record HELD. Do not use another route or present a hand calculation as a tool result.
3. Retain the original request and delivery. Stop on a timeout, an old id, conflicting copies, a tool error or a protocol error. Record the incident separately. A new attempt requires the reviewer to choose it. Never substitute an old reply.
4. Require independent checking against the frozen row. Setup A uses micrometres at 0, 25, 50, 75 and 100 ms. Clip each reading's ±10 interval to [0,1200]. A question mark spans the full range. Take the maximum of the five lower ends and the maximum of the five upper ends. Check the case, version, units, shape, branch and cited local bound. Use the host's independent validator for format and refusal reasons.
5. OVER requires a recorded lower end above 900. Cite any such frame under v1 and the earliest under v2. WITHIN requires the peak upper end to be at most 900. Otherwise mark OPEN and cite a slot whose upper end exceeds 900. A checked REJECT explains why no finding was possible. If the independent check disagrees, preserve the objection and withhold the recommendation.
6. Return a short slip. Distinguish the first **provable sampled** exceedance from the unknown onset of motion. State what an additional clip could settle. The technician decides whether to spend the single retrieval. Leave it unspent. No fetching, device command, repeat trial or change of consent belongs to this review.
