# 26 · Skills, MCP and Reusable Engineering Workflows

[Week 13](../SO101/Study.md#week-13) · [Review 6](../SO101/Reviews.md#review-6) · [Station log](../SO101/Handoff.md)

Turn that observation into a small edit to the review tool. Test what it says when the witness is missing.

**Semester reading** · [33–39](Workflow.pdf#page=33)

<details>
<summary>Optional practice with an assistant</summary>

**Permission for one record · [Slides 33–41](Workflow.pdf#page=33) · [Lab page 6](Lab.pdf#page=6)** · Pause at 39

Give the assistant a pair of released observations from the [scene exercise](../SO101/cases.json). Compare a withheld and a granted inline review. Challenge a request for a port or a movement command.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

<details>
<summary>Optional motor board studio</summary>

**A fabrication handoff · [Slides 42–45](Workflow.pdf#page=42) · [Board worksheet 3](../MotorBoard/Lab.pdf#page=3)**

Pause at 43. Run the [placement review](../MotorBoard/Release/README.md) on a fictitious assembly. Transfer the method to the [motor driver](../MotorBoard/README.md). Give the assistant a frozen set of files and keep the manufacturer's orientation drawing private for the independent check. Reconcile the part, preview and fitted board as three different records.

</details>

## Optional full chapter

The morning shift left a five-frame record of a cup beside a shelf. The technician has moved to another desk. Her assistant can still read the instructions. The button that used to fetch a clip is gone.

You will repeat the review in three settings, trace one real local tool call and decide what the technician should do with her last retrieval. By the end, you should be able to move a procedure to another workspace and say precisely which guarantees made the trip.

Start with [Workflow.pdf](Workflow.pdf) and [Lab.pdf](Lab.pdf). Keep [the skill](alignment-review/SKILL.md) and a copy of [the review slip](alignment-review/references/slip.md) beside you. All measurements are synthetic. No purchase, account, model, device, participant or installation of a skill is required.

## Two sittings

| Time | Work | Evidence to keep |
|---|---|---|
| 20 min | Slides 1–5 and lab page 1. Pause at slide 2. | A pair of frames and a claim you can defend |
| 25 min | Slides 6–14 and page 2. Predict before slides 7 and 13. | Two captions and a table of grants |
| 35 min | Slides 15–24 and page 3. Try question 10 before slide 21. | One exchange and an objection to a convincing reply |
| 35 min | Slides 25–30, [the builder's brief](Brief.md) and page 4 | A price for reuse and a signed private test |
| 25 min | Open [Trial.pdf](Trial.pdf) after signing. Complete page 5. | Eight dispositions and a note to the technician |
| 20 min | Slides 31–32 and [the worked review](Review.md) | Score out of 40 and [a capstone handoff](Handoff.md) |

## At the desk

The paper route uses the trace on lab page 3. For the software route keep Chapter24, Chapter25 and Chapter26 side by side. Open a terminal in Chapter26. Use Python 3.9 or later and its standard library. Read [quay.json](quay.json) before sending it. With no flags the client inspects the catalog and holds the assessment.

~~~text
python client.py
python client.py --compare
python client.py --profile review --trace
python checks.py
~~~

The comparison runs observe, review and revoked on the same row. Only review sends the measurements to the child. The full trace prints a JSON record per profile, including a copy of the input retained by the host. Look inside each event's request to see what actually crossed the pipe. A trace can disclose data even for a held call. Use synthetic examples only.

Make a copy of the public argument object as my-row.json. Change the 910 to 911, predict the new citation, then run the following command.

~~~text
python client.py --profile review --file my-row.json
~~~

Next try v3 and then remove the version field entirely. Keep each outcome on its own slip. Restore the original before trying your private case.

## What actually runs

- Follow [SKILL.md](alignment-review/SKILL.md) yourself, or give [the brief](Brief.md) to a builder. The deterministic [host and client](client.py) demonstrate the policy decisions. They do not load an assistant, interpret the skill or configure your applications.
- The client starts [one local server](server.py) on private standard I/O for each profile. It sends discovery and listing requests, then at most one call. The server adapts [the existing function](../Chapter25/tool.py) and [schemas](../Chapter25/descriptor.json). The host reuses [the independent reviewer](../Chapter25/review.py). No retrieval operation exists.
- This teaching pair targets MCP 2026-07-28 only. It uses one outstanding request, one catalog page, 64 KiB lines, a five-second reply wait and a limit of twelve assessment attempts per second per server process. It omits legacy initialization, remote transport, subscriptions and automatic retries. The profiles model host policy inside this program. They provide no operating-system isolation. No claim of general client compatibility follows from the local tests.
- [Public checks](checks.py) mix real subprocess exchanges with injected failures. The late reply is a replay. The program opens a fresh pipe for each live review. A learner's private case stays outside these tests.

## Photographs and sources

All three are reduced-resolution Wikimedia Commons previews, scaled to fit without cropping. The licenses below apply to the respective photographs.

- Slide 1 · Steve Jurvetson, [Apollo 17 Lunar Surface Checklist](https://commons.wikimedia.org/wiki/File:Apollo_17_Lunar_Surface_Checklist_(4705455692).jpg), June 1, 2010. [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) for the photograph, as recorded in the Commons Flickr review. [Preview](checklist.jpg). The underlying checklist is a NASA document.
- Slide 6 · Wongm, [Staff exchange, Victoria, Australia](https://commons.wikimedia.org/wiki/File:Staff-exchange-victoria-australia.jpg), South Geelong, August 25, 2005. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Preview](key.jpg). Read the file description after writing your first caption.
- Slide 12 · Niagara, [Harris Switch Tower interlocking](https://commons.wikimedia.org/wiki/File:Harris_Switch_Tower_interlocking.jpg), Harrisburg, Pennsylvania, October 15, 2011. [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). [Preview](tower.jpg). The restored machine is connected to a museum simulator.

[Reading guide](../Readings.md#26--skills-mcp-and-reusable-engineering-workflows) · [Chapter 25](../Chapter25/README.md) · [Chapter 27](../Chapter27/README.md) · [Lecture source](Workflow.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
