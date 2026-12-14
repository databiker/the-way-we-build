# Why run an eval before a change?

[Anthropic’s engineering guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes gaining a capability from retaining one. A candidate can do both more and less than its predecessor. Inspect the cases that changed from pass to fail, even when the total rises.

[Promptfoo’s configuration](https://www.promptfoo.dev/docs/configuration/parameters/) shows how inputs and checks can live together or in separate files. Its [GitHub Actions example](https://www.promptfoo.dev/docs/integrations/github-action/) compares prompt versions when a pull request touches a relevant path. These examples support the workflow. Our two-file Python demo is a teaching implementation and requires neither tool.

## What the learner needed

A learner applied the original notes to rescheduling. Seeing the right meeting on Wednesday did not say whether Tuesday was clear. The missing step was turning a request into three kinds of expectations. Specify the intended change, preserved facts and prohibited side effects. Checking an unrelated appointment revealed why a test with an otherwise empty calendar can hide a mistake.

The [cases](cases.json) hold the starting and expected states. The [runner](run.py) makes fresh copies, runs simulated versions and compares entries including title, day, time, duration and guests. Sorting ignores order while retaining duplicates. The decision to hold a critical regression is an example policy. One simulated trial per case illustrates the mechanism and supplies no estimate of real agent reliability.

## A separate question about grading

What if the score changes even though the agent does exactly the same thing? The earlier [label example](score.py) changes the grader and holds the outcomes fixed. In the calendar example we hold the grader fixed and change the behavior. These experiments answer different questions.

## How to choose evidence

### What should count as success?

A repeated prompt can tell us how consistently an agent says it succeeded. To test an action we also need evidence from the system it changed. [Anthropic’s evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distinguishes a trial’s transcript from its outcome and describes code, human and model graders. A text match can be appropriate for an exact response. It cannot establish that an external action happened.

### How one benchmark implements that idea

The [τ-bench paper](https://arxiv.org/abs/2406.12045) compares the environment after a conversation with an intended end state. In the [original implementation](https://github.com/sierra-research/tau-bench/blob/59a200c6d575d595120f1cb70fea53cef0632f6b/tau_bench/envs/base.py), inspect `calculate_reward`. It takes a fingerprint of the resulting data, reloads the starting data, replays the expected actions and compares fingerprints. When the task specifies required outputs, it also checks for them in responses. The code was inspected, not executed here.

That distinction matters. Two different paths may reach the same state. A state check alone cannot establish whether the agent asked permission before acting. If approval matters, inspect the sequence of events as well.

### What the label example isolates

[GitHub’s label endpoints](https://docs.github.com/en/rest/issues/labels) establish a real difference between adding and setting labels. The guide borrows the idea of inspecting state and simplifies the comparison to membership checks. The three trials are invented. The [grader](score.py) was executed on those inputs. It demonstrates a measurement problem, not an estimate of any model’s performance.

Repeated attempts on one case and testing different cases answer different questions. The former exposes variation on that task. The latter tests coverage. Whether one successful attempt is enough depends on whether someone selects among candidates or each action takes effect independently.
