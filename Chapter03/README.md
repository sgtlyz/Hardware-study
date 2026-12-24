# Sampling, aliasing and noise

A strobe light fired 25 times a second as a ball bounced across the frame. Each image of the ball marks another 40 milliseconds. Near the top of a bounce those images nearly overlap.

![A bouncing ball photographed at equal time intervals](strobe.jpg)

[MichaelMaggs, edited by Richard Bartz](https://commons.wikimedia.org/wiki/File:Bouncing_ball_strobe_edit.jpg) · [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The published edit is shown at reduced resolution.

The recorder does something similar with the hinge. Last chapter we gave the electronics time to settle before each reading. Here we’ll see how much motion can slip between two readings, even when every number is accurate.

## Six samples

Download [Sampling.html](Sampling.html) and open it in a browser. It works offline. The six marks come from the end of Chapter 2. At first the circles and diamonds sit on top of each other.

1. Turn on **Show continuous motion**. Follow the two paths between the first two dots.
2. Leave the rate at 50 Hz and set the starting phase to 30°. Then reverse the phase of the 42 Hz motion. Slide 9 explains the change.
3. Choose **Change the clock**. At 60 samples per second, select sample 3 and compare the predictions at 50 ms.

The first two experiments show ideal motions. Save **Read the timestamps** for the lab if you’d like to make your prediction before inspecting the data.

## Study guide

| Time | Material | Work to keep |
|---|---|---|
| 15 min | [Virtual lab](Sampling.html) and [lecture](Sampling.pdf), slides 1–6 | A sketch of two paths through the same six readings |
| 40 min | Slides 7–14 | A proof of the frequency and phase relationships, plus one frequency the two clocks still can’t rule out |
| 35 min | Slides 15–18 | An error bound for a late sample and a calculation for a two-point average |
| 40 min | Slides 19–23 | A passband and stopband check for an RC filter |
| 60 min | Slides 24–26 and [Lab.pdf](Lab.pdf), pages 1–2 | A prediction for a new run and a decision using the original time column |
| 75 min | Lab page 3, then [Solutions.pdf](Solutions.pdf) | Four problems and a revised measurement plan |

## Lab files

Use [Run A](run_A.csv) first. Choose one sample and predict both angles before opening [Run B](run_B.csv). Compare the planned and actual times in [Run C](run_C.csv). The data are synthetic. You do not need any hardware.

The [notebook](Lab.ipynb) uses only the Python standard library in a Python 3 notebook environment. Keep the three CSVs in the same directory. Run the cells in order and enter your predicted angles in step 2. On paper, use the rows printed in the lab and look up your selected row in Run B. Each file includes both endpoints of the nominal schedule.

The notebook and the virtual lab report signed errors in degrees. A positive error means the recorded angle was higher than the prediction.

## Further reading

- [MIT Signals and Systems, Lecture 16](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/) develops sampling and reconstruction in the frequency domain. Compare that argument with the rotating pointer on slide 7.
- [Analog Devices on input filtering](https://www.analog.com/en/resources/faqs/FAQ_antialiasing_filter.html) discusses what happens to out-of-band signals before conversion. Relate it to the order of the operations in Problem 4.

## Reproducing the chapter

The PDF files are ready to read. To rebuild them, run XeLaTeX twice on each TeX file with a current installation containing Beamer, Latin Modern, TikZ, booktabs, geometry and hyperref. Keep the photograph beside the lecture source. From the repository root, run `python tools/check_course.py` to check links, data, residuals and filter calculations.
