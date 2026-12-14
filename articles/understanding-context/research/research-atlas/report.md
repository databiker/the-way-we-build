# Understanding Context

**Research Atlas V2.1 · Rapid · 14 December 2026**
High-coverage interim landscape within a bounded sample. Search remains unsaturated.

## 1. Bottom line

Ask **which decision needed which fact, and was the fact in that call?** A larger window can admit a previously clipped contract. It cannot fetch an unread file, correct an obsolete command, or make the model apply a rule. A harness can refuse a forbidden write even after a perfectly fluent proposal.

The most useful illustration is a file viewer with three settings. In [SWE-agent, Table 3](https://arxiv.org/pdf/2405.15793#page=6), 30 lines, 100 lines and a whole file gave 14.3%, 18.0% and 12.7% resolution respectively on SWE-bench Lite. That is a change in **delivered material**. Calling this a comparison of model window sizes would teach the wrong lesson. Keep a separate control for the model's configured limit.

## 2. Target interpretation and concept branches

Track A asks how the software around the model (the harness) constructs and controls calls. Track B asks when supplied information changes measured behavior. Their intersection is a change in assembly evaluated against a task outcome. Two meanings of retrieval matter throughout. A search service can find the right passage without forwarding it. A model can repeat that passage and still make the wrong change.

## 3. Search coverage

The Rapid run retained 30 candidates across five broad source families, from 2020 foundations through 2026 papers and live documentation. It used subject, historical, benchmark, artifact, author, citation and project searches and one expansion round. [The audit](log.md) records routes, access failures, versions, score components and remaining gaps. No experiment reported below was run for this review. The walkthrough is a reconstruction using an invented work order because the commission did not supply the sibling chapter's request or trace.

## 4. Strong-relevance works

Scores measure fit to A and B. A score of 75 on either admits the item here. The bridge measures integrated evidence. A guide can document an interface precisely without testing how often a model uses it well. Live pages describe product behavior at review, subject to version and configuration.

| Work | Year / type | R for A / B | Bridge | Setting and evidence |
|---|---|---|---|---|
| 1 · [Gloaguen et al. · Evaluating AGENTS.md](https://arxiv.org/html/2602.11988v3) | 2026 workshop / v3 | 100 / 98 | 100 | Coding agents, issue repair. Generated files raised mean costs by 20% and 23% on two suites without significant solve-rate gains (Tables 2–3). |
| 2 · [Lulla et al. · Impact of AGENTS.md](https://arxiv.org/html/2601.20404v2) | 2026 preprint v2 | 95 / 92 | 91 | Codex, 124 PR-derived tasks across ten repositories. Median output fell from 2,925 to 2,440 tokens. Correctness received only a sanity check (§3, Table 1). |
| 3 · [Lindenbauer et al. · The Complexity Trap](https://arxiv.org/html/2508.21433v3) | 2025 DL4C workshop | 100 / 99 | 100 | SWE-agent, five configurations. Hiding older observations was cheapest in four and competitive with summarization on resolution (Table 1). |
| 4 · [Yang et al. · SWE-agent](https://arxiv.org/pdf/2405.15793) | 2024 NeurIPS | 99 / 95 | 98 | SWE-bench Lite. History and viewer ablations change what a coding agent sees (Table 3). |
| 5 · [Zhang et al. · RepoCoder](https://aclanthology.org/2023.emnlp-main.151/) | 2023 EMNLP | 91 / 86 | 87 | Iterative code retrieval improved completion over one-pass retrieval in RepoBench. Completion is narrower than repair. |
| 6 · [Sam-Bodden · What Context Does a Coding Agent Actually Need to Act?](https://arxiv.org/html/2607.09691v1) | 2026 preprint | 96 / 97 | 97 | Oracle locations, SWE-bench Verified. In 70 multi-file cases no clear gain from skeletons over omitting remaining code. Does not identify the right file for you. |
| 7 · [Liu et al. · Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | 2024 TACL | 61 / 99 | 52 | LLMs, multi-document QA and key lookup. Relocating evidence often disadvantaged middle positions. |
| 8 · [Modarressi et al. · NoLiMa](https://proceedings.mlr.press/v267/modarressi25a.html) | 2025 ICML | 53 / 99 | 47 | Low lexical overlap. At 32K, 11 of 13 models fell below half of their own short-input performance. |
| 9 · [Du et al. · Context Length Alone Hurts](https://aclanthology.org/2025.findings-emnlp.1264/) | 2025 EMNLP Findings | 65 / 98 | 53 | Five LLMs, math, QA and code. Failures persisted in constructed conditions with successful fact retrieval. |
| 10 · [Shi et al. · Easily Distracted](https://proceedings.mlr.press/v202/shi23a) | 2023 ICML | 45 / 85 | 41 | Arithmetic with irrelevant details (GSM-IC). Relevant for distractors, limited transfer to coding. |
| 11 · [Wallace et al. · Instruction Hierarchy](https://arxiv.org/abs/2404.13208) | 2024 preprint | 70 / 86 | 53 | GPT-3.5 training to resolve privileged instruction conflicts. Does not establish a runtime permission barrier. |
| 12 · [Microsoft · Debugging agent work](https://code.visualstudio.com/learn/foundations/debugging-and-whats-happening-behind-the-scenes) | live guide | 99 / 63 | 52 | VS Code event sequence versus request and tool payload inspection. |
| 13 · [OpenAI · Responses](https://developers.openai.com/api/reference/python/resources/responses/methods/create) | live API | 98 / 53 | 41 | Overflow error or automatic trimming. Separate compacted state can carry information forward. |
| 14 · [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) | live guide | 100 / 55 | 44 | Tool schemas, call identifiers and returned outputs in a loop. Callable definitions count toward input. |
| 15 · [Anthropic · How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) | live guide | 100 / 61 | 46 | Skills, separate or forked histories, and summary behavior in a coding agent. |
| 16 · [Anthropic · Hooks](https://code.claude.com/docs/en/hooks) | live reference | 97 / 56 | 42 | PreToolUse permits explicit denial at the call boundary. |
| 17 · [Anthropic · Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) | live API | 97 / 54 | 42 | An editing strategy replaces older tool results with placeholders at a configured threshold. |
| 18 · [Anthropic · Tool reference](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference) | live API | 97 / 54 | 42 | Deferred schemas can be excluded from the initial prompt and discovered later. |
| 24 · [Mehtiyev et al. · When Instruction Files Go Stale](https://arxiv.org/html/2611.09802v1) | 2026 preprint | 98 / 99 | 99 | 22 tasks, three guidance cases. A stale test command cost about two extra calls in one configuration. Other cases showed no detectable difference. |
| 25 · [Lindenbauer et al. · CTIM-Rover](https://aclanthology.org/2025.realm-1.30/) | 2025 REALM workshop | 91 / 90 | 88 | Cross-task repository memory failed to beat the base agent in the reported comparisons. |
| 26 · [Hsieh et al. · RULER](https://arxiv.org/abs/2404.06654) | 2024 COLM | 52 / 99 | 46 | 17 models, 13 synthetic tasks. Good simple recall did not ensure tracing and aggregation at length. |
| 27 · [Laban et al. · Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) | 2025 preprint | 74 / 90 | 69 | Six generation tasks. Splitting instructions changed reliability and opportunities for early guesses. Multiple factors changed. |
| 28 · [Ollama · Local context setting](https://docs.ollama.com/faq) | live guide | 96 / 48 | 40 | The local API exposes num_ctx. Check the active allocation and hardware split. |

## 5. Strong clusters and reader comparisons

### From storage to a decision · #438, #439, #442, #451, #455, #456, #512

Draw four columns, all for the same proposed change.

| State | Example | Evidence |
|---|---|---|
| Available | A workspace contains a parser, its tests and a policy file. A skill catalog points to migration guidance. | Inventory, index and permissions |
| Retrieved | The file service returned 200 lines of the parser. | Tool record with revision and range |
| Supplied | The harness forwarded lines 1–100, including a function but missing its contract. | Request inspection at a stated boundary |
| Used | A proposal preserves the contract more often when the model receives it. | Paired outcome tests with the contract removed or varied |

A request record supports delivery up to that boundary. The last row is an inference across trials. A single correct answer could come from a familiar convention. Vary a novel project-specific value to make guessing less plausible.

A prompt is the instruction or example text you provide. Prompt engineering can ask the agent to find a contract. Context engineering also determines which searches exist, which snippets enter the next call, and when older material leaves. The supplied prefix conditions the probabilities of the next token, including text forming a tool request. In ordinary inference the weights stay fixed ([Brown et al.](https://proceedings.nips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html)).

A file sitting on disk consumes no input tokens by its existence. Its name in an index or skill description does. [Claude Code](https://code.claude.com/docs/en/how-claude-code-works) can surface a skill description before loading the body. A linked reference still needs selecting. [OpenAI](https://developers.openai.com/api/docs/guides/function-calling) counts callable function definitions as input. [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) describes tool input and additional system overhead. With deferred discovery, check the actual loaded definitions. Count the discovery instructions, generated call and returned content separately where usage exposes them.

### Two calls, one decision · #398, #449, #450, #453, #454, #457

**Reconstruction, shortened OpenAI Responses-style items.** The user asks for a proposal. The harness adds standing guidance and a read capability. The first output asks for the parser. The second input includes the prior items, the returned call and its result. The list below omits schema boilerplate, other returned items and provider details.

```json
[
  {"role":"developer","content":"Propose only. Do not write."},
  {"role":"user","content":"Make parse accept blank lines. Check the parser first."},
  {"type":"function_call","call_id":"example","name":"read_file","arguments":"{\"path\":\"parser.py\"}"},
  {"type":"function_call_output","call_id":"example","output":"def parse(lines): ..."}
]
```

**Reader test.** Freeze the read and the first two messages. The proposed change filters blank lines. Now reveal “Keep one output per input line. Represent blanks by null.” Which decision can still change?

| Delivery | Call 2 proposes | Call 3 reviews |
|---|---|---|
| Late | Rule absent | Introduce the rule here. The reviewer may correct the proposal. |
| Early | Insert that same rule immediately before the proposal request | Carry the rule forward once. Review under the same criteria. |

Keep the rule's authority, wording, source, read result, model and request fixed. Use a fixed message slot and a neutral length-matched placeholder in the late arm if needed. Score the **first proposal** before allowing feedback. Then measure recoveries and residual defects separately. Moving that rule from the end to the beginning *within call 2* tests position instead. Keep role and total material fixed. A privileged instruction may outrank a later document. Position alone never defines authority.

In an API client, control message order and retrieval slots within supported roles. A managed editor may fix placement or add material. A prompt asking for a read can be ignored. To require it, withhold the proposal stage until a successful, revision-matched result arrives. Restrict writes independently. A [PreToolUse denial](https://code.claude.com/docs/en/hooks) blocks the covered invocation. A strict argument schema checks form. Neither establishes semantic correctness or covers an alternate write path.

### Two controls for a larger window · #431, #505, #576, #577, #586, #587, #589

First ask what a bigger window could do for a missing source. Then show a clipping mark. Was the file viewer limited to 100 lines, or was the assembled input too long? Inspect the omitted range before changing either control.

Use the same source revision, work order, model weights, template, decoding settings, output allowance and hardware. Where available, [Ollama's local API](https://docs.ollama.com/faq) exposes `num_ctx`. Verify [allocation and processor split](https://docs.ollama.com/context-length). A model switch introduces another treatment.

| Supplied payload | Smaller limit | Larger limit |
|---|---|---|
| Identical short excerpt, no contract | Fits | Fits. Compare these two for capacity alone. |
| Same excerpt plus contract, still fits both | Fits. Compare down this column for supply alone. | Fits. Repeat the supply comparison here. |
| Separate overflow probe, full source with contract at tail | Record rejection or exact surviving span | Verify complete delivery before scoring |

Freeze serialized content for horizontal comparisons. If the runtime alters it, classify the comparison as a policy change. Failure to admit a request is an outcome. Do not score it as a wrong answer to a fully supplied task. In a separate control, exchange the contract for equal-token unrelated text at the same position. Record speed, memory, cost and quality only when measured.

Budget the entire input and room for output, including reasoning tokens as applicable. Check model-specific caps. [Responses](https://developers.openai.com/api/reference/python/resources/responses/methods/create) defaults to an error for overflow with truncation disabled. Automatic truncation can drop early items. Some models reserve output space earlier than expected.

“Context rot” describes degradation measured as inputs grow. “Pollution” is informal shorthand for distractions, duplicates, conflicting material or misleading guidance. Separate length, distractor similarity, location and stale facts. Compare neutral padding with an equally long contradictory rule. Repeat at several positions. Score finding the fact, combining facts, obeying the rule and passing tests separately. Do not turn an observed curve into a universal effective token limit.

### Reducing and inspecting history · #489, #504, #529, #590, #592

At initialization expose essential rules and discovery metadata. Fetch implementation details just before editing, then supply test failures for repair. A missed query or failed read can cost a turn. At phase boundaries compare retaining raw history, dropping old observations, summarizing and fetching exact evidence again. Summaries may omit exceptions. Prefer a revision and range for re-reading a binding contract. [OpenAI compaction](https://developers.openai.com/api/docs/guides/compaction) can return encrypted state, while [Claude context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) can replace older results with placeholders. Test retained requirements after each.

A separate worker can read a large log and return just the failing examples. Check whether its history starts fresh or is forked. Account for its own input and output, delays and omissions. Workspace and credential access may still be shared. Isolate those independently where needed.

In [VS Code](https://code.visualstudio.com/learn/foundations/debugging-and-whats-happening-behind-the-scenes), compare Agent Debug Log events with Chat Debug View request contents. In your own client capture immediately before dispatch. Track roles, ordering, selected skills, revision and ranges, tool identifiers, clipping, summary boundaries, model settings and returned usage per call. Redact secrets before persistence, prefer hashes and counts, restrict access and expire raw records. Label hidden provider processing unknown. A transcript alone cannot establish delivery or use.

### Evaluate a change · #458, #459

Use held-out work orders spanning new features, repairs and cases requiring no edit. Pin revisions, rerun each arm from clean state several times, randomize order within task, and stratify by whether the rule matters. Define success in advance as passing hidden tests and preserving the contract. Compare each task's success rate between arms, average paired differences and bootstrap paired tasks for a 95% interval. Keep repetitions within task. Report denominators, timeouts, first-proposal violations, successful repairs, tool calls, median latency and cost per solved task. If outcomes improve only after extra repairs, decide whether that delay is acceptable. Recheck on unseen work before rollout.

## 6. Medium-relevance map

| Work | Year / type | R for A / B | Bridge | Setting and evidence |
|---|---|---|---|---|
| 19 · [Brown et al. · Few-Shot Learners](https://proceedings.nips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html) | 2020 NeurIPS | 49 / 71 | 32 | GPT-3 demonstrations without weight updates. |
| 20 · [Sun et al. · Data Foundations](https://aclanthology.org/2026.tacl-1.81/) | 2026 TACL survey | 43 / 70 | 33 | Training data and capability-specific evaluation. |
| 21 · [Summarizing chat sessions](https://patents.google.com/patent/US20260281066A1/en) | 2026 patent application | 68 / 36 | 28 | Conversational summarization proposal, no comparative outcomes used. |
| 29 · [Y. Liu · Length Is Cheap](https://arxiv.org/abs/2611.04169) | 2026 indexed abstract only | 46 / 74 | 38 | Neutral filler versus competing values on small-model retrieval. Full text unavailable, follow-up lead. |
| 30 · [OpenAI · SWE-bench Verified limitations](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) | 2026 technical note | 50 / 66 | 30 | Contamination and test quality caution when reusing public tasks. |

## 7. Weak-relevance map

| Work | Year / type | R for A / B | Bridge | Setting and evidence |
|---|---|---|---|---|
| 22 · [BrainAlign](https://cordis.europa.eu/project/id/101221906) | EU grant record | 21 / 36 | 13 | Long-range language understanding in neuroscience, distant application. |
| 23 · [Gabriel et al. · AI agent ethics](https://arxiv.org/pdf/2509.10289#page=2) | 2025 perspective | 30 / 26 | 9 | Governance, peripheral to individual request assembly. |

## 8. Reviews and benchmarks

Sun et al. separate retrieval, aggregation and reasoning in their data survey. Use RULER for controlled length and task complexity, NoLiMa for reduced literal cues and an independent repository fixture for functional correctness. Passing one cannot substitute for the others.

## 9. Key laboratories and teams

L sums strong work /30, continuity /20, infrastructure /15, artifacts /15, current project /10 and bridge /10. These ranks cover sampled projects only. Each team has at least two related works or public projects. A project signal does not establish ongoing funding.

| Team and lead contributors | L and components | Role and evidence |
|---|---|---|
| [Princeton research software engineering](https://researchcomputing.princeton.edu/services/research-software-engineering/rse-projects), Karthik Narasimhan, John Yang and Carlos Jimenez | 85 (22+15+15+15+8+10) | Method source. SWE-agent (4), [related agent projects](https://github.com/SWE-agent) and SWE-bench support controlled file-view and repair comparisons. |
| [ETH Zürich SRI](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd), Martin Vechev and Thibaud Gloaguen | 81 (22+12+14+14+9+10) | Method source. Repository guidance (1), [evaluation harness](https://github.com/eth-sri/agentbench) and [FixedBench](https://www.sri.inf.ethz.ch/publications/gloaguen2026coding) support adding tasks where no edit is needed. |
| [Tobias Lindenbauer and collaborators](https://kairos.jetbrains.com/research/publications/complexity-trap), JetBrains Research and TUM on work 3 | 79 (28+10+12+14+5+10) | Method source. Compare trajectory reduction (3) and the author's separate memory collaboration (25). Evidence concentrated in 2025. |

## 10. Code, models and datasets

Start with [SWE-agent](https://github.com/SWE-agent/SWE-agent), [masking code](https://github.com/JetBrains-Research/the-complexity-trap) and [reported trajectories](https://huggingface.co/datasets/JetBrains-Research/the-complexity-trap). For targeted comparisons use [RepoCoder](https://github.com/microsoft/CodeT/tree/main/RepoCoder), [oracle localization](https://github.com/integrallis/act-context), [stale-guidance materials](https://doi.org/10.5281/zenodo.23992004), [position tests](https://github.com/nelson-liu/lost-in-the-middle), [RULER](https://github.com/NVIDIA/RULER) and [NoLiMa](https://github.com/adobe-research/NoLiMa). These are leads, without independent reproduction or model-weight validation.

## 11. Grants, patents, trials and companies

[Du et al., acknowledgments](https://arxiv.org/html/2510.05381v1) report Amazon–Illinois AICE support and individual NSF support. Item 21 records a patent application only. Clinical trials are outside scope. Vendor references document product interfaces and cannot establish a comparative benefit.

## 12. Citation-network findings

The Complexity Trap cites SWE-agent, Lost in the Middle and CTIM-Rover. Its history comparison does not identify position as the causal mechanism. Mehtiyev cites both guidance studies. Lulla measured runtime and tokens on PR-derived tasks, while Gloaguen measured resolution and cost on distinct issue collections. Lulla's median runtime fell from 98.57 to 70.34 seconds, but median input increased from 116,609 to 120,587 tokens. Measuring only one column can reverse an editorial takeaway.

## 13. Research gaps

No strong item here isolates a fixed role's arrival across a single proposal boundary while also recording delivered spans and scoring recovery. Multi-turn simulation changes several factors. Nor do viewer ablations establish the independent effect of a configured capacity increase. These gaps apply to the retained set.

## 14. Novelty and opportunity map

| Evidence | Illustration or test |
|---|---|
| Established within tested tasks (7–10, 26) | Show a correct lookup followed by a failed inference. Vary position and evidence complexity independently. |
| Emerging (1–3, 6, 24) | Compare corrected, stale and absent instructions. Draw each wasted tool call even if eventual tests pass. |
| Open in this sample | Publish a redacted call-by-call timing comparison and a separate capacity-by-supply experiment. Show delivered ranges alongside outcomes. |

## 15. Search log and remaining gaps

[Audit and source matrix](log.md). One expansion round added four strong works. Citation databases, full per-work artifact checks and a second round remain outstanding. No claim of exhaustive coverage.
