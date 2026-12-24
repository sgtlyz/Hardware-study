# Working on Hardware Systems

Follow the 27-chapter [course map](README.md). Use a separate issue for each chapter, studio review or correction. Update the chapter status in the index and the [introduction](Chapter00/Introduction.tex) together. Keep a single active introduction. Previous editions are recoverable from Git history.

## Designing a studio

Give the reader a person, a setting and a decision. A photograph, a short scene or a result from the last experiment can establish what is at stake. Ask a question when readers have enough context to reason about it.

Teach each technique through a problem that calls for it. Work through its mechanism far enough for a reader to predict an unfamiliar result. Name the assumption behind the prediction, change it and show where the method fails. Ask for an alternative and use the result to revise the brief or the test. Keep this reasoning in the studio itself. Add a short comparison with a specific course activity, book section or standard in [the reading guide](Readings.md). Credit photographs near the figure and keep license details with the chapter.

Show a plausible conflict between two purposes. Let the reader examine what would justify a claim, move the boundary of the system and direct an AI-assisted build. Keep at least one trial under the reviewer's control. The worked review should make room for another defensible decision and specify what would change the author's mind.

## Submitting a change

1. Branch from main. Use a name such as `chapter/05-needs` or `fix/02-reference-units`.
2. Define new terms and units when a decision calls for them. Identify assumptions and distinguish simulated evidence from physical tests.
3. Keep sources, credits, data and worked reviews with the exercise. State the cost and offer an offline route when possible.
4. Run `python tools/check_course.py` from the repository root. Compile edited PDFs twice with XeLaTeX or Tectonic. Inspect figures, captions and page breaks. Test changed programs with the published case and a fresh one.
5. Open a pull request with `Closes #number`. Describe what students can do, the checks you ran and what remains untested. Review the diff and rendered files before merging.

## Rebuilding the release

Run `python tools/check_course.py` with Python 3 from the root. The script checks local references, the agreed chapter order, datasets, numerical examples and the independent trials. It does not compile TeX or run the browser interface. Run the notebooks in their chapter directories, including a trial with the prediction fields filled in.

Build each PDF in its chapter directory. Keep the credited photos beside the source. A current TeX installation with Beamer, Latin Modern, TikZ, amsmath, amssymb, booktabs, geometry and hyperref is sufficient. For example, run `xelatex Measurement.tex` twice in Chapter01. Tectonic is another option. Inspect the result after compilation. Student use requires no TeX installation.

Keep short exercises possible on paper. A program can help with the complete record. Where a result needs a physical test, say exactly what the simulation left out.
