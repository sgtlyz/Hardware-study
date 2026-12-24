# Working on Hardware Systems

Use one issue per studio, technical reference or correction. The [course map](README.md) tracks what students can use today. Keep reference chapter numbers separate from studio numbers.

## Designing a studio

Give the reader a person, a setting and a decision. A photograph, a short scene or a result from the last experiment can establish what is at stake. Ask a question when readers have enough context to reason about it.

Teach each technique through a problem that calls for it. Work through its mechanism far enough for a reader to predict an unfamiliar result. Name the assumption behind the prediction, change it and show where the method fails. Ask for an alternative and use the result to revise the brief or the test. Keep this reasoning in the studio itself. Use reference chapters for additional depth.

Show a plausible conflict between two purposes. Let the reader examine what would justify a claim, move the boundary of the system and direct an AI-assisted build. Keep at least one trial under the reviewer's control. The worked review should make room for another defensible decision and specify what would change the author's mind.

## Submitting a change

1. Branch from main. Use a name such as `studio/02-purpose` or `fix/02-gap-units`.
2. Define new terms and units when a decision calls for them. Identify assumptions and distinguish simulated evidence from physical tests.
3. Keep sources, credits, data and worked reviews with the exercise. State the cost and offer an offline route when possible.
4. Run `python tools/check_course.py` from the repository root. Compile edited PDFs twice with XeLaTeX or Tectonic. Inspect figures, captions and page breaks. Test changed programs with the published case and a fresh one.
5. Open a pull request with `Closes #number`. Describe what students can do, the checks you ran and what remains untested. Review the diff and rendered files before merging.
