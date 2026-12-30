# How builders found the mistake

Read one build log before asking an assistant for a change. At the first promising screenshot, pause. Write down the next thing you would need to see. Compare your answer with the builder's next inspection. These eight records cover different kinds of evidence. Only the first four describe using AI. The exercises and dimensions in this course are our own.

## A smaller first board · GoFly

The [first video](https://www.youtube.com/watch?v=NTTStsE3I_c) stops at a design. In the [follow-up on Bilibili](https://www.bilibili.com/video/BV1WmJ26xEDW) and [YouTube](https://www.youtube.com/watch?v=WnHJds5KSQA), GoFly reports narrowing the features, using Codex for design, Claude for review and JLC for fabrication and assembly. The first boot, USB connection and sensor response were observable. Flight performance was still untested.

**Steal the scope decision.** On the motor bench leave the processor on its removable board. For the first review, trace the pull-down and the physical release with all power disconnected. List what you learned and what you would still have to observe to claim a stop. Two assistants reading the same wrong pin table can agree completely.

## A correct footprint with a backwards part · Andreas Belitz

[Belitz's account](https://blog.belitz.se/posts/pcb-design-then-and-now) describes using code and KiCad checks to iterate a PCB. The assembly preview exposed a 90° error on a status LED. A replacement LED also had a different pinout. These are two independent problems. Rotating a component can fix one and leave the other intact. The account describes a design and order, with no returned-board result assumed here.

**Try a different failure.** Run [the placement exercise](Release/README.md). A 180° change leaves a placement count unchanged. Next, change both copies of the polarity map to the same wrong value. The checker's agreement survives. A package drawing and an assembly image now carry information the tables lack.

## The missing half of the connector · Slowbeam

The author of [a first AI-assisted PCBA](https://slowbeam.dev/en/computer-science/first-pcb-prototype-with-ai) reports that the main function worked. The board was large, the connector positions awkward and the mating cable still unresolved. An assembled board can arrive long before a usable interface.

**Try a procurement test.** Pick J2 and J5. For each, find the board header, mating housing, crimp contact and lead. Draw both viewing directions. Record who has the tooling. Reject a cheap stock substitution if the other half of the connector is unknown.

## The underside photo · Dominic Böttger

In [Böttger's OpenSCAD record](https://dominic-boettger.com/blog/3d-printed-case-with-claude-code-openscad/) a plausible first model used invented dimensions. Even with the component drawing in hand, bottom-entry wiring and pins collided with proposed supports. Photos from the builder corrected the assumptions. Seven model revisions cost three physical prints.

**Try a disclosure experiment.** Supply the component outline first. Withhold the underside view until the assistant names the support surfaces. Then give it the second view. In [the two-configuration study](Fit/fit.md), change only the wall or only the rail first and predict which collision survives. Print just the critical section if you have access.

## The pen that might move · Hadrien Cornier

Cornier explored [five SO-101 pen holders](https://hadrien-cornier.github.io/robotics/so101-pen-holder/). The [released files and build status](https://github.com/Hadrien-Cornier/so101-pen-holder) distinguish fitting a printed sleeve from measuring the tip's play. A gripper accessory can draw an error of its own into an arm experiment.

**Use the same distinction on the tray.** On the isolated fixture, record a fixed mark before and after five reseatings. Repeat the reading without moving the fixture. Keep camera drift and reseating scatter in different columns. No pen attachment or arm modification is needed.

## Which labor did the board eliminate? · University of Tartu

The [Robotont 3 paper](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2024.1406645/full) describes SOLIDWORKS and STEP mechanical files, a KiCad board, JLCPCB surface assembly and local installation of through-hole parts. The team reports saving roughly an hour of wiring labor per robot compared with its previous designs. The [replication package](https://github.com/robotont/robotont-frobt-2024-replication-package) ties subsystems to versions.

**Do the arithmetic for one rig.** Suppose reviewing a board takes 180 minutes and saves 12 minutes per installation. Fifteen installations recover the review time. One installation does not. Materials, repair effort and student learning are still outside that arithmetic. Replace the example with your own isolated service trial. Do not transfer Robotont's saving to the SO-101.

## A tester that bends the board · Adafruit

The [Homefruit FeatherWing tester](https://learn.adafruit.com/homefruit-featherwing-tester?view=all) uses spring contacts and a clamp. Its instructions include checking the contacts themselves and dealing with bowing under the clamp. A bad test fixture can create its own intermittent failure.

**Give the probe a drawing.** Print the R0 front view at true scale from KiCad. Mark the approach to each pad with the plug bodies present. Identify where the support would go under a spring pin. Have a second person try the paper setup. For a single board, accessible hand probes may cost less than a fixture.

## The same sketch in two print orientations · Formlabs

The manufacturer's [snap-fit design guide](https://formlabs.com/blog/designing-3d-printed-snap-fit-enclosures/) connects allowable strain, geometry, material and print direction. Its guidance about layer direction matters even when both solid models are identical. Treat process guidance from a supplier as a starting hypothesis for your printer.

**Return to Chapter 07.** Mark the bending direction and layer planes on a proposed cable clip. Ask for two orientations and the failure surface predicted for each. If the clip is worth building, use two small coupons with the same dimensions and record the first loss of retention. Keep printed clips away from the guard and stop hardware.

## Which tools earn a place?

| Job | Starting point | What to keep |
|---|---|---|
| Repeat a board check | KiCad 10 project and [local CLI](https://docs.kicad.org/10.0/en/cli/cli.html) | Netlist, version, rule set, first failed report and corrected copy |
| Compare an AI editing route | An isolated copy and a documented, limited interface. The [KiCad IPC notes](https://dev-docs.kicad.org/en/apis-and-binding/ipc-api/for-addon-developers/) spell out version and editor limits. A [community EasyEDA Pro agent](https://github.com/zhoushoujianwork/easyeda-agent) advertises CLI, skill and MCP entry points. | On a disposable example, ask for one connector move. Diff pins, dimensions, pads and copper. Check what the tool could access. The community integration has not been installed or validated for this course. |
| Compare housings | SOLIDWORKS configurations for mates and interference, OpenSCAD parameters for the small reproducible coupon | Source geometry, drawing, physical datum, underside photo and gauge measurement |
| Decide on manufacture | A local file review, followed only with permission by a supplier preview | The component drawing beside each preview, including substitutes, cost, release owner and reason for a hold |

Start with the [review skill](board-review/SKILL.md). Granting an assistant direct editor control only pays off if it saves more work than checking the edit. Time one small revision both ways.

[Studio](README.md) · [References for the full course](../Readings.md)
