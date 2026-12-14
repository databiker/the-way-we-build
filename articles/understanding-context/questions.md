# Understanding Context

[Article #661](https://github.com/databiker/the-way-we-build/issues/661) · Source snapshot, 14 December 2026 · [Research record](research/README.md)

**What information can a model use on a given call? When will a bigger window help? What should an engineer change and how could they tell whether it worked?**

This commission combines 27 questions. Keep the requested comparisons intact, especially changing the time of delivery in #398 and independently changing capacity and supplied material in #431. Separate what is available, retrieved, supplied and used. Explain what the harness controls and where evidence ends.

The source links retain each issue’s full history. The excerpts below preserve the question, objective and requested reader comparisons. Repeated editorial directions and lists of starting references stay on the issues. Chapter continuity belongs to the optional Copilot walkthrough. This article can be read on its own.

Prior evidence includes [#660](https://github.com/databiker/the-way-we-build/issues/660), the [architecture investigation](../../research/context-engineering/README.md), the [existing explanation](../../lessons/context-window/illustrated-lesson/README.md) and [Anatomy of an Agent Harness](../../guides/anatomy-of-an-agent-harness/README.md).

## [#438](https://github.com/databiker/the-way-we-build/issues/438) What is available context?

Explain the distinction between information accessible in an agent's environment and information actually supplied to the model. Cover repository files, skill catalogs, references and tool-accessible resources; explain why availability does not imply awareness or token consumption.

## [#439](https://github.com/databiker/the-way-we-build/issues/439) What is loaded context?

Explain what actually enters a model's context window, including instructions, work orders, retrieved files, skill instructions and tool results. Explain token budget, ordering, relevance and the difference between accessible and loaded information.

## [#442](https://github.com/databiker/the-way-we-build/issues/442) How does prompt engineering relate to available and loaded context?

Explain what a prompt is, how it becomes loaded context, and how prompt engineering relates to the broader discipline of context engineering. Distinguish prompts from other context such as conversation history, retrieved documents, skill instructions and tool results. Explain how a prompt can direct an agent to discover and retrieve available context without loading everything upfront. Build on #438 and #439 rather than duplicating them.

## [#451](https://github.com/databiker/the-way-we-build/issues/451) How does context influence model behavior?

Explain how changing input context changes next-token probabilities and subsequent actions without changing learned weights. Distinguish influence from enforcement and connect to #446–#447.

## [#505](https://github.com/databiker/the-way-we-build/issues/505) What happens when the context window fills up?

Explain input/output budgets, truncation, errors, compaction and retrieval strategies; show how different harnesses may respond.

## [#512](https://github.com/databiker/the-way-we-build/issues/512) Does tool selection consume context?

Explain tool definitions, token accounting, discovery and provider differences.

## [#576](https://github.com/databiker/the-way-we-build/issues/576) Does the model understand everything in its context window?

Distinguish access from effective use, retrieval, reasoning and instruction adherence; examine empirical evidence.

## [#577](https://github.com/databiker/the-way-we-build/issues/577) Is context window size the same as effective context capacity?

Distinguish advertised token limits from measured performance across lengths, positions and tasks.

## [#431](https://github.com/databiker/the-way-we-build/issues/431) What changes when I choose a larger context window?

More room sounds better. When will it help, and what will stay the same?

**What to work through**

Use #403 and #404. Keep the source and request fixed, vary capacity where supported, then vary what is actually supplied. Separate available space from information used. Record speed, quality and usage only where measured.

**Try it with a reader**

Ask what a larger window can do for a missing source. Then show a source that was cut short and ask what to try first.

## [#586](https://github.com/databiker/the-way-we-build/issues/586) What is context rot?

Explain empirical degradation as context grows, including distractors, position and task dependence; distinguish from stale knowledge.

## [#587](https://github.com/databiker/the-way-we-build/issues/587) What is context pollution?

Explain irrelevant, misleading, redundant or conflicting material and its effects on token budget and behavior; distinguish informal terminology from established findings.

## [#589](https://github.com/databiker/the-way-we-build/issues/589) Can too much context reduce performance?

Explain distractors, effective capacity and empirical comparisons controlling for context length and relevance.

## [#398](https://github.com/databiker/the-way-we-build/issues/398) What reaches the model along with my request, and does the order matter?

Is everything in the chat or project already in front of the model? Who chose what went in first? Can I reorder what it reads?

**What to work through**

Pick up the first request from #424. Show its ingredients in ordinary language. Carry the same request forward into #425 when it asks for a file.

Show what one model request can contain before the first answer, then what changes after a file read. Introduce context engineering here. Distinguish events over time, position within one input and priority when instructions conflict. Mark the difference between a reconstructed request and one captured directly. Cover the consequences of bringing in irrelevant material too early.

**Try it with a reader**

Give a reader a rule that arrives after a proposed change. Ask which decision it could have affected. Move the rule earlier, hold everything else fixed and ask what they can influence, what they cannot guarantee and how they would test it.

## [#449](https://github.com/databiker/the-way-we-build/issues/449) How can I control the position of context?

Explain practical control over ordering and placement of instructions, messages, retrieved material and tool outputs. Show what engineers can control through APIs, harness templates and assembly policies, and what may be hidden or fixed by a coding agent. Explain position effects, instruction hierarchy and the limits of universal placement advice.

## [#450](https://github.com/databiker/the-way-we-build/issues/450) How can I control when context is loaded?

Explain controlling context delivery across an agent execution loop: initialization, skill discovery and activation, just-in-time retrieval, tool feedback, phase boundaries, and compaction. Show actual mechanisms for controlling timing through harness orchestration, hooks where supported, and explicit retrieval. Distinguish timing from token position, and advisory instructions from enforceable sequencing.

## [#453](https://github.com/databiker/the-way-we-build/issues/453) Does the order of context matter?

Explain positional effects, instruction hierarchy, evidence such as Lost in the Middle, and limits of generalization across models and tasks. Focus on why order matters; cross-reference #449 for practical controls.

## [#454](https://github.com/databiker/the-way-we-build/issues/454) Does the timing of context loading matter?

Explain why information must be present at the inference step where it can influence a decision, and how later retrieval affects subsequent steps rather than past actions. Distinguish timing from position; cross-reference #450 for practical controls.

## [#455](https://github.com/databiker/the-way-we-build/issues/455) How does context get loaded?

Explain mechanisms including automatic injection, explicit selection, retrieval, agent-directed file and skill loading, tool feedback and compaction. Trace actual inputs through the harness into model requests; connect to #438–#441.

## [#456](https://github.com/databiker/the-way-we-build/issues/456) What is context assembly?

Explain how a harness constructs model input at each inference step from instructions, messages, retrieved information, tool results and other sources. Show actual message structure, selection, ordering, token budgeting and repeated assembly throughout an agent loop. Distinguish assembly from individual loading mechanisms.

## [#489](https://github.com/databiker/the-way-we-build/issues/489) How do you inspect what context an agent actually receives?

Explain inspecting assembled model requests, message roles, loaded skills, retrieval results, token counts, ordering and compaction across inference calls. Distinguish available from loaded context, recorded evidence from inference about behavior, and provider visibility limits. Address secret redaction and sensitive data retention.

## [#504](https://github.com/databiker/the-way-we-build/issues/504) What is context compaction?

Explain summarization and other context reduction mechanisms, triggers, information loss, verification and provider differences.

## [#529](https://github.com/databiker/the-way-we-build/issues/529) What is context isolation?

Explain separate context windows and execution scopes, information transfer, isolation limits and costs.

## [#590](https://github.com/databiker/the-way-we-build/issues/590) What is context compression?

Compare summarization, selective retrieval and other compression methods; explain information loss and evaluation.

## [#592](https://github.com/databiker/the-way-we-build/issues/592) What is just-in-time context retrieval?

Explain deferred retrieval of information at decision points, discovery, tool calls and timing; show practical mechanisms and tradeoffs.

## [#457](https://github.com/databiker/the-way-we-build/issues/457) Influence versus enforcement: how do we control agent behavior?

Distinguish probabilistic influence through context from programmatic enforcement through permissions, hooks, schemas and execution gates. Show actual mechanisms and clarify that controls only guarantee the properties they enforce.

## [#458](https://github.com/databiker/the-way-we-build/issues/458) Why is context engineering an empirical discipline?

Explain why plausible instructions are hypotheses rather than proof of effectiveness. Show the design, experiment, observation, measurement and iteration loop, including repeated trials, controlled comparisons and representative work orders.

## [#459](https://github.com/databiker/the-way-we-build/issues/459) How do we measure the effectiveness of context?

Explain how to evaluate whether a context change improves desired behavior using baselines, repeated trials, task success, compliance, cost and failure modes. Show a practical controlled evaluation that changes one context variable and reports uncertainty and tradeoffs.
