# Working on Hardware Systems

Use one issue per chapter or correction. Keep chapter numbers aligned with [the course map](Chapter00/Introduction.pdf#page=4).

## Writing for a new reader

The course index introduces the project, prerequisites and reading order. In a chapter, choose an opening that fits the material. A photograph of a part, a short explanation of its job or a result from the last lab can give readers the context they need. Use a question when they have enough information to reason about it.

For example, show where the recorder connects and what its display measures before asking students to explain a change from 90° to 72°.

## Submitting a change

1. Branch from main. Use a name such as `chapter/03-sampling` or `fix/02-gap-units`.
2. Explain the physical setup before using it in a calculation. Define new quantities, give their units and state the assumptions behind the model.
3. Keep the PDF, editable sources, original photo credits, data and solutions together. Label simulated data. Offer a paper or offline route when possible.
4. Run `python tools/check_course.py` from the repository root. Rebuild changed PDFs twice with XeLaTeX. Inspect diagrams, captions and page breaks. Run changed notebooks with the original data and at least one different prediction.
5. Open a pull request linking the issue with `Closes #number`. Record what you tested, what remains untested and any cost or equipment change. Merge after reviewing the diff and checking the rendered files.

The [course index](README.md) lists released chapters. Use issues for plans. Keep one current syllabus. Previous editions are available in Git history.
