# Evaluate a reader's answers

Use this guide for an individual lesson or a combined chapter. Keep the reader, writer and independent grader separate. Apply the [grader’s evidence and critique steps](references/skill-creator/agents/grader.md) with the distinctions below. Preserve earlier grades as historical records. Never infer how much a reader learned from a tally of answers.

## Before writing

Start with the reader’s question. Write a plain-language success condition for the decision they should be able to make. Give the independent assessor the question and source objectives. Before freezing a test, check each expectation against what the reader will actually be asked.

- Give each row one observable claim or action. Split independently useful facts. Decide whether recall, reasoning or a demonstrated choice matters. A free retelling gives evidence of what stood out. Silence about a particular term leaves its recall open.
- Keep the first prompt neutral. When later prompts require a particular explanation, comparison, number of cases or kind of evidence, ask for it plainly without giving away the answer. Accept equivalent examples unless the subject itself requires a specific setting.
- In the controls, show a reasonable answer that should count, a misconception, and a fact that would remain untested. Ask another person to try to satisfy the prompt while missing the intended skill. Repair the test before reservation.
- Keep the original test intact after reservation. Flag a bad question for the next trial. If measuring a gain matters, obtain a baseline before teaching.

## After reading

Save the unaided reply verbatim. Put the next two answers under the exact headings `## Application` and `## Changed condition`, in that order. For a re-evaluation, use the same text, images, prompts and responses. Never simulate replacement answers, borrow another reader’s evidence or rewrite a key to improve the outcome.

Run `python3 scripts/reader_review.py PATH prepare` on the lesson or chapter folder. Give a fresh independent grader the assessed reading and pictures, prompts, original answers, this guide and the empty form. Withhold previous grades, review summaries and the author's interpretation. Fill only the prepared `reviews/diagnosis.json` or `integration-diagnosis.json`. Never edit its input hashes. The first number of a check is the response phase, the second is its position within that phase, both starting at one.

For each frozen check, give the following independent judgments.

| Field | What to record |
| --- | --- |
| `result` | **demonstrated** for a correct explanation or action, even if familiar. **partial** for a substantive but incomplete answer. **untested** for insufficient evidence, including a prompt that did not test the claim. **misconception** only when the reader positively expresses an incompatible belief or action. Silence alone cannot establish confusion. |
| `source` | **prior** when the reader explicitly already knew it, **lesson** when they attribute the insight to the reading, **mixed** for both, **unknown** otherwise. Mentioning a passage alone cannot establish new learning. Use unknown for untested items. |
| `fit` | **aligned** when the prompt gives a fair opportunity, **underasked** when a detail was expected but never requested and stayed unclear, **mismatch** when the key imposes an unrelated setting or extra restriction. If the reader actually demonstrates the complete idea spontaneously, it can count. Keep any mismatch visible. |
| `quotes` | List short exact extracts from reader answers, each with integer `phase` and verbatim `text`. Include the current phase for every positive, partial or contrary finding. An untested check can have an empty list. Cite any prior-knowledge statement you rely on. |
| `reason` | Briefly identify the demonstrated idea, remaining uncertainty or contradiction. For weak prompts, specify the question to ask next. |

An earlier explanation can support the same reader's **current** decision. Cite both phases and explain the connection. Never supply a missing application with an earlier definition, infer unaided recall from a later prompt, or let an earlier correct claim cancel a later contradiction. For a compound historical check, describe which part was left open. If a question never asked for the extra detail, record the limitation in fit. A correct answer based on prior knowledge shows competence and leaves the lesson’s contribution unknown.

## Listen beyond the checklist

Read the entire transcript once more for volunteered uncertainties, wrong turns and friction. Add each actionable observation to `observations` with `phase`, verbatim `text`, `route` (chapter, assessment or follow-up) and `action`. Record an empty list if none surfaced. Do not count these as additional expectations.

Run `python3 scripts/reader_review.py PATH check` for validation or `report` for an evidence table. Review the status of the operator decision, the three phases, attribution, prompt fit and the reader's own concerns separately. Keep the coverage audit separate too. The script checks exact evidence and recomputes counts. A grader still judges meaning.

- Put explicit confusion or a concrete usability problem beside the relevant passage. Identify the smallest useful change. Verify whether a later edit already addresses it.
- Send mismatches to the assessor. Probe incomplete evidence with a better question before expanding the chapter. Keep an honest unknown when the answer cannot establish understanding.
- State what worked, what needs editing, what needs testing, and how the next reader could settle the question. One AI reader supports a finding about that exchange only.

For new work, record the findings in the lesson review or chapter reading notes and finish the usual review checkpoint. For a replay, link the frozen revision and keep its prompts, responses, controls and grading files unchanged. A changed reading needs a new reader and a new form.
