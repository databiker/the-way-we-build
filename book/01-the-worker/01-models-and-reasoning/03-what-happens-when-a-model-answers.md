# What happens when a model answers?

**Guide ID:** 01.13

**Status:** Illustrated draft

![Three stages of text inference. A supplied passage, “The cat sat on the mat,” and question, “What did the cat sit on?”, enter a trained model. It estimates possible next tokens; A is selected. The reply grows from A to A mat to A mat. A return arrow includes the generated token in the next step. Weights stay unchanged; token boundaries are illustrative.](assets/01.13-what-happens-when-a-model-answers.png)

When you ask a trained language model a question, it uses what it learned during training to generate a response. This is called **inference**.

Imagine supplying the sentence “The cat sat on the mat” along with the question “What did the cat sit on?” The application prepares the input for the model, including any supplied instructions and information. The model reads it as tokens (small pieces of text) and calculates a probability distribution over possible next tokens. A generation procedure selects one, appends it to the input sequence, and repeats using the original input and what has been generated so far. The answer builds up, piece by piece: “A” → “A mat” → “A mat.” Generation ends when a stopping condition is met, such as an end-of-sequence token or a length limit. The picture shows a simplified example, not a recorded model run; actual token boundaries depend on the model.

[How autoregressive text generation works](https://huggingface.co/docs/transformers/en/llm_tutorial) · [A worked chat-model inference example](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html)

Now change the supplied sentence to “The cat sat on the chair.” The same trained model can produce a different answer because its input changed, not because it was retrained. Ordinary inference uses the trained numerical weights without updating them. It does not automatically retrieve the correct answer from a database or verify that what it generates is true. An application can supply additional information or tools; those are separate capabilities.

[Using a trained model without gradient updates](https://openai.com/index/language-models-are-few-shot-learners/)

**Training changes the weights. Inference uses them to generate a response conditioned on the input.**

[Topic overview](README.md) · [Supporting research](research/01.13-what-happens-when-a-model-answers.md) · [Next: What is a token?](04-what-is-a-token.md)

[Editable illustration source](assets/01.13-composition.json) · [Shared storybook kit](../../../design/storybook/README.md)
