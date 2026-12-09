# Research · How much should I give it to read?

[Guide 01.14](README.md)

## Evidence

Verified December 7, 2026. The two text splits below count the literal strings, including punctuation and spaces.

- **Text and budgets.** OpenAI, *Understanding and counting tokens*, sections “Understand how text becomes tokens,” “Count plain text” and “Stay within model limits.” Tokens can include word fragments, punctuation and spaces. Input and generated tokens occupy the context window, and there is a separate output limit. A full request may include message formatting and other inputs. For reasoning models, internal reasoning tokens can also use output space. The counts below describe just the two printed strings. [OpenAI Help Center](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)
- **Token boundaries.** OpenAI Cookbook, *How to count tokens with tiktoken*, sections 4 and 5. Each token ID can be decoded to bytes. Boundaries, IDs and sometimes counts change with the encoding. These examples use ASCII so each piece can be displayed directly. [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken)

## Exact splits used in the guide

Ran `tiktoken` 0.14.0 with `get_encoding("cl100k_base")`, called `encode` on each plain-text string and inspected each ID with `decode_single_token_bytes`. The byte strings below preserve the leading spaces.

| Text | Token IDs in order | Decoded token bytes in order |
| --- | --- | --- |
| `The cat naps.` | `791, 8415, 308, 2690, 13` | `b'The', b' cat', b' n', b'aps', b'.'` |
| `cat.sleep()` | `4719, 11365, 368` | `b'cat', b'.sleep', b'()'` |

## Worked report comparison

The report and its June delivery details are fictional. The 1,000-token window and the two input totals are illustrative. Both totals include the same question, app instructions and message formatting. Only the pasted report text changes. At that window size, 1,000 − 900 = 100 and 1,000 − 300 = 700. Removing 600 tokens of unrelated material leaves 600 more positions for generated tokens. The guide describes available room. A separate output limit, internal reasoning or an earlier stopping point can reduce the visible answer.

## Combined token/context-budget pilot · 8 December 2026

The combined draft tests P09 from the [Worker editorial critique](../../../../docs/reviews/the-worker-editorial-critique.md). It retains the exact original 01.14 illustration and its 1,000/900/300 arithmetic. No image or composition source was regenerated, edited or re-exported. [Guide 01.23 research](../../02-context-and-memory/06-what-is-a-context-budget/research.md) remains the source for the original budget explanation; its guide and artwork remain unchanged as the comparison baseline.

### Verified foundations

Reopened the following primary sources on 2026-12-08; no model-specific context size or fixed reasoning reserve is taught.

- **Units and full input — 01.14:** OpenAI, [Understanding and counting tokens](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens), “Understand how text becomes tokens” and “Count tokens before sending a request.” Tokenization depends on encoding; complete input can include request structure and app-added information. The original exact string split above is retained, not newly measured. The separate `cat.sleep()` example is omitted from reader copy because the word/piece contrast already establishes the unit; the evidence stays here.
- **Capacity — 01.14/01.23:** OpenAI, [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window), “Managing the context window” and “Managing context for text generation.” Input and generation share finite capacity; maximum output is distinct. The draft's budgeting term describes an allocation plan, not a product setting. Its small numbers remain hypothetical.
- **Generation allowance — 01.14/01.23:** OpenAI, [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning#allocating-space-for-reasoning), “Controlling costs” and “Allocating space for reasoning.” Counted generation can include non-visible reasoning, and an output cap can bind before remaining context is exhausted. No universal proportion or reasoning cost is asserted. The API field name and endpoint-specific status handling are omitted from the beginner explanation, not contradicted.
- **Evidence sufficiency — 01.14/01.23:** Anthropic Engineering, [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context), 2025-09-29, “The anatomy of effective context,” especially the distinction between minimal and short. The appendix and changed-question examples are our teaching cases; no source claims that their invented allocations improve accuracy.

### Teaching brief

The reader knows a model generates a reply from supplied information. They need to decide what to include in a long request. The retained cat establishes the counting unit quickly; the two bars explain the capacity tradeoff. The bar labels give the reader a test. If the closure moves to the appendix, the June dates still answer when. What changes when someone asks why? A reader can identify the one sentence to restore. Separate output and reasoning limits qualify what the yellow room can support. Retrieval mechanics, compaction, persistent memory, API controls and model rankings can wait.

The original picture answers the capacity decision without illustrating every output-limit detail. The prose supplies those limits; the image's “left for the answer” is an upper bound, not a promise. The title matches the original illustration and the preceding guide’s link. The opening question connects the count to a real choice about what to paste.

### Publication revision · 9 December 2026

Rechecked the OpenAI token, context and reasoning references above and the Anthropic article. The specific northbound detour and the move to the appendix are invented. The two illustrated totals stay fixed for the picture. The second case independently assumes 300 tokens for the complete log request and another 100 for the note. A 1,000-token window leaves 700 or 600. Both exceed the 200-token cap, so retaining the note costs zero available output tokens. This conclusion depends on the stated cap and headroom. The output example assumes a cap of 200 generated tokens, 50 counted reasoning tokens and no other generated overhead. The visible ceiling in that example is min(700, 200) − 50 = 150. It makes no prediction of actual reasoning cost.

Guide 01.14 introduces counting, allocation and evidence together. The original 01.23 page remains available for its longer worked allocation with instructions, history and retrieved material. Both canonical paths, titles and illustrations remain intact. The [pilot record](../../../../docs/reviews/token-context-budget-pilot.md) separates the earlier comparison from this revision.
