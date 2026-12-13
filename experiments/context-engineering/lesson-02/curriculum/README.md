# Did the search lesson keep what matters?

[Source explanation](../../README.md) · [Source inventory](requirements.csv) · [Teaching plan](design.md) · [Earlier draft](https://github.com/databiker/the-way-we-build/tree/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/illustrated-lesson) · [Revised lesson](../illustrated-lesson/)

The book reviewer extracted 22 outcomes from the explanation before checking the existing lesson. One is a prerequisite from lesson one. Three belong to lessons three and four. The internal mechanics of attention are outside this chapter’s investigation of evidence selection. The remaining 17 outcomes form the basis for both readings.

The [first review](https://github.com/databiker/the-way-we-build/blob/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/reviews/grading.json) recorded 11 of 11 reader checks. The [audit of that lesson](baseline.csv) found 5 direct matches, 8 partial, 1 indirect and 3 missing. The earlier exercise started after search had already found two passages. It left out meaning-based search, hybrid results and the limits of reranking. Copying text while dropping a date was only implied. Twelve objectives returned to writing when the old draft was checked against the new inventory.

A reviewer assigns each rating using the lesson text. The checks verify the inventory, mapped assessments, excerpts and declared ratings. They cannot judge whether a sentence teaches an idea well. A direct match and a successful transfer are different kinds of evidence.

## What changed

The [second audit](coverage.csv) found direct teaching evidence for all 17 current outcomes. The revised lesson follows one footnote into the index, compares exact and meaning searches, combines two rankings, removes a candidate before reranking and follows the remaining text into the request. The original two-run prediction is still there.

The [reserved test](../reviews/evals.json) and [example answers for the assessor](../reviews/controls.md) were [recorded before the rewrite](https://github.com/databiker/the-way-we-build/commit/54533ec3df5e1b8f5e7ffb871770422e54c4272f). Two independent AI readers each read a single version. Both answered the same questions, first explaining the lesson unaided, then investigating a gallery’s photography policy and finally reconsidering when the search record changed. Independent graders recorded each answer against the same criteria.

The earlier reader demonstrated **12 of 17** checks and the revised reader **13 of 17**. Three checks improved and two went the other way. See the [four partial answers and grading concerns](../reviews/#can-the-reader-apply-the-lesson).

In the last two columns ✓ means that the response demonstrated the specified action and ✗ means missing or incomplete. R13 has two checks, one unaided and one shared with R11 on space in the request. Count each check once when scoring the trial.

| ID | What the reader should do | Earlier coverage | Revised coverage | Earlier reader | Revised reader |
| --- | --- | --- | --- | --- | --- |
| R02 | Check that the search service could read the relevant revision for this user before blaming the query. | partial | direct | ✗ | ✓ |
| R03 | Trace a sentence from the original document through text extraction to a searchable passage in the index. | partial | direct | ✗ | ✓ |
| R04 | Explain when a shorter passage gives a more precise match but leaves out a qualification. | partial | direct | ✗ | ✗ |
| R05 | Use the saved location of a match to recover a neighboring exception from the same source. | partial | direct | ✓ | ✓ |
| R06 | Choose a word search for an exact identifier and point to the matching text. | partial | direct | ✓ | ✓ |
| R07 | Explain how comparing lists of numbers called embeddings can find a paraphrase that shares no keywords. | none | direct | ✗ | ✓ |
| R08 | Trace how a hybrid search combines the rankings from word and meaning searches. | none | direct | ✓ | ✓ |
| R09 | Use the query, filters, candidate order and return limit to explain why a matching passage was left out. | partial | direct | ✓ | ✓ |
| R10 | Predict which passages a reranker can promote and which it cannot recover from outside its shortlist. | none | direct | ✗ | ✗ |
| R11 | Show how the application chooses which returned passages fit after other parts of the request take space. | partial | direct | ✓ | ✓ |
| R12 | Compare a full search result with the outgoing text to identify a missing detail such as the effective date. | indirect | direct | ✓ | ✓ |
| R13 | Use the returned passages to tell where an exception disappeared when two requests contain the same words. | direct | direct | ✓ ✓ | ✓ ✓ |
| R14 | Predict which single limit to raise in each run and explain why raising the other one fails. | direct | direct | ✓ | ✓ |
| R15 | Predict how searching for a word unique to the exception can displace the general rule. | direct | direct | ✓ | ✗ |
| R16 | Repeat the question after a repair and verify the wording of both the rule and its exception in the outgoing request. | direct | direct | ✓ | ✓ |
| R17 | Name the last record showing the exception, the first showing its absence and the missing record that could narrow the gap. | partial | direct | ✓ | ✗ |
| R18 | State what a selection experiment establishes and why it cannot show that a model used the exception. | direct | direct | ✓ | ✓ |

[Earlier reading](control/lesson-reader.md) · [Earlier application](control/application.md) · [Earlier grades](control/grading.json) · [Revised reading](../illustrated-lesson/lesson-reader.md) · [Revised application](../reviews/application.md) · [Revised grades](../reviews/grading.json)

The earlier reader could calculate the two-list ranking from the point values supplied in the question, even though the original lesson omitted hybrid search. That check alone is weak evidence of instruction. The revised reader also explained the two second places and the consequence of the cutoff before seeing any application prompt.

## Reproduce both views

Run from the repository root.

```sh
python3 scripts/lesson_curriculum.py experiments/context-engineering/lesson-02 --baseline
python3 scripts/lesson_curriculum.py experiments/context-engineering/lesson-02
```

The saved baseline refers to the original lesson at `eaadd7ef`. The 11 earlier checks addressed a narrower goal. Compare the two new trials with each other. They describe these two AI responses and cannot establish human learning or a causal effect.

The maps use [Gareth Manning’s Coverage Audit and Backwards Design Unit Planner](../../../../.github/skills/create-lesson/references/README.md#curriculum-mapping-and-instructional-design), adapted from school standards and units to a technical explanation and one illustrated lesson. The instructional maps in this folder are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
