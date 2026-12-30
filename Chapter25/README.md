# 25 · Designing AI Engineering Tools

[Week 13](../SO101/Study.md#week-13) · [Review 6](../SO101/Reviews.md#review-6) · [Station log](../SO101/Handoff.md)

Trace one decision back to a specific region of the image. Change just enough pixels to reverse the vote.

**Semester reading** · [4](Tools.pdf#page=4) · [38–41](Tools.pdf#page=38)

<details>
<summary>Optional practice with an assistant</summary>

**Nine windows in a photograph · [Slides 35–43](Tools.pdf#page=35) · [Lab page 6](Lab.pdf#page=6)** · Pause at 41

Request a read-only comparison of the before and after frames. Manually check one region. Change the light or camera registration and retain the first disagreement.

[Review procedure](../SO101/pick-review/SKILL.md)

</details>

## Optional full chapter

The assistant has found a frame where the cup was certainly too low. The arithmetic checks out. If the technician spends her only retrieval on that frame, she loses the view she asked for.

Build a tool that can assess one row. Then stand on the other side of the call and try to discredit its evidence. By the end you should be able to explain why some replies deserve rejection even with a correct label, and why a different reply from the reference program might deserve full credit.

Start with [Tools.pdf](Tools.pdf) and [Lab.pdf](Lab.pdf). The case is synthetic. No purchase, cloud service, account, live model, hardware or participant is needed. A pencil covers the paper route. A browser covers the timing experiment. For a real local function call use Python 3.9 or later, with only its standard library. Keep Chapter24 beside this folder.

## Two sittings

| Time | Work | Keep |
|---|---|---|
| 20 min | Slides 1–8 and lab page 1. Pause at slide 3. | Two candidate clips and a drawing of who may act |
| 30 min | Slides 9–14 and page 2 | A shape check, four boundaries and your own peak calculation |
| 35 min | Slides 15–19 and page 3. Try question 8 before slide 16. | A short witness check and the result of one call |
| 35 min | Slides 20–28 and page 4. Try [the timing experiment](Bench.html). | A late delivery, a test with a history and a signed challenge |
| 25 min | [Trial.pdf](Trial.pdf) and page 5 | Your decisions for eight deliveries |
| 20 min | Slides 29–34 and [the worked review](Review.md) | Score out of 40, amendment and [handoff](Handoff.md) |

**Stop after slide 28.** Sign page 4 before opening the trial, the reserved JSON, the worked review or the regression checks. For an assisted build give the builder [Brief.md](Brief.md), [descriptor.json](descriptor.json) and [request.json](request.json). Keep your own case and the checker to yourself. You can use the supplied implementation as the builder's reply.

## Make a real call

Open a terminal inside Chapter25. In PowerShell the first command starts a new process, passes it one request and checks the result. The second checks the ten saved practice pairings.

~~~powershell
Get-Content -Raw request.json | python review.py --live
python review.py
~~~

On macOS or Linux use the following commands.

~~~sh
python3 review.py --live < request.json
python3 review.py
~~~

The demonstration request reproduces P1's input. The fresh local implementation may disagree with the saved candidate. When keeping a real log, give each new dispatch a unique id. The wrapper does not maintain an id registry.

- [tool.py](tool.py) exposes `assess_alignment(row, version)` and a one-call JSON wrapper. The fixed dependency is [Chapter 24's calculation](../Chapter24/assess.py). To see the unreviewed delivery, substitute `tool.py` for `review.py --live` in the command above.
- [review.py](review.py) checks request admission, identity, shape and meaning. It has its own arithmetic. The default live deadline is five seconds. A timeout supplies no answer. This local program does not install an MCP server.
- [starter.py](starter.py) deliberately leaves one function for you. Edit a copy in this folder. Run it with Python, add an unfamiliar case and save a failing example. The five lines on slide 16 can help after your first attempt.
- [practice.json](practice.json) contains fabricated request and reply pairs, including defects. Pass a single pair on standard input to `python review.py --pair`. In replay only, a null reply marks no delivery. After signing and grading the paper trial, run `python review.py --reveal` to inspect [the reserved pairs](challenge.json).

## Try a late reply

Extract the folder and open [Bench.html](Bench.html) locally. Leave A's id intact for the first prediction. Then label its delivery B and change just one reading. Finally move B's arrival from 95 to 96. Keep the two clocks separate. One describes camera frames. The other describes the arrival of messages.

The browser simulates two overlapping histories. The Python live command is synchronous. The browser exercise keeps its predictions in the current tab until you save them. Copy a displayed pair into your own text file to challenge the Python reviewer. The exercise cannot prove the origin of a relabelled reply when its numbers still fit.

## Photographs and sources

- Slide 1 · [Circuit card assembly examination, UPS Flight 2976](https://commons.wikimedia.org/wiki/File:Circuit_card_assembly_examination_UPS_Flight_2976.jpg), National Transportation Safety Board, November 6, 2025, public domain in the US. [Preview](exam.png) reproduced in PNG. The specialist is examining a recovered recorder assembly. The exercise concerns a fictional archive.
- Slide 7 · [Tableau Forensic USB 3.0 Bridge](https://commons.wikimedia.org/wiki/File:Tableau_Forensic_USB_3.0_Bridge_-_Hard_Drive_Write_Blocker_%2831866290746%29.jpg), Tony Webster, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/). [Preview](bridge.jpg). Follow the cable past the write-block indicator.
- Slide 21 · [Mars Polar Lander before encapsulation](https://commons.wikimedia.org/wiki/File:Mars_Polar_Lander_undergoes_testing.jpg), NASA, KSC-98PC-1610, October 29, 1998, public domain in the US. [Preview](lander.jpg). The picture shows the vehicle. The [reading guide](../Readings.md#25--designing-ai-engineering-tools) points to the evidence behind the investigation.

All three photographs are reduced-resolution copies from Wikimedia Commons.

[Chapter 24](../Chapter24/README.md) · [Chapter 26](../Chapter26/README.md) · [Lecture source](Tools.tex) · [Lab source](Lab.tex) · [Trial source](Trial.tex) · [Course map](../README.md)
