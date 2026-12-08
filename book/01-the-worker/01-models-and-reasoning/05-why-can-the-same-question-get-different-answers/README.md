# Why can the same question get different answers?

**Guide ID:** 01.15

**Status:** Illustrated draft

![The same question, “What does a language model do?”, leads to possible next tokens: It 60%, A 30%, and other tokens 10%. These probabilities are invented. Run 1 selects It and continues “It generates text.” Run 2 selects A and continues “A model generates text.” Both replies grow one token at a time.](01.15-different-answers.png)

Ask the same question twice and you may get different wording. A model can assign a chance to several possible next tokens. **Sampling** selects from those possibilities using their probabilities, so the most likely token need not win every time. [How sampling works](https://huggingface.co/docs/transformers/v5.25.0/generation_strategies#sampling)

Follow the two arrows in the picture. One run starts with **It**; another starts with **A**. Each reply then grows token by token, using what has already been written. The model generates a continuation from each new starting point. Here, both replies express the same idea. The numbers are invented chances for the **next token**, not scores for whether the answer is true.

Sampling is one cause of variation. The same typed question may also come with different conversation history or app instructions, or reach a different model version. [What shapes a response](https://developers.openai.com/api/docs/guides/text#message-roles-and-instruction-following)

Some applications expose **temperature**, a setting that adjusts how strongly selection favors likely tokens. Lower values generally reduce variation where supported. Choosing the highest-probability token at every step is called **greedy decoding**. Neither a setting nor a repeatability control is a universal promise of identical replies across systems and updates. [Generation methods](https://huggingface.co/docs/transformers/v5.25.0/generation_strategies#greedy-search) · [Controls and limits](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)

**Compare the meaning, not just the wording.** If two answers disagree about an important fact, check the evidence. Getting the same answer twice does not establish that it is correct.

[Topic overview](../README.md) · [Supporting research](research.md) · [Next guide](../06-why-can-a-model-sound-right-and-still-be-wrong/README.md)
