# Evidence behind the example

## What should count as success?

A repeated prompt can tell us how consistently an agent says it succeeded. To test an action we also need evidence from the system it changed. [Anthropic’s evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes a trial’s transcript from its outcome and describes code, human and model graders. A text match can be appropriate for an exact response. It cannot establish that an external action happened.

## How one benchmark implements that idea

The [τ-bench paper](https://arxiv.org/abs/2406.12045) compares the environment after a conversation with an intended end state. In the [original implementation](https://github.com/sierra-research/tau-bench/blob/59a200c6d575d595120f1cb70fea53cef0632f6b/tau_bench/envs/base.py), inspect `calculate_reward`. It takes a fingerprint of the resulting data, reloads the starting data, replays the expected actions and compares fingerprints. When the task specifies required outputs, it also checks for them in responses. The code was inspected, not executed here.

That distinction matters. Two different paths may reach the same state. A state check alone cannot establish whether the agent asked permission before acting. If approval matters, inspect the sequence of events as well.

## Why this case?

[GitHub’s label endpoints](https://docs.github.com/en/rest/issues/labels) establish a real difference between adding and setting labels. The guide borrows the idea of inspecting state and simplifies the comparison to membership checks. The three trials are invented. The [grader](score.py) was executed on those inputs. It demonstrates a measurement problem, not an estimate of any model’s performance.

Repeated attempts on one case and testing different cases answer different questions. The former exposes variation on that task. The latter tests coverage. Whether one successful attempt is enough depends on whether someone selects among candidates or each action takes effect independently.
