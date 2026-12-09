# What is a token?

**Guide ID:** 01.14

**Status:** Illustrated draft

You want to know why June’s deliveries were late. You have a year’s worth of reports. How much should you give the model to read?

![In this example, “The cat naps.” has three words and five tokens. The whole report uses 900 of 1,000 tokens and leaves 100. The June section includes the dates and the bridge closure. It uses 300 tokens and leaves 700.](01.14-what-is-a-token.png)

A [**token**](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens) is a piece of text a model reads or writes. Look at the sleeping cat. “The cat naps.” has three words. Here’s how one **tokenizer**, the program that splits the text, turns them into five pieces.

`"The"` · `" cat"` · `" n"` · `"aps"` · `"."`

The quotes mark the edges of each piece. Notice the space before **cat** and the one before **n**. Even the period gets a token. [Another tokenizer](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken) can split the same sentence differently.

## How much room is left?

Each bar shows the same [**context window**](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window), the space available for one request and the model’s response. Imagine it holds **1,000 tokens**.

The whole report takes the input to 900 tokens, leaving 100. Send just June and the input drops to 300, leaving 700. Both totals already count the question and the app’s instructions. In a real request, conversation history and formatting the app adds can take space too. Use the app’s count when it offers one.

Planning how to share that space is a **context budget**. The model or app can also set a separate [output limit](https://developers.openai.com/api/docs/guides/reasoning#allocating-space-for-reasoning). Even with 700 tokens free, a cap of 200 would allow at most 200 generated tokens. If 50 go to internal reasoning, at most 150 remain for the reply you see.

## What did you leave out?

Look beside the lower bar. June’s section includes both the dates and the bridge closure. The report says the closure forced the northbound trucks to detour. You can leave out eleven months and still explain the delay.

Now imagine the dispatcher put that one sentence in the appendix. The June log still lists every late delivery. It can answer **when**. Can it answer **why**?

Suppose the log and your question, including the app’s instructions, come to 300 tokens. Adding the dispatcher’s note costs another 100. That leaves 600 tokens free instead of 700. With the same 200-token output limit, how much room for the reply did you give up?

**None.** Either way, the model can generate up to 200 tokens. Only one version gives it the reason for the delay.

Keep the dates and the note. If they won’t fit, trim something else or split the task. Before you cut a passage, ask **“Could I still answer the question from what’s left?”**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next guide](../05-why-can-the-same-question-get-different-answers/README.md)

[Editable illustration source](source/01.14-composition.json)
