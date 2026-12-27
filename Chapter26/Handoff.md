# A handoff for the independent capstone

Take your signed prediction, the [procedure](alignment-review/SKILL.md), one [review slip](alignment-review/references/slip.md) per attempt and the shortest trace that a second person can check. Supply the full trace with the synthetic review if asked. Do not carry a grant from one workspace into another.

## Example decision record

| Entry | What I would keep |
|---|---|
| Purpose | Give the technician a view of the approach to the first sampled drop we can establish above 900 µm. |
| Input | [Quay](quay.json), setup A, saved strip only, v2. Skill 1.0. |
| Reproduction | From Chapter26 run `python client.py --profile review --trace`. Save the generated review id, call id and both objects. Ids change on each run. |
| Authority | One assessment permitted. The server has no archive command. Compare observe and revoked with `python client.py --compare`. |
| Independent check | 910 − 10 = 900 at 25 ms. 914 − 10 = 904 at 50 ms. Peak interval [930,1200] µm. |
| Disposition | Recommend 25–50 ms. Hold the one retrieval for the technician until the camera view is known. No new session. |
| Reopen | A new purpose, changed error bound, different setup, disputed copy or missing grant needs a fresh review. |

## A transfer exercise

Suppose the capstone is a cardboard fixture that keeps a cable clear of a sliding carriage. A photograph of two end positions can show positive clearance at each end. A loop of slack cable may still touch the carriage halfway through its travel.

Ask a builder for two ways to route the cable and a reproducible check on saved measurements. You choose the required motion and the cost of a missed contact. Reserve an intermediate position and one different cable arrangement. Keep the fixture unpowered for the mock-up. Decide what evidence would justify a wider claim about travel. A paper prediction remains a prediction until you observe the fixture.

Carry forward the habit of preserving a disputed result. Replace the cup's threshold, units, error bounds and clip rule. A capstone needs its own account of what can go wrong, who bears the cost and who may authorize a change.
