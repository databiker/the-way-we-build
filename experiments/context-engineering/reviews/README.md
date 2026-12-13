# Can a reader tell where a rule went missing?

[Read the revised lesson](../../context-illustration-comparison/illustrated-lesson/) · [Unaided reading](../../context-illustration-comparison/illustrated-lesson/lesson-reader.md) · [Application answers](application.md) · [Grading evidence](grading.json)

**The reader could diagnose the failure with the records in front of them. They skipped one comparison when asked what they would inspect on their own.** The final reader demonstrated six of seven expectations. The open question is whether a reader will spontaneously compare the answer with the exact instruction the model received on that call.

## What the reviews changed

Four independent AI reviewers examined [the published starting point](https://github.com/databiker/the-way-we-build/blob/a52e7114055657172fdd53b20bc6b79e68ebda09/experiments/context-illustration-comparison/illustrated-lesson/README.md). All four flagged the access table. It implied that retrieving the current requirements meant the model received them. The revised table shows two searches that lead to identical requests. The reviewer roles were separate from the reader and assessor.

| Review | Finding and retest |
| --- | --- |
| Research | The [claim matrix](claims.csv) separates search, selection and possible service edits. The research reviewer verified the new table and checked the position study. Five cards illustrate a comparison that researchers tested with 10, 20 and 30 documents. |
| Technical | The practitioner checked the illustrations, tool sequence and booking decisions. A replay of the [SQLite example](../../../research/context-engineering/README.md#local-test) with two different booking passages reproduced the omission. See the results below. |
| Editorial | The new opening gives the reader a decision. The two identical requests call for different fixes. A further pass caught wording that implied a matching answer proved the rule caused it. The revised example says the answer matches the old rule. |
| Book sequence | The reviewer checked both site manifests, the three core Worker guides, the two Anatomy of Context versions, the context engineering guides, the restart guide and the chapter plan. The main path now covers what happens when a successful lookup loses a rule. [Lesson four](../lesson-plan.md) will also test a partial record. Lessons two through four and an independent reading of the complete chapter remain pending. |
| Learning | The assessor reserved the [questions and expectations](evals.json) before reader testing. Two separate readings graded with the upstream rubric left the same comparison unresolved. The final reader could make it when given specific records. |

The upstream checklists were applied during rechecks. GitHub's Technical Content Evaluator supplied the technical, editorial and sequencing checks. GitHub Review Exercise supplied the learner walkthrough. K-Dense supplied the research appraisal and matrix. Anthropic supplied the grading instructions and file formats. See the [exact sources and licenses](../../../.github/skills/create-lesson/references/).

## One input, two causes

The database held “Booking requires a valid email.” and “Booking permits at most three guests.” Search matched both on the word “booking” with the email requirement first. The application took whole passages in order while they fit.

| Search limit | Word budget | Search returned | Sent to the model in the simulation |
| --- | --- | --- | --- |
| 1 | 11 | Email | Email |
| 2 | 10 | Email and limit | Email |
| 2 | 11 | Email and limit | Email and limit |

More space fixes the second case. It cannot bring back a passage that search left out of the first. This local test used SQLite and a word count. It made no inference calls.

The evidence IDs in [claims.csv](claims.csv) refer to the following sources.

- **E1** — [LangSmith's Python example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial#generate-answers) selects page text from the retrieved objects.
- **E2** — [Local retrieval and assembly test](../../../research/context-engineering/README.md#local-test) and the booking replay above.
- **E3** — [Claude tool result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) documents an optional change after sending.
- **E4** — [Liu et al., sections 2.1–2.3 and 4.2](https://aclanthology.org/2024.tacl-1.9.pdf#page=3) describe the position experiment. The figure is a simplified illustration.

## What the test caught

Each reader saw only the assembled text and its three images. The assessor kept the key separate. A control answer that assumed search guaranteed inclusion and use satisfied only two of seven expectations. A control that checked the version, actual call and output before drawing a conclusion satisfied all seven.

1. The [first reading](first-reading/lesson-reader.md) and [application](first-reading/application.md) exposed an ambiguous tool label. The initial assessment gave credit for a proposed change to the rule. The later grader required an explicit comparison with the original answer. These judgments use different standards and cannot measure improvement.
2. An [independent reading after clarification](https://github.com/databiker/the-way-we-build/blob/5d64ed976d36c2e5a08cba1d4100249276cf2d52/experiments/context-engineering/reviews/grading.json) scored 6/7. The reader checked dates on the retrieved policy and the reply. An answer could match a retrieved rule the model never saw.
3. We added two versions of the booking limit and an explicit comparison of the answer with the rule in the call. An interim reading raised a question about whose booking this was. We clarified the opening. The [new reader](application.md) also scored 6/7 on the unchanged criteria. They suggested changing the rule and observing the result. That tests sensitivity to the rule. It leaves the original incident unresolved.
4. In a separate follow-up the reader correctly distinguished an old rule reaching the model, a response contradicting the current rule and a missing record. The follow-up gave them the records. It earns no extra credit for requesting them independently.

**Remaining issues.** The second diagram’s tool label still suggests a completed search and its result card hides the wording. The surrounding text helped. The next illustration pass should make the available tool and returned sentence visible. For a future test, score asking for the records separately from reasoning with them. Keep the current scores intact. These AI readings assess proposed actions, with no live debugging or human learner trial.
