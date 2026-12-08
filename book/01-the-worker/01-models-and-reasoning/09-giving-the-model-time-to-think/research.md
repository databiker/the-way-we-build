# Research · Giving the model time to think

[Guide 01.03](README.md)

**Verified:** 2026-12-08. Current official Microsoft pages opened and relevant sections read; both pages report 2026-12-02. No live effort comparison was conducted.

## Evidence

- **What effort changes.** Microsoft, [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#thinking-and-reasoning), “Thinking and reasoning,” “Thinking effort” and “Thinking tokens.” Supported models can use additional computation before answering, useful for comparing alternatives and dependent steps. Higher effort can help complex tasks but does not guarantee higher quality; a simple question may gain only time and cost. Some generation is spent on reasoning rather than the final answer; a visible summary need not expose the full reasoning. These are documented mechanisms and selection heuristics, not independent measured performance across current model generations. No fixed elapsed time, multiplier, universal effort level or quality ranking is taught.
- **Available controls and defaults.** Microsoft, [AI language models in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models#configure-thinking-effort-and-context-size), “Configure thinking effort and context size”; also the conceptual page's “Thinking effort.” Support, levels and defaults vary by model/provider. VS Code recommends defaults and enables adaptive reasoning where supported, allowing the model to vary its effort with the request. Additional thinking tokens can increase usage. The guide teaches a choice, not a click-by-click interface: no screenshot is needed and no learner account availability is promised. Configuration practice belongs later.
- **Computation cannot establish an unavailable project fact.** Microsoft, [Understand language models](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work), “How language models work” and “Context window.” A response uses learned patterns and current input. Training does not automatically contain a current codebase; relevant information must be supplied or retrieved. Extra reasoning does not itself retrieve an absent report definition. This last sentence is our scoped inference from the documented separation of reasoning and supplied context; tools and context assembly are later concepts. Guesses may happen to be correct, but cannot establish which project rule is authoritative. Results still need review.

## Teaching example and limits

The constructed shared input is Ava $20, Ben $30, Mia $40 and a reported total of $60. The supplied rows sum to $90, with a $30 difference. An exclusion involving Ben is one possible explanation, but multiple rules or data problems could produce the same discrepancy. Neither the report filter nor its definition is supplied. No unique cause follows from the inputs. Lower/more reasoning panels illustrate a short calculation versus considering alternative explanations; they are not measured model answers or a guarantee that effort yields those exact steps. More reasoning can use existing evidence more thoroughly without creating new observations.

The reader can compare effort while holding the model, prompt and supplied information fixed, then check the result. A live comparison would also need equivalent application instructions, tools, permissions and starting state; one response would not establish a reliable general improvement. This guide requires no live exercise and reports no timing, usage or correctness experiment. The earlier door/model exercise ideas remain unobserved background; no account access or actual results were established.

## Scope and alignment

01.02 owns choosing between models; this guide holds the model fixed to explain effort. 01.17 owns decomposition and 01.18 owns asking rather than guessing. Context and memory follow in their own topic. The illustration's missing report rule supplies a reason to learn how models receive project information, without teaching retrieval or the tool loop here. No neighbor requires a scope change.

## Shared evidence

- [Meet the model](../01-meet-the-language-model/research.md)
- [Choose the right model](../08-choose-the-right-model/research.md)
