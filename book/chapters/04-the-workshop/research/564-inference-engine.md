# [What is an inference engine?](https://github.com/databiker/the-way-we-build/issues/564)

An **inference engine** is software that runs a trained model on new input. Training adjusts the model’s numerical parameters, called weights, as it learns from examples. Ordinary inference uses those weights without changing them.

For text generation, the engine feeds the model a sequence of token IDs, numbers representing pieces of text. The model scores possible next tokens. A **decoding** rule picks the highest-scoring token or samples from probabilities derived from the scores. Each selected token extends the sequence for the next prediction. Generation repeats until a stopping condition such as a length limit applies. The engine can turn the resulting IDs back into text.

[The vLLM paper](https://arxiv.org/pdf/2309.06180) shows how the engine handles several requests together. Processing a prompt produces the first prediction and saves intermediate results in a **key-value cache**. At each subsequent step, vLLM looks up the saved values for that sequence so the model can reuse them.

In [vLLM’s offline tool example](https://docs.vllm.ai/en/stable/examples/tool_calling/chat_with_tools_offline/), the first `llm.chat` produces text. The surrounding script parses it with `json.loads`, calls a function, adds the result to the conversation and calls `llm.chat` again. This **agent loop** passes tool results between requests. A token limit can cut the first message short, so check that the arguments are complete and valid before running the tool.

**Proposed check** for vLLM as of December 15, 2026. Run `llm.generate` twice with the same model and short prompt, leaving more than four tokens free in the context window. Set [`ignore_eos=True`](https://docs.vllm.ai/en/stable/api/vllm/sampling_params/) to ignore the end token, disable other stops and vary only `max_tokens` from 1 to 4. Expect one generated token ID, then four. Both should report [`finish_reason="length"`](https://docs.vllm.ai/en/stable/api/vllm/v1/engine/). That reason alone is ambiguous because reaching the total context limit produces it too.
