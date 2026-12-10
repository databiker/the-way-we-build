# Anatomy of Context

**Context** is the information a model receives for one response. The green desk shows the difference between three things that are easy to confuse. Its surface has a fixed size, its contents can change with every request, and the cabinet can hold far more than the desk.

![A robot studies five objects on a green desk. A gold flower traces a passage back to the filing cabinet. Below, a ruler shows capacity, a bundle shrinks into a summary, and a tool result loops back into the next request.](anatomy-of-context.png)

## What the model receives

The **harness** is the software around the model. It assembles the request. Your message is one part of what it can put on the desk.

| On the desk | Role in the request |
| --- | --- |
| Sealed scroll · Instructions | Set priorities, constraints and expectations for the response. |
| Note and quill · User message | State the current goal and supply any material included with it. |
| Tied bundle · History | Carry earlier messages, decisions and summaries forward. |
| Blueprint · Tool definitions | Describe available actions and the arguments each accepts. |
| Flowered page · Evidence | Supply material the model can examine, including passages, images and tool results. |

## From storage to context

The blueprint describes a tool. The harness can run it. The page shows what came back. **Those are three separate pieces of the architecture.** A model can request a search before it has seen any search results.

Follow the gold flower. The folder stays in the cabinet while a copy of a passage reaches the desk. In **retrieval-augmented generation (RAG)**, retrieved material becomes part of the input the model uses to generate a response. The application can search before the first request, or the model can ask it to search during a later step.

Saved memory works across the same boundary. A stored note can outlive a conversation. For the model to use that note directly, the application must include it or a representation of it in the request.

## What changes between requests

The model can answer directly or request a tool. When it requests a tool, the harness checks permissions, runs the allowed action and carries the result into the next request. That return arrow is where the desk changes.

The harness can also change what stays on the desk. **Retrieval** brings information in. **Compaction** can replace a long exchange with a short summary. A summary may preserve a decision while dropping the exact wording that led to it. Keeping a reference to the original lets the agent retrieve that detail again.

## Capacity and attention

The **context window** is the limit for a single request, measured in tokens. Tokens are units of data the model processes, such as pieces of words. Input and generated output share space, including internal reasoning tokens on models that count them toward the window. The ruler illustrates capacity, with no fixed split.

What fits and what the model uses well are separate questions. In *Lost in the Middle*, researchers moved relevant information within long inputs. Several models performed worse when the evidence appeared in the middle, even though the evidence was present throughout the experiment.

**Context engineering** means deciding what to put on the desk, what to keep within reach and what to carry forward as the work changes.

## Sources

- [Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) covers retrieval, compaction and persistent notes.
- [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) distinguishes tool definitions, calls and results.
- [OpenAI · Conversation state](https://developers.openai.com/api/docs/guides/conversation-state) explains token limits across requests.
- [Liu et al. · Lost in the Middle](https://arxiv.org/abs/2307.03172) reports the experiments on evidence placement.
