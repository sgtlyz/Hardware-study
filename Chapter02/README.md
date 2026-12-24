# How long should the recorder listen?

A fixed hinge reads 85.52° after one input and 94.48° after another. The technician offers to adjust the zero. Would you let them?

## Try it before looking at the circuit

Download [Bench.html](Bench.html) and open it in a browser. It works offline. Choose **Swap channels**, then change Ground to Supply. Can you make the sign flip without moving the hinge? Now move each time slider separately. Write down which one changes the voltage.

Try **Beat the clock**. Aim for the shortest acquisition that keeps *both* starting rails within 0.25° at the midpoint. If you get stuck, read slide 15. The 12-bit design later in the lecture has a different error allowance.

## One way through the chapter

| Time | Stop here | What to try |
|---|---|---|
| 10 min | [Bench.html](Bench.html) | Explain the sign flip to a labmate in one sentence. |
| 45 min | [Settling.pdf](Settling.pdf), slides 1–14 | Derive the charging curve from the current. Check its initial slope and final voltage. |
| 35 min | Slides 15–21 | Choose a time for the angle target, then for the half-LSB target. Why do they differ? |
| 60 min | [Lab.pdf](Lab.pdf), pages 1–2 | Decide which recorder gets more time. Save your prediction before opening the second CSV. |
| 80 min | Slides 22–25 and lab page 3 | Solve the four design problems. If you have only one more hour, save Problems 2 and 4 for another sitting. |
| 20 min | [Solutions.pdf](Solutions.pdf) | Recheck one decision after changing a physical assumption. |

## Doing the lab on paper

The numbers on page 1 also appear in [fit.csv](fit.csv). Fit them first. After you have written down a prediction, open [validation.csv](validation.csv). The experiment uses synthetic readings. The two recorders in the lab are different from the example in the slides.

If you prefer Python, keep both CSVs beside [Lab.ipynb](Lab.ipynb). A Python 3 notebook environment is enough. Fill in your own predictions and reason in step 2 to reveal the test results. The 40 lab points and 60 problem points are for self-assessment.

## Take a closer look

- [MIT 6.002, Lecture 12](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/resources/lecture-12/) develops capacitors and first-order systems. Compare the initial conditions with the two histories in this experiment.
- [Microchip, ADC Acquisition Requirements, §43.3](https://onlinedocs.microchip.com/oxy/GUID-BA964748-63AC-4D4B-AD5F-E96EAA995DF8-en-US-22/GUID-27235A57-0619-428A-86DB-257BEE32FC2F.html) shows why a real converter needs more than an ideal RC calculation. Find the note about charge left after a conversion.

## Sources

Compile each TeX file twice with XeLaTeX and a current installation containing Beamer, TikZ, Latin Modern, booktabs, geometry and hyperref. Keep the photos beside Settling.tex. The PDFs are ready to read.

- Cover · [SparkFun Electronics, Tinker Kit Circuit 2](https://learn.sparkfun.com/tutorials/activity-guide-for-sparkfun-tinker-kit/circuit-2-potentiometer), [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The same board appears in Chapter 1. The component values in the calculation describe a teaching model.
- Slide 5 · [Evan-Amos, Electronic Component Ceramic Capacitor](https://commons.wikimedia.org/wiki/File:Electronic-Component-Ceramic-Capacitor.jpg), public domain. The discrete capacitor is a visible example of a part that can also be built into a chip.
