# Understanding Context · Research

[Article #661](https://github.com/databiker/the-way-we-build/issues/661) · [27 original questions](../questions.md) · 14 December 2026 · Stage 1 of 7

**What would a larger window actually fix?** We tested two ways a passage can disappear before the next model call. Both produced byte-for-byte identical request content. In one case increasing the space for the tool result restored the passage. In the other, even unlimited space would have left it out.

[Inspect the four runs](#four-runs-with-the-same-question) · [Compare the studies](#when-does-more-room-help) · [Open evidence gaps](#what-remains-unmeasured)

This record separates published measurements, product documentation, prior work and a new offline experiment. It awaits review. Synthesis and article writing have yet to begin.

## What information can shape a response?

Questions · #438 #439 #442 #451

**Mechanism.** A language model assigns probabilities to possible continuations of an input. In a generative transformer, attention lets representations of earlier tokens contribute to later predictions. Holding the trained parameters fixed, changing the supplied sequence can change the distribution of the next token. Each generated token in turn affects subsequent predictions. A change can propagate all the way to a proposed tool call. The same output can also occur under two different inputs. See Google’s [language modeling overview](https://developers.google.com/machine-learning/crash-course/llm) and [transformer explanation](https://developers.google.com/machine-learning/crash-course/llm/transformers).

**Distinctions to preserve.** These are operational definitions for this investigation. Different products use “context” for several of these states.

| State of a source | What would establish it? | What remains open? |
| --- | --- | --- |
| Available | The environment exposes the source through a permitted interface. | Whether anyone asked for it. |
| Retrieved | A tool actually returned the passage or record. | Whether the harness kept it for the next call. |
| Supplied | The inspected call includes the passage, in the representation visible at that boundary. | Provider-side changes beyond that boundary and whether the passage affected the response. |
| Influential | Repeated, controlled changes to the passage change a measured outcome. | Which internal computation produced a particular answer. |

A path or catalog entry consumes space if included. Its presence supplies only the information in that entry. A prompt can request a search. The harness still determines what operations are available, which results return and how much survives. [Anthropic’s context engineering article](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) treats prompt design as one part of selecting and maintaining the input over many calls. The [Agent Skills integration guide](https://agentskills.io/client-implementation/adding-skills-support) shows a concrete separation between an initial catalog, activated instructions and supporting resources.

## What consumes the window?

Questions · #505 #512 #576 #577

[OpenAI’s conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state) and [Anthropic’s window accounting](https://platform.claude.com/docs/en/build-with-claude/context-windows) describe a per-request token limit. A token is a unit produced by a model’s tokenizer. Counting characters, words or visible chat bubbles cannot establish the billed or occupied token count.

For an API with a shared input and generation budget, an upper bound on generation is the smaller of the output cap and the window remaining after counted input. Reasoning can use some of that generation allowance. Count it once. A token already counted as part of output must not be added again as a separate total. The exact rules for returning prior reasoning vary by model and API.

| Material | What to inspect |
| --- | --- |
| Instructions, selected history, attachments and the current request | Use the actual request, including summaries and resolved references. A saved conversation can contain much more. |
| Tools | [Tool schemas and descriptions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) cost input space when sent. An assistant’s proposed call is output. A result sent back on the next call becomes input. [Deferred discovery](https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-tool-context) can trade one lookup for fewer up-front schemas. |
| Counts across calls | If the same prefix is supplied on ten calls, cumulative input counts can include it ten times. For occupancy inspect one call. Keep cached subsets and session totals in their own units. The specific colors and counters in [#403](https://github.com/databiker/the-way-we-build/issues/403) still need a client-specific key. |

**A documented count.** Anthropic’s [basic token-count request](https://platform.claude.com/docs/en/build-with-claude/token-counting) shows a system message and one user message yielding 14 input tokens. That is a provider example. The endpoint estimates a structured request and the count depends on the model. We did not send a paid request.

**Overflow has several meanings.** The [Responses API truncation setting](https://developers.openai.com/api/reference/python/resources/responses/methods/create) distinguishes a rejected oversized input from automatic removal of earlier items. Anthropic documents a separate case where input fits but generation reaches the window boundary. A host may compact history first. Look for a rejected request, a shortened request, a summary or a generation stop before choosing a remedy.

**Effective capacity** needs an outcome and an error tolerance. For a fixed model and task, measure success across lengths and evidence positions. Report the tested lengths that meet the target, including exceptions. A provider’s maximum only tells us what the interface can accommodate. Recalling one phrase, combining dispersed evidence and honoring a constraint are different tests.

## When does more room help?

Questions · #431 #586 #587 #589

### Four runs with the same question

**Observed locally.** [Replay code](replay.py) · [Request bodies, returned IDs and hashes](replay.json)

We used the real question from #431, the objectives in #505 and #577, and a fixed proposed lookup for those two objectives in that order. The script varies how many records the lookup returns and how many UTF-8 bytes the harness permits in the tool result. It keeps complete records that fit. It measures inclusion of #577, the distinction between advertised capacity and measured performance.

| Run | Retrieval limit | Tool result allowance | Returned | Supplied | Bytes used |
| --- | ---: | ---: | --- | --- | ---: |
| A | 1 | 160 | #505 | #505 | 134 |
| B | 1 | 320 | #505 | #505 | 134 |
| C | 2 | 160 | #505, #577 | #505 | 134 |
| D | 2 | 320 | #505, #577 | #505, #577 | 238 |

A and B isolate the effect of more room when the source was never returned. C and D isolate the same change when the source was returned. B and D hold space fixed and vary retrieval. The serialized second requests in A, B and C have the same SHA-256 digest. Inspecting that request alone cannot locate the loss. The returned IDs distinguish the causes.

The local allowance is a deliberate harness limit measured in bytes. It is independent of a provider’s token window. The lookup proposal is scripted. We ran no model, measured no answer quality and captured no Copilot traffic. A larger model window alone would leave this fixed local limit untouched.

Reproduce from the repository root with Python 3 and compare against the recorded output.

```sh
cd articles/understanding-context/research
python3 replay.py | diff -u replay.json -
```

### What measurements on models add

| Research | Observation | Limit on interpretation |
| --- | --- | --- |
| [Liu et al., TACL 2024](https://aclanthology.org/2024.tacl-1.9/) | Across multi-document questions and key-value lookup, moving relevant material toward the middle often reduced performance for the models studied. | Position varied inside a request. This does not establish an instruction priority rule. |
| [McKinnon, Google Research 2025](https://research.google/pubs/retrieval-quality-at-context-limit/) | Gemini 2.5 Flash retrieved simple facts accurately across positions even near the input limit in this test. | A counterexample to a universal middle penalty. The task was simple fact retrieval. |
| [Modarressi et al., NoLiMa, ICML 2025](https://proceedings.mlr.press/v267/modarressi25a.html) | With little literal overlap between question and evidence, 11 of 13 models at 32K fell below half their own short-context baseline. | This compares scores with a baseline. It gives no universal 32K cutoff or expected failure rate for another task. |
| [Li et al., EMNLP Industry 2024, Table 1](https://aclanthology.org/2024.emnlp-industry.66.pdf#page=4) | On Qasper the GPT-4o long-context and Contriever retrieval scores were 44.54 and 46.02. On HotpotQA they were 62.42 and 36.86. Long context led on average across their datasets. | The comparison changes which evidence is supplied. It cannot isolate the effect of increasing a window setting on identical input. Their default retrieval chose five 300-word chunks. |
| [Shi et al., GSM-IC](https://arxiv.org/abs/2302.00093) | Adding irrelevant information impaired arithmetic reasoning in the tested systems. | An arithmetic distractor test cannot predict failure on an engineering workload. Added text can also change length and position. |

“Context rot” is used for performance degradation as inputs grow. “Context pollution” is a useful description of noisy, redundant, stale or conflicting inputs. Neither term identifies a mechanism by itself. A stale source can produce a confidently wrong answer in a very short request.

**Remaining comparison for #431.** First compare settings on identical material that fits both, verifying what was actually sent. Then use material that crosses the smaller bound and record exactly what each system drops. At fixed capacity, vary evidence selection. Where the larger window requires switching models, report that confound. To isolate relevance, replace neutral padding with plausible distractors at matched token counts and positions. These model trials remain unrun.

## Who assembles each input?

Questions · #398 #449 #450 #453 #454 #455 #456 #489

The harness is the software coordinating model calls, tools and state. Loading obtains material. Assembly selects, orders and formats the material for a particular call. A harness can attach standing instructions automatically, resolve an explicit attachment, fetch ranked excerpts before inference or wait for a model to request a tool.

The [recorded offline payloads](replay.json) use the message pattern documented in [Anthropic’s client tool interface](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls). They are partial request bodies from our own code. The provider would also need model and generation settings.

| Observable point | Material in the replay |
| --- | --- |
| First input | A user question and the definition of `read_questions`. The tool definition includes the argument schema. It contains neither objective. |
| Assistant proposal | A scripted `tool_use` with ID `trace_1` names #505 and #577. Its arguments supply identifiers. |
| Tool and assembly | The lookup returns up to two objectives. The harness applies its separate result allowance. |
| Later input | The original message, assistant request and a user-role `tool_result` linked by `tool_use_id`. Only D carries both objectives. |

### Three independent questions about order

- **When did the information arrive?** We copied the exact measurement constraint from #431 into the first input in one condition and withheld it until the second in another. With the proposed lookup fixed, the second inputs were equal. A late constraint could govern a later correction, but could never inform the already-issued proposal. The test establishes presence, leaving model behavior unmeasured.
- **Where did it appear?** A caller can order messages and retrieved excerpts within the API’s constraints. A managed host may insert other content. Test position with the same material and total length. Changing both length and order makes attribution harder.
- **What takes priority?** [VS Code’s instruction reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) describes harness-specific combinations. Its Copilot harness gives no general precedence between applicable instruction files. Resolve conflicts in scope or at the source. Moving a paragraph alone establishes no authority.

**Inspection boundary.** [#660](https://github.com/databiker/the-way-we-build/issues/660) identified the missing live trace. [VS Code Chat Debug](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view) exposes per-interaction prompts, attachments and tool exchanges. Compare the actual passage in both interactions. A logged read cannot establish whether a copy was already present. The [public skill and search record](../../../lessons/skill-loaded/illustrated-lesson/README.md) has two activity entries and lacks the full request. Neither that record nor our reconstruction establishes the Copilot desktop payload.

For a new capture use a disposable public workspace. Record client, model, revision, settings, event order and only necessary excerpts. [OpenTelemetry’s GenAI attribute guidance](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/) flags sensitive message content. Remove secrets and private text before sharing, restrict raw access and decide when to delete the export. Prefer IDs, lengths and content digests when the text is unnecessary.

## What can stay outside the next call?

Questions · #504 #529 #590 #592

| Mechanism | What is carried forward | What to check |
| --- | --- | --- |
| Retrieve on demand | A reference or catalog entry until a tool fetches the content. [Anthropic’s retrieval discussion](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) describes combining up-front material with search. | Whether the decisive source was discoverable and retrieved before the decision. Count extra calls and delays. |
| Clear old results | [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) can replace earlier tool results with placeholders. | Whether a reference still resolves to the correct revision. |
| Compact the conversation | A summary can carry decisions, constraints and remaining work. [Threshold compaction](https://platform.claude.com/docs/en/build-with-claude/compaction-threshold) exposes a trigger and an optional pause. | Compare exact constraints and source versions before and after. A plausible summary may omit an exception. |
| Start a separate context | Another worker gets selected inputs and returns findings. [Anthropic’s research system](https://www.anthropic.com/research/multi-agent-research-system) reports coordination and token costs. | What the handoff omitted, what was duplicated, and which permissions remain shared. Separate inputs alone do not isolate execution. |

[Earlier local work](../../../research/context-engineering/README.md) deliberately omitted one passage during summarization and restored it with a targeted read. That demonstrates a possible recovery, without estimating real compaction loss. [#404](https://github.com/databiker/the-way-we-build/issues/404) suggests a stronger test. Change the authoritative constraint after compaction, then compare the summary, a fresh handoff and an explicit reread.

## How would we know a change helped?

Questions · #457 #458 #459

**Enforcement boundary.** A prompt changes the conditions under which the model proposes an action. A control outside the model can prevent a covered operation. [VS Code’s hook documentation](https://code.visualstudio.com/docs/agent-customization/hooks) distinguishes a pre-tool decision from feedback after execution. Verify which events the runtime covers and how failures behave. An input schema can check argument shape while leaving the selected source wrong.

**Existing behavioral evidence.** In the [three recorded reviews](../../../lessons/context-window/inputs/README.md), the same opening and task received three different briefs. The reader asked for the missing brief, gave a qualified judgment under the context engineering brief and accepted the search-focused brief. One reading per condition cannot separate the effect of the brief from run variability. The offline replay here isolates input selection only.

**Proposed controlled trial, still open.** Following [Anthropic’s evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), keep task, trial, trace, grader and verified outcome separate.

1. Sample representative questions requiring one fact, several linked facts and an appropriate refusal when a source is absent. Reserve the expected evidence and success conditions before running.
2. Pair each question across alternatives. Fix model version, tools, task, grading key and sampling settings. Change one input policy per comparison. Repeat in fresh sessions and vary run order.
3. Score evidence inclusion independently of correctness, instruction adherence and unsupported answers. Track tool failures, latency, counted tokens and cost per successful outcome. Distinguish a correct guess from a supported answer.
4. Report paired gains and regressions by task, with denominators, repeated-trial variation and uncertainty across distinct tasks. Keep the baseline when the measured benefit fails to justify the added cost or when critical regressions remain.

## What remains unmeasured

- A live, redacted pair of model requests for the same Copilot interaction. Keep the replay labeled as local code.
- The effect of changing only the provider window on a fixed model and workload. No portable threshold or optimal window size follows from these sources.
- Reliability after repeated compactions, the cost of isolation and task-level effects of placement on the intended system. Keep the proposed comparisons available for review.

**Method and scope.** Read the linked product references, research papers and repository evidence, checked competing findings and ran the Python replay. The numbered questions identify research coverage. Independent technical review and reader evaluation belong to later stages.
