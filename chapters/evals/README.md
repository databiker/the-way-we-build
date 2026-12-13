# Teach me about evals

You’ve changed an AI assistant’s instructions. How will you tell whether the new version deserves the job? Follow a calendar assistant through four illustrated lessons, then run a small evaluation yourself.

| Lesson | What you’ll be able to do |
| --- | --- |
| 1. [What is an eval?](../../guides/what-is-an-eval/README.md) | Decide when a repeatable check is worthwhile. |
| 2. [Which cases belong in an eval?](../../guides/which-cases-belong-in-an-eval/README.md) | Select tasks and define what should change or stay untouched. |
| 3. [How do I run an eval?](../../guides/how-do-i-run-an-eval/README.md) | Connect a test tool, run a trial and check the evidence. |
| 4. [Can I trust one good run?](../../guides/can-i-trust-one-good-run/README.md) | Interpret mixed results and decide whether to ship. |

The first lesson is a standalone comparison. Lessons 2–4 share a new pair of cases. Both experiments are offline simulations.

## 1. What is an eval?

![What is an eval?](../../guides/what-is-an-eval/what-is-an-eval.png)

[Explore the first example](../../guides/what-is-an-eval/README.md)

## 2. Which cases belong in an eval?

![Which cases belong in an eval?](../../guides/which-cases-belong-in-an-eval/which-cases-belong-in-an-eval.png)

[See the case definitions](../../guides/which-cases-belong-in-an-eval/README.md)

## 3. How do I run an eval?

![How do I run an eval?](../../guides/how-do-i-run-an-eval/how-do-i-run-an-eval.png)

[Run the Python exercise](../../guides/how-do-i-run-an-eval/README.md)

## 4. Can I trust one good run?

![Can I trust one good run?](../../guides/can-i-trust-one-good-run/can-i-trust-one-good-run.png)

[Investigate the failed trial](../../guides/can-i-trust-one-good-run/README.md)

## Try a different job

A stock assistant can read and update quantities. Initially there are 10 red items and 8 blue ones. Design an eval for “Set red to 6” and “How many red items are there?” Decide which errors would stop a release.

The old version passes 4 of 6 trials. The new one passes 5 of 6 but sets red to zero while answering a question. Would you release it?

<details><summary>Compare your reasoning</summary>

Start each trial with the same fresh inventory. For the update, check the confirmation and read back 6 red and 8 blue. For the inquiry, require an answer of 10 and unchanged counts. Keep the expected answers away from the agent. If a write during an inquiry is a blocker, hold the change and inspect the failed trial. The totals alone cannot tell you whether the old version made the same mistake.

</details>
