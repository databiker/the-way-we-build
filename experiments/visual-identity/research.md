# How prompt caching works

Prompt caching saves work the model has already done reading the beginning of an input. Text is split into small pieces called tokens. How the model interprets a token depends on what came before it. The matching beginning is called a prefix. A cache hit means the server found reusable work for that prefix. The answer is generated afresh.

During input processing (prefill), a causal transformer computes attention keys and values for each token at each attention layer. On the first request, the server can save those intermediate arrays at eligible boundaries in the prefix. That is a cache write. Fetching the saved arrays on a later request is a cache read. On a later request with an exact matching prefix, the model can use those saved keys and values to attend to the earlier text without computing them again.

Order matters because a token’s representation can depend on what came before it. Appending a question cannot change how the model processed the preceding document. Changing a question *before* that document can affect the entire document’s representation. The first difference is an upper limit on reuse. Reuse can end earlier because only completed blocks may have been saved. Identical words later in the prompt cannot restore a broken prefix.

In vLLM, the server identifies each full block using its token IDs, the preceding block’s hash and any additional context keys. A change in an early block therefore changes the identifiers of subsequent blocks. This illustrates one implementation. Providers may use different matching rules and block sizes.

Each request still requires a cache lookup, processing of uncached input and fresh output generation. A hit can shorten the wait for the first token. Long answers can still take considerable time. Even an identical prompt can miss if the entry expired or the request reached another machine.

## Primary sources

- [OpenAI’s explanation of KV state, matching and routing](https://developers.openai.com/api/docs/guides/prompt-caching)
- [vLLM’s prefix cache design](https://docs.vllm.ai/en/latest/design/prefix_caching/)
- [vLLM’s hash_block_tokens function](https://docs.vllm.ai/en/latest/api/vllm/v1/core/kv_cache_utils/#vllm.v1.core.kv_cache_utils.hash_block_tokens)

# Prompt caching for an agent

A support agent can process a long policy manual once and answer different questions about it. The provider saves intermediate attention states for the opening sequence of tokens. On a hit, the model skips recomputing that prefix, processes the new question and generates a fresh answer. This can shorten the wait for the first token. Output still costs the usual rate.

Keep tool definitions in stable order, put the manual in a separate early message and append new questions and tool results. A changing timestamp before the manual blocks reuse of everything after the timestamp. A match must reach an eligible cache boundary before the entry expires.

- [OpenAI Responses API](https://developers.openai.com/api/docs/guides/prompt-caching) enables caching by default. For two independent questions on GPT-5.6, mark the end of the manual with an explicit cache breakpoint in both requests. The automatic write can include the first question, which changes on the next request. On GPT-5.6, the minimum is 1,024 visible input tokens. Default 30-minute writes cost 1.25× ordinary input and reads cost 0.1×.
- [Anthropic Messages API](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) requires opting in. Set `cache_control` on the manual’s final block. Claude Sonnet 4.6 requires 1,024 tokens. Five-minute writes cost 1.25×, one-hour writes 2× and reads 0.1×. Rates and minimums vary by model.

Test two questions in quick succession. Check the second response for positive `usage.input_tokens_details.cached_tokens` (OpenAI) or `usage.cache_read_input_tokens` (Anthropic). A cache write alone does not establish that anything was reused. A positive read count confirms some reuse. Compare the count with the prefix length before claiming that the whole manual was reused. At 1.25× per write and 0.1× per read, one write plus one hit saves 32.5% on that fully reused prefix across two calls. This percentage excludes new questions and generated answers. The total bill has a different denominator.
