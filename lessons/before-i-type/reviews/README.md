# First reading · Before I type anything

[Read the chapter](../illustrated-lesson/) · [Opening question](https://github.com/databiker/the-way-we-build/issues/423) · [Five chapters](https://github.com/databiker/the-way-we-build/issues/393)

## What we tested

Can a first-time reader make sense of the names under a blank Copilot box, tell who can act on a file and recognize evidence of a read? The reader needs ordinary familiarity with folders. No Git, terminal or setup is assumed.

The [assessment](evals.json), [controls](controls.md) and [source inventory](../curriculum/requirements.csv) were [reserved before drafting](https://github.com/databiker/the-way-we-build/commit/7de87759484cf246753230c9939a87b7a9bfc1ea). Reviewers were separate AI sessions. Only the assembled Markdown and its image went to the lesson reader. The same reader answered each later question separately without feedback. An independent grader saw the frozen expectations and the transcript.

## Reviews and changes

- **Evidence.** The source reviewer reopened the public documentation and narrowed the location claim to workspace tools. We separated the starting folder from the working copy and left prior reads open. Nine claims have support at that scope. A and F in [the matrix](claims.csv) are separate summarized observations. B is the GitHub app, C is model availability, D is the documented CLI loop and E covers the harness. See [the source list](../research.md). G is GitHub’s [context management guidance](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) on compaction. There is no evidence that compaction occurred in F. The validator flags the two mechanism claims for expert attention. A separate practitioner checked them against the sources.
- **Technical check.** The practitioner kept the filename and computer constant, changed only the working folder and predicted a different result. In a local reproduction the same command, `realpath report.txt && cat report.txt`, returned the May path and 31 orders, then the June path and 42 orders. Both succeeded. This checks how a relative filename resolves. It cannot tell us what the app sent to a model. The revised text explicitly separates returning a passage from receiving and using it.
- **Writing.** The editor recognized the question about the empty box and flagged a model menu that might vary, an unexplained second pair of choices and an underspecified folder check. The revision limits what the narrator saw to one view, identifies Interactive as a mode and puts the report in June while May is selected. With that last example removed, the opening still explains the app, model and harness.
- **Book.** The book reviewer checked the brief, explanation, [plan](../lesson-plan.md), revision and assembled reading against the Part I map, existing context lesson and skill investigation. The revision keeps the computer and changes the folder. The closing question leads to P2. Navigation in [the chapter index](../) and website returns to Part I. P2 through P5 remain planned chapters. We have yet to test a continuous reading of all five.
- **Illustration.** The [reader of the image alone](../illustrated-lesson/work/01/reader.md) identified the three controls, the two further checks and the limit on inferring a read. The [critic](../illustrated-lesson/work/01/critique.md) checked the export at full and phone widths. A practitioner checked the connectors. The caption clarifies that Model stands in for a name and repeats the small simplified-view label.
- **Coverage.** All seven current outcomes have direct excerpts in the [audit](../curriculum/coverage.csv). Of four other items, two have partial coverage, one indirect and one none by design. These are editorial findings. The separate trial below asks what the reader could do.

## How the reading went

[Unaided response](../illustrated-lesson/lesson-reader.md) · [Later answers](application.md) · [Independent grades](grading.json)

| Phase | Demonstrated | Finding |
| --- | --- | --- |
| Unaided | 1 of 2 | The reader distinguished the product and model. They left preselection implicit. |
| New task | 6 of 8 | They checked the correct folder and permissions, separated the model’s proposal from execution and described how results return. They gave no possible source for a setting. They explained Auto without saying whether it identifies the model behind a particular reply. |
| New evidence | 2 of 2 | Shown a successful read of line 1, they confirmed just that line. They left the other 29 lines and the model’s use of the first line open. |

**P1 passed.** The reader located the model’s proposal, permission check and file tool. Overall 9 of 12 criteria were demonstrated. This is one simulated reading. It cannot tell us whether a person unfamiliar with Git can find the controls in the app.

We kept the three partial answers as misses. The relevant sentences about settings are present. Two prompts allowed a shorter answer than the grading key demanded. It remains unclear how much a reader would volunteer. In a separate human trial, ask who might have set the choices and whether Auto identifies a particular reply’s model. Keep this trial unchanged.

The reader wanted to know where to click. [Where do I look in Copilot?](../where-to-look.md) is an optional companion added after the trial. We checked the first two directions against GitHub’s app instructions and scoped the third to activity views with expandable details. The companion was outside the graded reading. The next test should include finding those controls in a real session.
