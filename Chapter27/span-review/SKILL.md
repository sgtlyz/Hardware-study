---
name: span-review
description: Review a supplied cord span beside a sliding card. Use for a conditional projected-clearance calculation and a disputed bench reading. Leave project acceptance with the reviewer.
metadata:
  version: "1.0"
---

# Review one free span

1. Obtain the reviewer's purpose, datum, installation id and limits in mm. Establish whether a guide holds a particular material mark or permits slip. For a sliding guide use a defensible per-side length limit. If no such limit is available, stop and request it.
2. Freeze one object with integer fields run_min_mm, length_max_mm, edge_min_mm, anchor_max_mm, width_max_mm and required_mm. Round the run and card depth down. Round the length, anchor depth, width and requirement up. Never round a measured interval inward. A lower bound on separation must be positive. If the tool cannot represent a value, retain it and use a separately documented calculation.
3. Ask for one bound_span call only through the authorized host. If the grant is missing or withdrawn, record HELD. Do not find an alternate route. Retain the input, id and reply. Stop on an error, mismatched id or disputed copies. Record hand arithmetic separately.
4. For horizontal run d, length L, edge H, anchor a, width w and target R, check that L is at least d. Compute U = 2(H − a − R) − w. The span is covered under the model only if U is nonnegative and U squared is at least L squared minus d squared. Check both the reported bound and finding. Require an independent record for each span.
5. Compare the measured interval to the target and to the model's lower bound. A reading entirely below that bound calls the setup or measurement into question even if it meets the target. Keep a missing reading unresolved. A loose clamp, moving datum or unverified limit reopens the claim.
6. Return the supported claim, disputed premise, evidence source and a proposed next test. Report replacement time and disturbance separately. Do not authorize handoff or operate hardware.
