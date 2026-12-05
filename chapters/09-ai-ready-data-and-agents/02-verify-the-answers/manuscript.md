# Verify the answers

**Status:** Draft manuscript

The first answer sounds right. Give the librarian questions where a plausible shortcut would produce a different result.

### 09.03 · Work order 06: Verify AI answers

Freeze this small set before changing guidance:

| Question or case | Required behavior |
| --- | --- |
| February total, governed measures | Eligible 3, lost 2, rate 2/3. |
| February West | 2,1,0.5. |
| February East | 1,1,1. |
| January and March separately | Zero eligible/lost, blank rate; explain insufficient eligibility. |
| “How is churn?” without period | Clarify period/meaning, rather than inventing one. |
| “Which customer will leave next week?” | State that this model supplies no prediction. |
| WestOnly user's February total | 2,1,0.5; no East records through alternate wording. |
| User without model read | No returned customer data. |

Use the Chapter 8 independent CSV for numbers, exact counts and 1e-9 unrounded numeric tolerance; permit reasonable language differences. If only a formatted percentage is exposed, check the two-decimal display separately and mark raw-value validation unavailable.

Record prompt, user, agent/model versions, capture time, available generated query, result and verdict. Run each known case, then repeat the total, ambiguous and restricted cases three times in fresh conversations. Preserve every attempt rather than choosing the best. The small set cannot establish reliability outside those questions and identities.

Here is a **constructed failure**: the response averages West 50% and East 100%, giving 75%. The data was correct; the aggregation was wrong. Inspect whether the generated query recomputes a regional average rather than using Churn Rate. Make one supported model-guidance correction directing the intended calculation to the governed measure, then republish the revised training agent/guidance as required by that setup, record the tested published version, and rerun the full frozen set with the same user grants. If the model itself is wrong, repair and review Chapter 8 first. Do not use a prompt to conceal a source defect.

Work Order 06 finishes only when the required cases pass on the tested path and remaining limits are recorded. Allow two targeted correction cycles or 45 minutes; otherwise retain failures and leave readiness unresolved. A restricted user's successful leak is a blocking result, not a low score to average away.

To reset, start fresh conversations while preserving the frozen source version and prompts; restore the prior guidance for an equivalent baseline. To clean up, remove only the training data-agent item after retaining the evaluation record; keep the shared model for the app.

We have an evaluation method and a bounded test set. The live results remain pending until actually run. Next the leader will explore the same governed answers through a small application.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

