# Giving the model time to think

**Guide ID:** 01.03

**Status:** Illustrated draft

![The same model receives Ava $20, Ben $30, Mia $40 and a reported total of $60. Less reasoning calculates a $90 sum and $30 difference; more reasoning considers filters, missing rows and an old report. Both paths still lack the report definition needed to check the cause.](01.03-giving-the-model-time-to-think.png)

What changes when you give the same model more time to think? On supported models, **reasoning effort** controls how much computation the model can use before answering. It may help with comparing alternatives or working through dependent steps. Higher effort does not guarantee a better answer. [Thinking and reasoning](https://code.visualstudio.com/docs/agents/concepts/language-models#thinking-and-reasoning)

Start at the ledger on the left. Ava's $20, Ben's $30 and Mia's $40 add to $90, while the report says $60. Both paths receive the same question and the same figures, using the same model. The upper path calculates the $30 difference. The lower path considers possible causes: a filter, an omitted row or an old report. These are constructed reasoning paths, not recorded model outputs. They show what additional work could involve, not steps that a particular effort setting will reliably produce.

Follow both arrows to the folder on the right. The report filter is still unknown. Excluding Ben would produce $60, but the figures do not prove that this is the report's intended rule. A stale report or another selection could also explain the difference. More calculation cannot establish which explanation matches the actual report. Supply its authoritative definition, then check the explanation against it. The distinction is between using available evidence more thoroughly and obtaining evidence that was absent.

Reasoning can consume generation tokens before the final answer; a longer visible reply is not proof of better reasoning. A reasoning summary is not necessarily the model's full internal reasoning. Check the result against the task's requirements and evidence. [Thinking tokens and review](https://code.visualstudio.com/docs/agents/concepts/language-models#thinking-tokens)

Start with your application's recommended default. Available effort levels and defaults vary by model and provider; adaptive reasoning can let the model vary its effort with the request. In VS Code, supported models expose effort configuration, but no single set of levels applies to every model. More effort can increase time and token usage, so a straightforward question may gain little from it. [Effort controls and defaults](https://code.visualstudio.com/docs/agent-customization/language-models#configure-thinking-effort-and-context-size)

For a difficult investigation, trying more effort is a reasonable next step when the needed facts are already available. To compare fairly, hold the model, question, supplied information and surrounding setup fixed; record the settings and check each result. If the missing ingredient is a project rule, obtain that rule. Waiting longer cannot make an unsupported guess authoritative. No live comparison is required to follow this example, and no performance results are claimed.

**More thought is not more information.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next: How can a worker break down a hard problem?](../10-how-can-a-worker-break-down-a-hard-problem/README.md)
