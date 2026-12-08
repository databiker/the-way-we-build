# Research · Why can the same question get different answers?

[Guide 01.15](README.md)

## Evidence

Verified 2026-12-07. Scope: ordinary autoregressive text generation. No live model experiment is claimed.

- **Selection can vary.** Hugging Face, [Generation strategies](https://huggingface.co/docs/transformers/v5.25.0/generation_strategies), Transformers v5.25.0, “Greedy search” and “Sampling”: greedy decoding takes the highest-probability next token; sampling draws according to token probabilities. Different draws can start different continuations. These are alternative generation procedures, not a claim that every application samples. The underlying input-plus-generated-prefix mechanism is already established in [01.13 research](../03-what-happens-when-a-model-answers/research.md).
- **Controls have limits.** OpenAI, [Create chat completion](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create), `temperature` and `seed`: lower temperature concentrates selection; reproducibility remains best effort even with a seed. These controls depend on model/API support. This does not establish a universal temperature-zero guarantee or promise that ChatGPT exposes these controls.
- **The visible question is not the entire input.** OpenAI, [Text generation](https://developers.openai.com/api/docs/guides/text), “Message roles and instruction following” and “Prompt engineering”: instructions and conversation messages influence output; model snapshots can behave differently. Holding only the typed question fixed does not hold those other inputs fixed.

## Teaching choices and limits

The picture uses the question “What does a language model do?” and two hypothetical replies: “It generates text.” and “A model generates text.” The first-token chances (It 60%, A 30%, other tokens 10%) are invented, sum to 100%, and illustrate selection rather than measured model behavior. Each completed reply requires further token selections; a first-token probability is not the probability of the complete reply or its truth. Leading spaces and tokenizer details are omitted.

Keep temperature and reproducibility as a short qualification in the guide. Do not teach API setup or add an artificial Fabric scenario. Our recommendation is to compare meaning and check consequential facts against evidence; repeated wording alone does not prove correctness. Guide 01.16 develops factual reliability. No material evidence gap remains for this explanation.
