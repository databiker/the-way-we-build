# Evidence for the explanation

The reviewer can reopen these primary sources. Checked 13 December 2026.

- **W** · [OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state). The context limit covers tokens used by input and generated output. Some models also count internal reasoning. A separate output cap can apply.
- **T** · [OpenAI, Function calling](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow). An application can supply tools, receive a request, run a tool and include the result on the following call.
- **C** · [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). Context selection, just-in-time retrieval and compaction. Summaries may lose details. Products differ in what they carry forward.
- **A** · [Liu et al., Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/). In the authors’ tasks, changing where evidence appeared affected performance for several models. No universal placement rule follows.
- **D** · [Anatomy of Context](../../guides/anatomy-of-context/). Existing artwork and definitions. This is an illustration of W, T and C. It supplies no independent experimental result.
- **R** · [Three fresh readings](inputs/) use identical review instructions and the same excerpt, varying only the supplied brief in the task files. The reviewers asked for the missing brief, judged the opening partly aligned, then judged it aligned. Each reviewer received one file. No general success rate follows from three observations.

The token budget and conversational follow-up illustrate possible inputs. Only R records actual AI reviews. We cannot inspect the provider’s entire internal request.
