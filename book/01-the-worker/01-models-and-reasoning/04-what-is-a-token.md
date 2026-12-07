# What is a token?

**Guide ID:** 01.14

**Status:** Illustrated draft

![A sleeping cat introduces “The cat naps.” Three words take five tokens in this example. Below, two equal bars show a 1,000-token limit for the question “Why were June deliveries late?” With the whole report, 900 tokens are used and 100 remain for the answer. With just the June deliveries section, 300 are used and 700 remain.](assets/01.14-what-is-a-token.png)

A **token** is a piece of text a model reads or writes. “The cat naps.” has three words. Here *naps* splits into **n** and **aps**, and the period gets a piece of its own. That brings the count to five tokens. [How text becomes tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

**How much of a report should you paste?** Suppose you want to know why June deliveries were late. The June deliveries section gives the dates and explains that a bridge closure delayed the north route. The rest of the report covers other months.

Imagine the model has room for **1,000 tokens**. Your question and the app’s instructions stay the same in both cases.

| What you paste | Tokens used before the answer | Room left for the answer |
| --- | ---: | ---: |
| The whole report | 900 | Up to 100 tokens |
| Just the June deliveries section | 300 | Up to 700 tokens |

Both versions give the model the evidence it needs. Sending the relevant section frees **600 tokens** for the explanation. The model may use fewer, and its own reply limit still applies. [How model limits work](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)

The tool that divides text into numbered pieces is called a **tokenizer**. It handles code too. With the same tokenizer, `cat.sleep()` becomes `cat`, `.sleep` and `()`. Different models can split the same text in different places. [Examples of how text splits](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken)

[Topic overview](README.md) · [Supporting research](research/01.14-what-is-a-token.md) · [Next guide](05-why-can-the-same-question-get-different-answers.md)

[Editable illustration source](assets/01.14-composition.json)
