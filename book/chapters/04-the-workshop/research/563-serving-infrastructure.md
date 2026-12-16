# [What is model-serving infrastructure?](https://github.com/databiker/the-way-we-build/issues/563)

Model-serving infrastructure is the hardware and software that take requests and run a trained model to make predictions. In [vLLM 0.10.2](https://docs.vllm.ai/en/v0.10.2/design/arch_overview.html), an application can send text through an API. The inference engine converts the text to tokens, runs the model using its learned weights and streams generated text back. A graphics processing unit (GPU) accelerates the work by performing many calculations in parallel.

At each step, a scheduler chooses which requests to process together in a batch. One batch can process part of a new prompt while predicting the next token of an ongoing reply. Each request needs space for a key-value cache, which saves attention calculations from earlier tokens for reuse.

In [Figure 1 of the vLLM paper](https://arxiv.org/pdf/2309.06180), the weights of a 13-billion-parameter model occupy 26 GB of a 40 GB GPU. Even when the weights fit, [vLLM can pause requests](https://docs.vllm.ai/en/v0.10.2/configuration/optimization.html) and recompute discarded state if the cache fills. Splitting the weights across GPUs frees space per device. Adding copies of the model lets several batches run in parallel.

An agent harness coordinates work across model calls. With a [Claude client tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview), the harness runs the requested operation and sends its result back in another call. Anthropic also runs some tools inside a single API request, so timing that request alone cannot isolate inference.

**Proposed check.** Replay the same `tool_use` response twice. Delay the local tool by one second on the second run. Expect the interval from receiving `tool_use` to sending `tool_result` to grow by about one second. Adding GPUs cannot shorten that wait between calls.
