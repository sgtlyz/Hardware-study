# Hardware Systems · Chapter 01
## Measuring a joint angle

The hinge turns the shaft of a rotary potentiometer. Inside, a small sliding contact called the *wiper* moves along a resistive strip. Its position sets the voltage that the recorder uses to calculate the angle.

At 90°, a meter reads 1.65 V. Connecting the recorder brings that voltage down to 1.32 V even though the shaft stays still. This chapter shows how to calculate the change.

Compare the opened sensor on slide 4 with the circuit drawing on slide 5. On slide 17, follow the wire from the wiper to the board.

### Study sequence

Set aside about four hours for the core work. You need algebra, a little calculus, paper and a pencil. The numerical checks use the Python standard library. The optional physical extension needs a supervised teaching bench.

| Time | Work | Evidence to keep |
|---|---|---|
| 10 min | Open [Measurement.pdf](Measurement.pdf) and stop on slide 3. | Pick a resistor. Sketch what happens at both extreme loads. |
| 50 min | Work through slides 4–17. Cover the right half of slide 12 and solve for the operating point. | A port drawing, a derivation from charge conservation and a revised choice. |
| 55 min | Read slides 18–21 and [Lab.pdf](Lab.pdf), page 1. Use [Lab.ipynb](Lab.ipynb) after your hand calculation. | An interval for the third reading, committed before opening the CSV. |
| 25 min | Compare the two boxes. Write a one-page decision memo. | Signed residuals, competing explanations and one discriminating observation. |
| 80 min | Finish the lecture. Solve the four problems on page 3 of the lab sheet. | An inverse, a constrained optimum, a tolerance guarantee and a mechanical comparison. |
| 20 min | Respond to the bench note on slide 26, then open [Solutions.pdf](Solutions.pdf). | Mark the first assumption or equation that failed in each incorrect solution. |

**Optional bench extension** · Lab page 2. Allow another 45–60 minutes. Label synthetic observations and real measurements separately. The simulated meter specification does not apply to your hardware.

### How to judge your work

The lab carries 40 points and the problems carry 60. The answer key includes a scoring guide. Before moving on, check whether you can explain why two perfect calibration curves can conceal different behavior under load, why the third reading matters and why one favorable angle cannot certify a design.

### Course references

- [UC Berkeley EECS 16A, Note 12](https://www-inst.eecs.berkeley.edu/~ee16a/sp20/lecture/Note12.pdf) develops a resistive touchscreen from its physical structure. Here the unknown is a rotary position. The recorder changes the circuit.
- [MIT 6.002, Lab 1](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/resources/lab1/) separates pre-lab reasoning, port characterization and post-lab analysis. Here two finite loads identify the port and a third tests the prediction.
- [Michigan ROB 311](https://bulletin.engin.umich.edu/courses/robotics-courses/) connects mechanical design, sensing, fabrication and control. Our bench hinge is a smaller system for practicing interface decisions.

These public materials informed the chapter design. The exercises, simulated devices and scoring guide were created for independent study. No institutional affiliation or course equivalency is implied.

### Files and reproducibility

Extract the entire folder before opening the notebook. Keep trial3.csv beside it. Use any existing Python 3 notebook environment. The reveal cell waits for a prediction and a hypothesis. You can also do the whole lab on paper and open the CSV manually.

The three PDFs have matching LaTeX sources. With a current TeX distribution and Beamer, TikZ, Latin Modern, booktabs and hyperref available, compile each source twice with XeLaTeX. No TeX installation is needed for reading.

**Question for Chapter 02** · If a recorder draws almost no current after it settles, why can it still report the wrong voltage during sampling?

## Photograph credits

- Slide 1, rotary.jpg — [SparkFun Electronics, Rotary Potentiometer COM-09939](https://www.sparkfun.com/rotary-potentiometer-10k-ohm-linear.html). [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/).
- Slide 4, contact.jpg — [Junkyardsparkle, Single-turn potentiometer with internals exposed, oblique view](https://commons.wikimedia.org/wiki/File:Single-turn_potentiometer_with_internals_exposed,_oblique_view.jpg). [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). The two labels are editable TikZ overlays. The photograph shows another example of the same mechanism.
- Slide 17, redboard.jpg — [SparkFun Electronics, Activity Guide for SparkFun Tinker Kit, Circuit 2](https://learn.sparkfun.com/tutorials/activity-guide-for-sparkfun-tinker-kit/circuit-2-potentiometer). [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The blue wire runs from the wiper to A0 on this 5 V breadboard circuit.

The photographs are reproduced at presentation resolution. [SparkFun's image use announcement](https://news.sparkfun.com/735) covers attribution and reuse. The 3.30 V hinge circuit and the two unknown devices are examples for calculation. No measurements are inferred from the photos. Keep all three JPG files in the same folder as Measurement.tex when compiling.
