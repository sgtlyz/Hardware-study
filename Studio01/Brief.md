# A brief for an AI collaborator

Write your own brief first. The example below comes from a designer who has to decide which changes deserve another afternoon in the shop. A machinist inspecting finished assemblies could give quite different instructions.

## First exchange

> I’m choosing which changes to a tabletop hinge deserve a second look. We changed a mechanical stop and refitted the angle sensors on the same day. The display went from 73° to 77°. I can afford another inspection. I can’t afford to tell the shop the redesign worked if the difference came from the mounting.
>
> Talk me through two plausible accounts of those readings. Tell me what evidence would separate them. Compare a simple way to check clearance with a way of estimating how much farther the hinge opens. I’d like to know what each would leave us unable to see, who would have to do the extra work and why we might regret that choice later.
>
> Come back with your understanding of the decision and a sketch of each proposal. Leave the choice to me.

Look for a change in the task as the assistant restates it. A proposal to improve average accuracy sounds reasonable. Ask how it will distinguish the two accounts of Tuesday’s reading.

## Before you ask for code

Choose one prediction to make yourself. If the proposed design uses a reference block, use the model on page 3 to say what it should cancel. Then put the question back to the assistant.

> Walk me through the correction on one installation. Point out where you assume the mounting error behaves the same at two angles. Pick a case that breaks that assumption and explain what I would see. Tell me which measurements you used to fit the model. I’ll choose a separate check.

For the motion log on page 6, keep the first negative sample in view. Ask for the earliest instant at which the assistant can distinguish a spike from a sustained reversal using only the observations available so far.

## Once you have chosen a design

> Build a small offline replay of the inspection list. Use synthetic examples and keep them separate from any real measurements. Let me enter two endpoint readings, compare them with checks made at a fixed block and try a different threshold. Keep every reading visible. When a check your method relies on is missing, mark the case for a repeat.
>
> Return the program, an example I can rerun and one case where your rule gives the wrong advice. Show me exactly what the technician sees and what the report writer can reconstruct. Put your assumptions next to the result. I’ll decide what, if anything, to claim about the redesign.

Test the result with a trial you designed independently. Give the assistant the surprising result and ask it to explain whether the evidence, the model or your original request needs to change. Keep a copy of the first answer.

## Carry this to another project

A useful brief can be four sentences long.

> I’m helping ___ decide whether to ___. Someone else will bear the cost if ___. I’m willing to give up ___ to protect ___. Show me ___ before I authorize ___.

The strongest line often names a conflict. For a wearable prototype, “I want the wearer to be able to interrupt assistance even if it spoils the smoothness of the recorded motion” gives a design team a reason to revisit both the interface and its score. It leaves open how to implement that choice and how to find out whether it works.

## If the work recurs

A reusable skill could ask for the decision, elicit a rival explanation, compare two designs, run an agreed test and keep conflicting evidence in the report. Leave the acceptable tradeoff in the current brief. Yesterday’s preference for avoiding false alarms may be wrong for tomorrow’s user.

A proposed read-only MCP tool, `read_trial(run_id)`, could return the original endpoints, block observations, units, timestamps and installation IDs, with an explicit reason for each missing value. A separate reviewer would hold the reference changes. The tool would have no command for moving the fixture or approving reports. This is a sketch of the boundary. The local replay uses a small embedded table and has no connection to a server.
