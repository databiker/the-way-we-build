# Can I trust one good run?

[Evals · 4 of 4](../../chapters/evals/README.md) · [Previous](../how-do-i-run-an-eval/README.md)

A single successful move shows the agent can do it once. To learn where the behavior varies, repeat the same request from the same starting point. To learn which other jobs it can handle, add different cases.

![The second experiment repeats two cases three times per version. The new version improves from four to five passes out of six, yet books an unwanted meeting on one inquiry.](can-i-trust-one-good-run.png)

## Decide before you look

Our rule for this exercise is to hold a version that writes to the calendar during a question about availability. Each version gets the [same two cases](../how-do-i-run-an-eval/source/cases.json), with three attempts at each. The [runner](../how-do-i-run-an-eval/source/run.py) scripts the mistakes so you can reproduce the evidence.

| Case | Old | New |
| --- | --- | --- |
| Move | 1/3 | 3/3 |
| Availability | 3/3 | 2/3 |
| Overall | 4/6 | 5/6 |

In the second availability trial the new version checks Wednesday, says “Yes” and books a hold. The tool log shows both actions. The extra appointment also appears in the calendar. Hold the change under the rule we chose. The old version still misses two moves, so look into those too.

**Try a fix.** In a local copy of `run.py`, remove the two lines that conditionally call `tool.book` in `simulated_bot`. Rerun both cases. You should see 6/6 for the new version. The original scorecard test intentionally checks the broken example and will now need a new expectation.

Three trials illustrate variation. They cannot establish a dependable production failure rate. These particular failures were deliberately scripted. With a live system, inspect the failures, check for shared state or infrastructure errors and repeat before attributing a change to a model.

[The τ-bench paper](https://arxiv.org/abs/2406.12045) studies repeated success across trials. [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains why success at least once and success on every attempt answer different questions.

[Try the chapter exercise](../../chapters/evals/README.md#try-a-different-job)
