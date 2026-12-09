# How much should I give it to read?

**Guide ID:** 01.14

**Status:** Illustrated draft

You want to know why June deliveries were late. Should you paste the whole year's report, or just June's section? Give the model enough evidence to answer the question—and leave room for it to work with that evidence.

![A sleeping cat introduces “The cat naps.” Three words take five tokens in this example. Below, two equal bars share a 1,000-token limit. Pasting the whole report uses 900 tokens and leaves 100; the June section retains the dates and bridge closure, uses 300 tokens and leaves 700.](01.14-what-is-a-token.png)

A **token** is a piece of text a model reads or writes. In this example, “The cat naps.” has three words but five tokens: *naps* splits into **n** and **aps**, and the period gets its own piece. A **tokenizer** is the program that divides the text. Different tokenizers can split the same text differently; tokens are not a word count. [How text becomes tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

The model's **context window** limits how much information it can work with in one request. In this picture, input and generation share **1,000 tokens**. The input includes the question and app instructions, as well as the report. A real request can also include conversation history, file contents and request formatting added by the app. All of it needs counting. Planning how to share that finite space is a **context budget**. [Context capacity](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

Follow the two bars. The whole report uses **900 tokens**, leaving **100** for generation. Just June's section uses **300**, leaving **700**. Both include the delivery dates and the bridge closure that explains the delay. Setting aside the other months frees **600 tokens** without removing the evidence needed for this question. The same question and instructions are included in both input totals; these are invented counts, not a product limit or a measured request.

“700 left” is available room, not a promised 700-token answer. The model has a separate **output limit**, and an app may set a lower allowance. With reasoning models, some generated tokens can go toward reasoning rather than the visible reply. Those limits still apply when input is shortened. [Generation and reasoning limits](https://developers.openai.com/api/docs/guides/reasoning#allocating-space-for-reasoning)

Now change one detail: the dates are in June's section, but the bridge-closure explanation is in an appendix. Sending only June would save space while losing the answer's cause. Include the relevant appendix too. If your question compares June with July, bring July's evidence as well. The useful choice depends on what the question needs. [Sufficient context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context)

Before sending a long input, check the model and app's limits, allow room for generation, then fit the necessary evidence around it. Use the appropriate token counter when available. If the evidence cannot fit, break the question into smaller parts or retrieve targeted material rather than silently dropping a needed fact. Fitting the request does not establish that the answer is correct.

**Keep the evidence the question needs. Leave room for the answer.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next guide](../05-why-can-the-same-question-get-different-answers/README.md)

[Editable illustration source](source/01.14-composition.json)
