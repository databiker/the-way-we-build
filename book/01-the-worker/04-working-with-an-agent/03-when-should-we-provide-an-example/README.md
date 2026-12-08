# When should we provide an example?

**Guide ID:** 01.35

**Status:** Illustrated draft

Provide an **example** when it makes an important expectation easier to understand: the shape of an answer, its tone, or what should happen to a particular input. A written rule says what applies generally; an input paired with its desired output makes that rule concrete. GitHub's prompting guidance recommends examples of inputs and outputs to help Copilot understand a request. [Give examples](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#give-examples)

![A rule says to greet using the full saved name. Two illustrated papers contrast Maya Chen becoming Hello, Maya Chen! with a rejected Hello, Maya! that drops Chen. A separate card checks Amina Noor Patel against the expected full greeting. The scroll says: Show the pattern. Check beyond it.](01.35-provide-example.png)

Return to the greeting from [the clear-outcome guide](../01-what-makes-an-outcome-clear/README.md). The rule sheet says “Greet using the full saved name.” On the left, `Maya Chen` becomes `Hello, Maya Chen!`. Both parts of the saved name remain visible. The example also makes the comma, space and exclamation mark explicit, if that exact format matters to the task.

The right-hand paper shows a **counterexample**: a result to reject. It uses the same saved name but drops `Chen`. Labelling it “reject” and saying why matters; an unexplained bad output leaves the worker to guess whether to copy or avoid it. This paired comparison isolates the important difference without needing a longer description of “full.”

In a request, the rule and examples could read:

> In the greeting, show the full saved name, preserving its spelling and order. Keep stored names unchanged. For saved name `Maya Chen`, the greeting should be `Hello, Maya Chen!`. Reject `Hello, Maya!` for that input because it drops part of the saved name. Apply the rule to other names too; do not hard-code this example's name.

The example supplements the outcome and its constraints. It does not replace them. `Hello, Maya!` is correct when the saved name is simply `Maya`; the counterexample rejects a particular input/output pair, not that greeting in every situation.

Models can use patterns supplied in the prompt. You may hear this called **few-shot prompting** when a prompt includes a few demonstrations. Choose examples that represent the variations that matter to your task, rather than many near-identical copies. No fixed number guarantees success. For an ordinary request that is already clear, an extra example may add little. [Examples in prompts](https://developers.openai.com/api/docs/guides/prompt-engineering#few-shot-learning)

The lower card asks a different question: does the rule work beyond the demonstrated name? Its expected greeting keeps all three parts of `Amina Noor Patel`. A change that always prints `Hello, Maya Chen!`, or always keeps exactly two words, could match the target example and fail this case. Keep an additional expected result for your own comparison, then inspect what the agent or changed program actually produces. Also check a one-word name. Varied checks help reveal gaps that replaying one example would miss. [Checking varied cases](https://developers.openai.com/api/docs/guides/evaluation-best-practices#handle-edge-cases)

All pictured greetings are **expected results in a constructed example**, not outputs from an agent run. Passing these cases would still leave other requirements to check, including unchanged stored names. If a saved name can be blank, the pictured examples do not decide the greeting. Agree on that behavior or leave it outside the assignment; do not invent a rule from the sample names. Later guides show how to inspect edits and check actual results.

**Provide an example when it clarifies the intended pattern. State the rule, label what to avoid, and check beyond the example.**

Next, [meet GitHub Copilot](../04-meet-github-copilot/README.md).

[Topic overview](../README.md) · [Supporting research](research.md)
