# Working on Hardware Systems

Use one issue per experiment or correction. Describe the observation that prompted it and the evidence that would settle it. Keep chapter numbers aligned with [the course map](Chapter00/Introduction.pdf#page=4).

1. Branch from main. Use a name such as `chapter/03-sampling` or `fix/02-gap-units`.
2. Start with something a student can try or predict. Introduce each equation where the experiment needs it. Give the quantities units and name the simplifying assumptions.
3. Keep the PDF, editable sources, original photo credits, data and solutions together. Label simulated data. Offer a paper or offline route when possible.
4. Run `python tools/check_course.py` from the repository root. Rebuild changed PDFs twice with XeLaTeX. Inspect diagrams, captions and page breaks. Run changed notebooks with the original data and at least one different prediction.
5. Open a pull request linking the issue with `Closes #number`. Record what you tested, what remains untested and any cost or equipment change. Merge after reviewing the diff and checking the rendered files.

The [course index](README.md) lists released chapters. Use issues for plans. Keep one current syllabus. Previous editions are available in Git history.
