# Did the search lesson keep what matters?

[Source explanation](../../README.md) · [Source inventory](requirements.csv) · [Teaching plan](design.md) · [Earlier draft](https://github.com/databiker/the-way-we-build/tree/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/illustrated-lesson) · [Revised lesson](../illustrated-lesson/)

The book reviewer extracted 22 outcomes from the explanation before checking the existing lesson. One is a prerequisite from lesson one. Three belong to lessons three and four. The internal mechanics of attention are outside this chapter’s investigation of evidence selection. The remaining 17 outcomes form the basis for both readings.

The [first review](https://github.com/databiker/the-way-we-build/blob/eaadd7efde62ba58473266114be1922ce77121be/experiments/context-engineering/lesson-02/reviews/grading.json) recorded 11 of 11 reader checks. The [audit of that lesson](baseline.csv) found 5 direct matches, 8 partial, 1 indirect and 3 missing. The earlier exercise started after search had already found two passages. It left out meaning-based search, hybrid results and the limits of reranking. Copying text while dropping a date was only implied. Twelve objectives returned to writing when the old draft was checked against the new inventory.

A reviewer assigns each rating using the lesson text. The checks verify the inventory, mapped assessments, excerpts and declared ratings. They cannot judge whether a sentence teaches an idea well. A direct match and a successful transfer are different kinds of evidence.

## Reproduce both views

Run from the repository root.

```sh
python3 scripts/lesson_curriculum.py experiments/context-engineering/lesson-02 --baseline
python3 scripts/lesson_curriculum.py experiments/context-engineering/lesson-02
```

The baseline uses the original reading at `eaadd7ef`. The new assessment uses a different scope and a fresh reader. Treat the reader scores as separate observations.

The maps use [Gareth Manning’s Coverage Audit and Backwards Design Unit Planner](../../../../.github/skills/create-lesson/references/README.md#curriculum-mapping-and-instructional-design), adapted from school standards and units to a technical explanation and one illustrated lesson. The instructional maps in this folder are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
