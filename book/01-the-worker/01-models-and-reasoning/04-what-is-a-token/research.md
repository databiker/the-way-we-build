# Research · What is a token?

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
