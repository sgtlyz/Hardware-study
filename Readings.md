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

[Lecture slides](Chapter02/CalibrationSlides.pdf) · [Case sheet](Chapter02/Calibration.pdf). Try the shop decision before reading its mathematical explanation.

- **Slides 7–13.** [JCGM, International Vocabulary of Metrology, entry 2.39](https://jcgm.bipm.org/vim/en/2.39.html) distinguishes calibration from adjustment and verification. Describe the technician's zero setting, the relation inferred from the two blocks and the use of a separate test angle.
- **Slides 14–18.** The [NIST/SEMATECH Engineering Statistics Handbook, §2.3.6.5](https://itl.nist.gov/div898/handbook/mpc/section3/mpc365.htm) recommends plotting the difference between the response and the reference when the units agree. Draw the errors from slide 16 on their own axes. Now add the two hypothetical readings at 70°.
- **Slides 19–22.** [NIST, Type B evaluation](https://physics.nist.gov/cuu/Uncertainty/typeb.html) uses information beyond repeat trials. Justify the division by √3 on case sheet page 5, then give a different distribution that respects the same limits.
- **Slides 23–26.** [MIT 18.05, Reading 7b, Covariance and Correlation](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/mit18_05_s22_class07-prep-b.pdf) and [NIST, combining uncertainty components](https://physics.nist.gov/cuu/Uncertainty/combination.html) give two views of the cross term. Reproduce the two calculations on page 5 of the case. Return to the sensitivity coefficients on slide 14 and let the first and second block readings share a common shift.
- **Slides 27–32.** Read [NIST, Type A evaluation](https://physics.nist.gov/cuu/Uncertainty/typea.html) with the [two-level nested design](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc432.htm). Replace days in that example with installations. Decide which average the twelve readings on page 6 estimate. Use [NIST, expanded uncertainty](https://physics.nist.gov/cuu/Uncertainty/coverage.html) to assess a proposed 95% claim.
- **Slide 33.** In [NIST, randomized block designs](https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm), a block groups similar trials. Here each installation is a statistical block. The metal angle block serves a different purpose. Explain what each one controls.

## 03 · Signals, Noise and Information

- Steven W. Smith, *The Scientist and Engineer’s Guide to Digital Signal Processing*, chapter 15. Read [Noise Reduction vs. Step Response](https://www.dspguide.com/ch15/2.htm) after predicting the sign change. Read [Frequency Response](https://www.dspguide.com/ch15/3.htm) after drawing the five rotating vectors. The same filter can make a cleaner display and a worse record of a vibration.
- [MIT 6.02, chapter 12, Frequency Response of LTI Systems](https://ocw.mit.edu/courses/6-02-introduction-to-eecs-ii-digital-communication-systems-fall-2012/43ab3e7240ebab8bbdcde3a8601abdac_MIT6_02F12_chap12.pdf) develops the sinusoidal input argument. Derive the response on slides 10–12 for a window of three. Predict the first zero before evaluating a sum.

## 04 · Sampling and Reconstruction

- Alan Oppenheim, MIT, *Signals and Systems*, [Lecture 16 on sampling](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-16-sampling/) and [Lecture 17 on interpolation](https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/resources/lecture-17-interpolation/). Watch what gets assumed between sample instants. Compare three different answers for 10 ms.
- [Stanford EE261, The Fourier Transform and Its Applications, §5.6](https://see.stanford.edu/materials/lsoftaee261/book-fall-07.pdf#page=233) develops band-limited interpolation. Work out why the two nearest weights alone cannot amount to complete sinc reconstruction.
- [Michigan Control Tutorials, frequency-response identification of an RC circuit](https://ctms.engin.umich.edu/CTMS/?aux=Activities_RCcircuitB) gives a physical experiment to compare against the ideal first-order filter on slides 19–21. Identify which sampling and component assumptions you would need before transferring that result to our recorder.
- [Analog Devices, input filtering](https://www.analog.com/en/resources/faqs/faq_antialiasing_filter.html) puts the filter before conversion. Trace the fate of a 42 Hz component at 50 samples per second with and without that filter.

## 05 · Needs and Specifications

[Lecture slides](Chapter05/Needs.pdf) · [Case and lab](Chapter05/Lab.pdf). Keep Mara’s first request beside the revision you make after slide 24.

- **Slides 1–5.** [MIT 6.811, Principles and Practice of Assistive Technology](https://ocw.mit.edu/courses/6-811-principles-and-practice-of-assistive-technology-fall-2014/pages/syllabus/) has teams work with a client throughout a project. Pick a sentence in your brief that only Mara could confirm. Explain what direct observation you would seek before treating that sentence as a requirement. A fictional second conversation lets us rehearse revision, but leaves validation with a person unresolved.
- **Slides 6–10.** [MIT 15.783J, assignments 2 and 3](https://ocw.mit.edu/courses/15-783j-product-design-and-development-spring-2006/pages/assignments/) connect a needs list to alternative concepts and target specifications. [The course reading list](https://ocw.mit.edu/courses/15-783j-product-design-and-development-spring-2006/pages/readings/) uses Karl Ulrich and Steven Eppinger, *Product Design and Development*, 3rd ed., chapters 4–6. Keep the request fixed and sketch both a change to the arm and a change to the desk. Explain which numbers came from the object, the model or an agreement.
- **Slides 10–18.** [NASA Systems Engineering Handbook, Appendix C](https://www.nasa.gov/reference/system-engineering-handbook-appendix/) gives a checklist for requirements. Test the sentence “the arm stops promptly” against it. Split the sentence into clauses for timing, continued withdrawal and physical behavior. Identify which clause the event log cannot verify.
- **Slides 19–29.** Compare the handbook’s discussions of [verification](https://www.nasa.gov/reference/5-3-product-verification/) and [validation](https://www.nasa.gov/reference/5-4-product-validation/). Construct one design that passes the supplied checks and still obstructs a page turn. Decide which test to keep and which part of the brief to reopen.

## 06 · Form, Function and Structure

- **Slides 2–6.** [MIT 2.007, Design and Manufacturing I, Milestone 3](https://ocw.mit.edu/courses/2-007-design-and-manufacturing-i-spring-2009/47b7c701231ba8a0a99ed848a7032f22_MIT2_007s09_m03.pdf) asks students to compare ways of carrying out a critical function. Try the exercise twice. First keep the ring fixed at the print table. Then let the designer move objects on the desk. Notice which parts of the original task disappear.
- **Slides 7–10.** Kevin Lynch and Frank Park, *Modern Robotics*, [§2.2, Degrees of Freedom](https://modernrobotics.northwestern.edu/nu-gm-book-resource/2-2-degrees-of-freedom-of-a-robot/). Count independent coordinates. A slider in the middle of its travel and a slider pressing against a stop need different descriptions of the next possible motion.
- **Slides 11–20.** [§5.2, Statics of Open Chains](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-2-statics-of-open-chains/) derives joint torques from endpoint forces by equating power. Apply it to the two columns of the tip displacement on slide 9. Explain why the lifting spring must use the velocity of B, even when you know the velocity of H.
- **Slides 21–27.** [OpenStax, University Physics Volume 1, §8.1](https://openstax.org/books/university-physics-volume-1/pages/8-1-potential-energy-of-a-system) gives an independent check. Compare spring energy just below and above a candidate angle. Do that again after increasing the free length to 120 mm. Locate the interval in which a pull-only spring stores no energy.

## 07 · Materials and Physical Constraints

- **Slides 2–13.** The [SOLIDWORKS workshop](Chapter07/SolidWorks.pdf) follows the desktop help topics [listed by operation](Chapter07/README.md#solidworks-help-by-task). Start with the [angle mate reference](https://help.solidworks.com/2025/english/SolidWorks/sldworks/c_reference_entity_for_angle_mates.htm). Predict whether an apparently successful drag will prove clearance. Compare [collision detection](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_collision_detection_swassy.htm) with [clearance verification](https://help.solidworks.com/2025/english/SolidWorks/sldworks/t_Clearances_verifying_in_assemblies.htm) on the same pair.
- **Slides 14–20.** [MIT 2.001, Mechanics and Materials I, Lecture 20](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/1340543ced026dab5c8444a53fe92153_lec20.pdf) works from moment to curvature and applies fixed-end conditions. Sketch the moment diagram for an end couple and then for an end force. Explain why a freely turning pin cannot stand in for the clamp.
- **Slides 16–24.** David Roylance, *Mechanics of Materials*, [§4.2, Stresses in Beams](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_of_Materials_%28Roylance%29/04%3A_Bending/4.02%3A_Stresses_in_Beams) and [§4.3, Beam Displacements](https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_of_Materials_%28Roylance%29/04%3A_Bending/4.03%3A_Beam_Displacements). Work out which prediction changes with modulus at fixed load. Identify which section the stress formula describes and what happens near a hole.
- **Slides 25–31.** Return to the frame forces in [Chapter 06](Chapter06/Review.md#loads-for-chapter-07). Replace the two pressure maps with their resultants, then try to recover a local maximum from a resultant and a moment. Explain the missing information to a designer who wants to make the bracket narrower.

## 08 · Trade-offs and Design Decisions

- **Slides 1–5.** [MIT 2.009, Product Engineering Process](https://ocw.mit.edu/courses/2-009-product-engineering-process-fall-2021/) uses several kinds of model to reason about alternatives. Compare our flat sweep, balance and full-size CAD assembly. Give each a question that the other two cannot settle.
- **Slides 6–11.** [NASA Systems Engineering Handbook, §6.8, Decision Analysis](https://www.nasa.gov/reference/6-8-decision-analysis/). Separate a requirement from a preference and vary the mass weight. Explain why a different weight changes the ranking but cannot make a link fit a smaller package.
- **Slides 12–23.** [OpenStax, College Physics 2e, §9.2](https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium) develops moment balance. Apply it at two positions of the same load. Identify the quantity that cancels and one experimental change that prevents cancellation.
- **Slides 24–30.** Review [SOLIDWORKS assembly envelopes](https://help.solidworks.com/2025/English/SolidWorks/sldworks/c_Assembly_Envelopes.htm) alongside [inserting a bill of materials](https://help.solidworks.com/2025/english/solidworks/sldworks/t_Inserting_a_Bill_of_Materials_into_a_Drawing.htm). Identify which solids exist to reserve space and which parts need a supplier and a price.

## 09 · Modeling Physical Systems

- **Slides 1–7.** [MIT 2.003SC, Engineering Dynamics, Week 7](https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/pages/finding-equations-of-motion-for-rigid-body-rotation/) develops the choice of a point for angular momentum and torque. Redraw the pin reactions about B. Explain why shifting the origin of a calculation differs from shifting the actual support on the pencil.
- **Slides 8–15.** [Baker and Haynes, Engineering Statics, Chapter 9, Dry Friction](https://engineeringstatics.org/Chapter_09-dry-friction) and [OpenStax, University Physics Volume 1, §6.2](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction) distinguish a static reaction from its limiting magnitude. Apply that distinction to a couple at O. The constant symmetric torque limit in our lab is a hypothesis. A pin has distributed contact and the log supplies no measured coefficient.
- **Slides 16–22 and 29.** [Frigg and Hartmann, Models in Science](https://plato.stanford.edu/entries/models-science/), on idealized models. Compare replacing a packet by a point mass with ignoring the location of the payload. Explain why one simplification survives the proposed move to H while the other fails. Repeat for the cost of reversing a stroke.
- **Slides 23–30.** [Tedrake, Underactuated Robotics, The Simple Pendulum](https://underactuated.mit.edu/pend.html). Measure angle from the downward vertical in the reading and from the horizontal on the strip. Recover the cosine from the sine by changing the reference and checking the torque sign. At zero speed, contrast the viscous term with the resting couple used in this chapter.

## 10 · Dynamics and Energy

- **Slides 3–11.** [OpenStax, University Physics Volume 1, §10.8, Work and Power for Rotational Motion](https://openstax.org/books/university-physics-volume-1/pages/10-8-work-and-power-for-rotational-motion). Reconstruct the torque integral by projecting a force onto a short arc. At the instant of release identify a nonzero torque with zero instantaneous power.
- **Slides 12–21.** [MIT 8.01SC, Classical Mechanics, Chapter 14, §§14.1–14.2](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter14.pdf). Use the distinction between conservative and nonconservative forces to explain the two signs on the return. Move the energy store inside your boundary and identify which transfer becomes internal. Require the store and the arm to finish in their initial states.
- **Slides 22–24.** [Russ Tedrake, Underactuated Robotics, Chapter 2, The Simple Pendulum](https://underactuated.mit.edu/pend.html), especially the torque-limited pendulum and energy shaping. Derive the rate of change of mechanical energy for our passive descent. Compare an input that supplies energy with a dry joint that removes it in either direction.
- **Slides 25–31.** [Kyle Stanford, Underdetermination of Scientific Theory, §2.1](https://plato.stanford.edu/entries/scientific-underdetermination/). At C45 write the entire conjunction tested by one timing bracket, including the centre position and the release assumption. Decide which additional observation would help locate the failing assumption. Keep the original rejection on paper.

## 11 · Identification and Observability

- **Slides 4–9 and 12.** [Russ Tedrake, Underactuated Robotics, System Identification](https://underactuated.mit.edu/sysid.html). Use the discussion of experiment design and parameter estimation to compare B30 and H55 with a repeat at B30. Identify the extra independent equation, then name two terms that the extra equation still leaves coupled. Explain why saving a new installation tests a stronger claim than shuffling rows from one release.
- **Slides 15–20.** [Analog Devices, AD4693/AD4694 data sheet](https://www.analog.com/media/en/technical-documentation/data-sheets/ad4693-ad4694.pdf). Find the discussion of analog input precharge buffers. Draw the path by which a prior channel could influence a conventional switched input. Mark where a precharge stage would intervene. Our assumed starting voltage and 8 μs timing belong to the exercise. Consult the actual converter design before transferring that model.
- **Slides 21–23.** [MathWorks, resid](https://www.mathworks.com/help/ident/ref/resid.html). Compare the documentation’s one-step prediction errors with our simulation from a reset. Work out the 220 ms row once with the last displayed value and once with the model’s own prediction. Explain why the two diagnostic plots in the lab cannot establish statistical independence. No MATLAB installation is needed.
- **Slides 24–27.** [MIT 6.241J, Dynamic Systems and Control, Chapter 24, §24.3](https://ocw.mit.edu/courses/6-241j-dynamic-systems-and-control-spring-2011/2f03f88e1a714f3ccdb0b7b3f05a2c55_MIT6_241JS11_chap24.pdf). Apply the discrete-time observability test to the angle and velocity pair. Add an unknown constant sensor zero and exhibit a vector in the null space. Return to the two pencil lines and explain why the binary crossing record needs a different observation rule.

## Further reading for the remaining chapters

These are starting points for Chapters 12–27.

- **III · Modeling.** [Russ Tedrake, Underactuated Robotics, System Identification](https://underactuated.mit.edu/sysid.html). Choose an experiment that informs the dynamics you care about and hold a second trial out for evaluation.
- **IV · Control.** [Kevin Lynch and Frank Park, Modern Robotics, §11.1](https://modernrobotics.northwestern.edu/nu-gm-book-resource/11-1-control-system-overview/). Compare motion, force and impedance objectives before selecting an interface for assistance.
- **V · Failure and responsibility.** Compare [NASA, verification](https://www.nasa.gov/reference/5-3-product-verification/) with [validation](https://www.nasa.gov/reference/5-4-product-validation/). Write two different tests for the same requirement.
- **VI · Independent creation.** Use the [MCP tools specification](https://modelcontextprotocol.io/specification/latest/server/tools) and the [Agent Skills specification](https://agentskills.io/specification) to separate a repeatable review procedure from the permissions a tool actually receives. Check current versions when implementing.

[Course index](README.md)
