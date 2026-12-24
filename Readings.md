# Reading with a design in mind

No purchase or registration is needed for the supplied exercises. The chapters and datasets are original teaching examples. Use these readings when two explanations still seem equally plausible. Each entry gives you something to compare against the work on your desk.

## 00 · The Nature of Engineering

- In [Dewey’s Moral Philosophy, section 3](https://plato.stanford.edu/entries/dewey-moral/), follow the discussion of means and ends. Revisit the machinist who chooses a clearance gauge. Make the case that adopting this gauge could change what the shop comes to count as a good inspection.
- [MIT 2.007, Design and Manufacturing I, project milestones](https://ocw.mit.edu/courses/2-007-design-and-manufacturing-i-spring-2009/pages/projects/) moves from a strategy to a critical module and then to integration. Here the first module is a trustworthy measurement. The six studio reviews revisit the same device as the evidence changes.

## 01 · Measurement and Reality

1. **Specify the quantity.** Read [JCGM, International Vocabulary of Metrology, entry 2.3](https://jcgm.bipm.org/vim/en/2.3.html), especially note 3 and the battery example. Compare the voltage available before connecting a meter with the voltage seen by the meter. Then follow the extra inference from volts to an angle on slides 2–4.
2. **Account for the instrument.** [OpenStax, University Physics, Volume 2, §10.4](https://openstax.org/books/university-physics-volume-2/pages/10-4-electrical-measuring-instruments) explains how meter resistance affects the circuit. Draw the meter on the same two terminals as the recorder. Use [§10.5](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits) when you reach the sampling capacitor on slide 28.
3. **Choose the test.** Read the network portion of [MIT 6.002, Lab 1](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/resources/lab1/). Compare the pre-lab calculation and characterization with our two finite loads. We added a third observation so a fitted line can turn out to be wrong.
4. **Interrogate the inference.** [Measurement in Science, §7](https://plato.stanford.edu/entries/measurement-science/) discusses model-based accounts. List the models you would have to trust to turn a number on the display into evidence about contact between a device and a wearer.

## 02 · Calibration and Uncertainty

- [NIST, evaluating Type A components](https://physics.nist.gov/cuu/Uncertainty/typea.html) treats the standard uncertainty of a mean. Count how many independent installations are represented by the twelve readings on page 6.
- [NIST, evaluating Type B components](https://physics.nist.gov/cuu/Uncertainty/typeb.html) motivates a distribution from prior information. Explain what extra belief you introduce when you divide a tolerance by √3. Type A and B name methods of evaluation. Either may contribute to the same result.
- [NIST, combining uncertainty components](https://physics.nist.gov/cuu/Uncertainty/combination.html) includes covariance. Reproduce page 5 twice. First treat the reference error as a common additive term, then assume independent errors on the two days.

## 03 · Signals, Noise and Information

- Steven W. Smith, *The Scientist and Engineer’s Guide to Digital Signal Processing*, chapter 15. Read [Noise Reduction vs. Step Response](https://www.dspguide.com/ch15/2.htm) after predicting the sign change. Read [Frequency Response](https://www.dspguide.com/ch15/3.htm) after drawing the five rotating vectors. The same filter can make a cleaner display and a worse record of a vibration.
- [MIT 6.02, chapter 12, Frequency Response of LTI Systems](https://ocw.mit.edu/courses/6-02-introduction-to-eecs-ii-digital-communication-systems-fall-2012/43ab3e7240ebab8bbdcde3a8601abdac_MIT6_02F12_chap12.pdf) develops the sinusoidal input argument. Derive the response on slides 10–12 for a window of three. Predict the first zero before evaluating a sum.

## 04 · Sampling and Reconstruction

- Alan Oppenheim, MIT, *Signals and Systems*, [Lecture 16 on sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/) and [Lecture 17 on interpolation](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-17-interpolation/). Watch what gets assumed between sample instants. Compare three different answers for 10 ms.
- [Stanford EE261, The Fourier Transform and Its Applications, §5.6](https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf#page=233) develops band-limited interpolation. Work out why the two nearest weights alone cannot amount to complete sinc reconstruction.
- [Michigan Control Tutorials, frequency-response identification of an RC circuit](https://ctms.engin.umich.edu/CTMS/?aux=Activities_RCcircuitB) gives a physical experiment to compare against the ideal first-order filter on slides 19–21. Identify which sampling and component assumptions you would need before transferring that result to our recorder.
- [Analog Devices, input filtering](https://www.analog.com/en/resources/faqs/faq_antialiasing_filter.html) puts the filter before conversion. Trace the fate of a 42 Hz component at 50 samples per second with and without that filter.

## Books and standards for the later studios

These are starting points for planned chapters. The exercises for those chapters have yet to be released.

- **II · Purpose and design.** Revisit the MIT 2.007 milestones with two competing design briefs. Build a separate case for each user's priorities.
- **III · Modeling.** [Russ Tedrake, Underactuated Robotics, System Identification](https://underactuated.mit.edu/sysid.html). Choose an experiment that informs the dynamics you care about and hold a second trial out for evaluation.
- **IV · Control.** [Kevin Lynch and Frank Park, Modern Robotics, §11.1](https://modernrobotics.northwestern.edu/nu-gm-book-resource/11-1-control-system-overview/). Compare motion, force and impedance objectives before selecting an interface for assistance.
- **V · Failure and responsibility.** Compare [NASA, verification](https://www.nasa.gov/reference/5-3-product-verification/) with [validation](https://www.nasa.gov/reference/5-4-product-validation/). Write two different tests for the same requirement.
- **VI · Independent creation.** Use the [MCP tools specification](https://modelcontextprotocol.io/specification/latest/server/tools) and the [Agent Skills specification](https://agentskills.io/specification) to separate a repeatable review procedure from the permissions a tool actually receives. Check current versions when implementing.

[Course index](README.md)
