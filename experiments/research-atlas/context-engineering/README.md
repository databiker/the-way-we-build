# Context engineering for language models and agents

**Research landscape · 13 December 2026 · High-coverage interim landscape**

## 1. Bottom line

Context engineering is the design of **what a model can see at each decision, how that information is arranged and what survives into the next decision**. This includes instructions, examples, source documents, tool descriptions, observations and memory. Prompt wording is one part of it. A context window sets a capacity limit. The amount of information a model can reliably use depends on the task.

The most useful first experiment is to **trace a wrong answer back to the missing or misused evidence**. If a customer moved, for example, did the system save the new address, retrieve the right record, preserve its date through summarization and use it instead of the old one? Each failure calls for a different fix. [LongMemEval](https://arxiv.org/abs/2410.10813) tests updates and abstention. [EvalMem](https://arxiv.org/abs/2609.22231) tests storage, retrieval and answer generation separately.

Three findings guide a first implementation.

- **Test effective capacity.** In [RULER](https://arxiv.org/abs/2404.06654), only about half the 17 models tested met the authors’ performance criterion at 32K tokens, even though all advertised at least that capacity. Rerun the test on the target model and workload.
- **Price a simple baseline.** In [The Complexity Trap](https://arxiv.org/abs/2508.21433), hiding older tool outputs roughly halved cost versus retaining raw history in a coding agent. Solve rates were competitive with generated summaries. The study used SWE-agent on SWE-bench Verified.
- **Give corrections their own test.** On the knowledge-update subset of LongMemEval, [Supersede](https://arxiv.org/abs/2606.27472) reports 92% accuracy with full context versus 77% with bounded, self-maintained memory for GPT-5.4. That 15-point gap comes from one preprint and one comparison. It does not estimate the cost of every memory system.

These results are compatible. A terminal listing may be cheap to reproduce. A correction from a previous conversation may be the only evidence that a fact changed. **Preserve or recover irreplaceable evidence first.** That is a design recommendation derived from the studies, with a test proposed in section 14.

## 2. Scope and concepts

I interpreted the broad term primarily as information management for large language models (LLMs). A historical branch in [context-aware computing](https://www.tandfonline.com/doi/abs/10.1207/S15327051HCI16234_02) concerns applications adapting to their physical or social circumstances. It matters here when device or environment state enters a model’s input. The report treats context engineering as one discipline with overlapping operations. The question specifies no required intersection of independent research tracks, so a separate bridge score is inapplicable.

| Search axis | Terms and boundaries |
|---|---|
| Problem | Context engineering, prompt design, context management, working memory, information selection, long-context utilization |
| Mechanism | Position bias, distraction, literal matching, compression loss, stale state, conflicting instructions. No disease or clinical population specified |
| Data | Documents, chat histories, source code, tool schemas, observations, images, agent notes |
| Task | Question answering (QA), evidence attribution, retrieval, tool selection, coding, correction, abstention, reuse of experience |
| Methods | Retrieval-augmented generation (RAG), active retrieval, in-context learning, token pruning, summarization, memory paging, playbook updates |
| Setting | Single requests, long sessions, recurring users, research assistants, multi-agent systems. Pure attention architecture and context-aware interfaces are adjacent |
| Evidence | Proceedings, journal articles, reviews, preprints, benchmark suites, repositories, checkpoints, institutional reports, grants and patent records |

## 3. Search coverage

Public web searches on **13 December 2026** covered historical antecedents through 2026, emphasizing 2022–26 and recent agent studies. Two partial rounds followed references, later papers, related methods and author projects. The tables retain **25 strong, 5 medium and 2 weak** works or projects after merging versions. This is a curated sample. Section 15 records the limits.

| Source family | Status and contribution | Strong records assigned once by primary link |
|---|---|---:|
| arXiv / OpenReview | Searched for primary methods, reviews, benchmarks and venue information | 16 |
| ACL Anthology / Nature | Searched for proceedings and final journal versions | 6 |
| PubMed | Searched for applied uses. One commentary retained | 0 |
| Google Scholar / Web of Science / Scopus | Scholar site query returned no usable records. Subscription indexes unavailable in this search | 0 |
| Semantic Scholar / OpenAlex / Crossref | Semantic Scholar web query unproductive. Direct index and API searches pending | 0 |
| GitHub / Hugging Face / data and project pages | Searched for releases. Companions counted with their papers | 0 |
| Team pages / company announcements | Searched for implementations and evaluations, including Letta and Anthropic | 3 |
| CORDIS / NSF / Google Patents | Searched for translation signals, reported separately | 0 |
| Clinical registries / biomedical data archives | Not relevant to the scoped engineering question | — |
| Independent news | Pending. Technical announcements used for company claims | — |

## 4. Strong-relevance works

R measures topical fit. The rubric weights problem, task, data, method and direct connection at 30, 20, 20, 20 and 10 points. Scores are judgment calls. A high score for a company article reflects its scope and says nothing about independent validation. Years indicate publication or the linked version. “Preprint” identifies the evidence consulted when a final venue was not verified. Links lead to papers and companion resources.

| ID · work / lead | Year · evidence | R | Input and method | Main task or contribution | Resource |
|---|---|---:|---|---|---|
| 01 [Context engineering survey](https://arxiv.org/abs/2507.13334) · Mei | 2025 review preprint | 99 | LLM inputs and state | Maps acquisition, processing and management | [Index](https://github.com/Meirtz/Awesome-Context-Engineering) |
| 02 [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · Rajasekaran et al. | 2025 company | 99 | Agent prompts and tools | On-demand access, compaction, notes | [Patterns](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents) |
| 03 [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) · Liu | 2024 TACL | 93 | Documents and key-value pairs | Varies evidence position in QA and lookup | [Data](https://github.com/nelson-liu/lost-in-the-middle) |
| 04 [RAG](https://arxiv.org/abs/2005.11401) · Lewis | 2020 primary paper | 90 | Wikipedia, neural retrieval and generator | Conditions generation on retrieved passages | [Weights](https://huggingface.co/facebook/rag-token-nq) |
| 05 [MemGPT](https://arxiv.org/abs/2310.08560) · Packer | 2023 preprint | 96 | Chat and documents, tiered memory | Moves information between active and external memory | [Successor](https://github.com/letta-ai/letta) |
| 06 [LongMemEval](https://arxiv.org/abs/2410.10813) · Wu | 2025 ICLR | 95 | Multi-session chat, retrieval and reading | 500 questions across five memory abilities | [Suite](https://github.com/xiaowu0162/LongMemEval) |
| 07 [LLMLingua-2](https://aclanthology.org/2024.findings-acl.57/) · Pan | 2024 ACL Findings | 94 | Text, distilled token classifier | Task-independent compression | [Weights](https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank) |
| 08 [The Complexity Trap](https://arxiv.org/abs/2508.21433) · Lindenbauer | 2025 preprint | 98 | Coding traces, masking and summarization | Compares cost and issue resolution | [Runs](https://github.com/JetBrains-Research/the-complexity-trap) |
| 09 [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) · Zhang | 2026 ICLR | 99 | Agents and finance, incremental playbooks | Updates strategies from feedback | [Code](https://github.com/ace-agent/ace) |
| 10 [CTXAgent](https://arxiv.org/abs/2610.34425) · Busch | 2026 preprint | 97 | Mixed multi-turn tasks | Models choose when and how to compact | Release reported in paper |
| 11 [RULER](https://arxiv.org/abs/2404.06654) · Hsieh | 2024 COLM | 89 | Synthetic sequences | Tests retrieval, tracing and aggregation | [Generator](https://github.com/NVIDIA/RULER) |
| 12 [LongLLMLingua](https://aclanthology.org/2024.acl-long.91/) · Jiang | 2024 ACL | 95 | Long documents, question-aware compression | Selects and arranges evidence | [Code](https://github.com/microsoft/LLMLingua) |
| 13 [LLMLingua](https://aclanthology.org/2023.emnlp-main.825/) · Jiang | 2023 EMNLP | 92 | Prompts, budgeted token removal | Reduces inference input | [Code](https://github.com/microsoft/LLMLingua) |
| 14 [Self-RAG](https://arxiv.org/abs/2310.11511) · Asai | 2023 preprint version | 92 | Retrieved text, trained reflection tokens | Decides when to retrieve and critiques support | [Code](https://github.com/AkariAsai/self-rag) |
| 15 [LoCoMo](https://aclanthology.org/2024.acl-long.747/) · Maharana | 2024 ACL | 86 | Extended dialogue with images | Tests temporal recall and event synthesis | [Project](https://snap-research.github.io/locomo/) |
| 16 [Dynamic Cheatsheet](https://arxiv.org/abs/2504.07952) · Suzgun | 2025 preprint | 94 | Repeated tasks, external text memory | Reuses prior strategies at inference | [Code](https://github.com/suzgunmirac/dynamic-cheatsheet) |
| 17 [Supersede](https://arxiv.org/abs/2606.27472) · Patel | 2026 preprint | 95 | Revised facts, memory-update training | Isolates stale-answer errors | [Environment](https://github.com/Vrin-cloud/supersede) |
| 18 [Multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) · Anthropic | 2025 company | 91 | Parallel searches, separate agent windows | Consolidates findings across workers | [Patterns](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents) |
| 19 [Context-Bench](https://leaderboard.letta.com/) · Letta | 2026 project snapshot | 93 | Files and tool operations | Tests multi-step evidence discovery | [Results](https://leaderboard.letta.com/) |
| 20 [NoLiMa](https://arxiv.org/abs/2502.05167) · Modarressi | 2025 preprint version | 88 | Long text with limited lexical overlap | Tests associative retrieval | [Data](https://github.com/adobe-research/NoLiMa) |
| 21 [OpenScholar](https://www.nature.com/articles/s41586-025-10072-4) · Asai | 2026 Nature | 89 | Research papers, retrieval and revision | Generates attributed literature syntheses | [Code](https://github.com/AkariAsai/OpenScholar) |
| 22 [ToolRet](https://arxiv.org/abs/2503.01763) · Shi | 2025 ACL | 92 | Tool descriptions, retrieval models | Evaluates access to relevant tools from a large catalog | [Suite](https://github.com/mangopy/tool-retrieval-benchmark) |
| 23 [EvalMem](https://arxiv.org/abs/2609.22231) · Liu | 2026 preprint | 96 | Stored state, recovered passages, QA | Localizes errors in seven memory systems | [Code](https://github.com/ZeyuuLiu/EvalMem) |
| 24 [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564) · Hu | 2025 review preprint | 87 | Agent memory | Organizes representations, functions and changes over time | [Reading list](https://github.com/Shichun-Liu/Agent-Memory-Paper-List) |
| 25 [FLARE](https://arxiv.org/abs/2305.06983) · Jiang | 2023 EMNLP | 89 | Long answers, active retrieval | Anticipates evidence needs during generation | [Code](https://github.com/jzbjyb/FLARE) |

## 5. What the strong studies show

### Select evidence and tools

A retriever determines which sources can influence an answer. The original RAG model retrieved Wikipedia passages. FLARE retrieves while an answer develops, and Self-RAG trains a model to decide whether to retrieve and how to assess evidence. OpenScholar applies related ideas to attributed scientific answers [04, 14, 21, 25]. These designs have different training requirements. A team using a hosted model can prototype repeated retrieval, while reproducing Self-RAG’s learned control requires appropriate weights.

Tool descriptions create a similar selection problem. ToolRet tested approximately 7,600 retrieval tasks against 43,000 tools. Strong general retrieval performance did not guarantee good tool retrieval [22]. Measure whether the correct tool reached the model before diagnosing argument generation. Record both recall in the candidate list and successful completion.

### Decide what fits

Three diagnostics expose different weaknesses. Move an answer-bearing paragraph to test position [03]. Add distractors and require aggregation to test capacity [11]. Paraphrase the question so it shares few words with the evidence to test associative lookup [20]. A system that passes exact matching can still fail the other two.

Compression changes the evidence itself. LLMLingua, LongLLMLingua and LLMLingua-2 vary how they allocate tokens and whether they know the question [07, 12, 13]. Query-aware selection suits a known question. A reusable summary for unknown future questions needs a separate retention test. Include dates, exceptions, negations and identifiers. Compare end-to-end delay including the compressor.

### Manage a session

A coding agent can mask old outputs, generate a summary, maintain explicit notes or delegate independent subtasks [02, 08, 10, 18]. At a minimum, keep current constraints, unresolved decisions and pointers back to source evidence. CTXAgent reports variable cost effects across seven models, including extra overhead when compaction happens too frequently [10]. A trigger that works for one model deserves retesting after a model change.

For parallel research, return claims alongside source locations. Otherwise a coordinator may receive two incompatible summaries with no way to investigate the discrepancy. Anthropic describes the architecture in production [18]. Its internal results cannot establish a general advantage over a single agent at equal cost.

### Decide what persists

MemGPT separates active from archival information [05]. LongMemEval and LoCoMo test how assistants use earlier conversations [06, 15]. EvalMem reports retrieval as a frequent failure across its evaluated systems [23]. Supersede isolates a particular problem with maintaining corrections [17]. The different diagnoses depend on which tasks were sampled and which component was held fixed.

A fact and a learned strategy also age differently. “The project now uses Python 3.12” replaces a previous state. “Run the narrowest test first” is a heuristic with exceptions. Dynamic Cheatsheet and ACE accumulate strategies [16, 09]. Keep dated facts separate from procedural advice and test both against changes. This is an engineering inference, not a reported comparison of those two stores.

## 6. Medium-relevance map

| Work | R | Contribution and boundary |
|---|---:|---|
| [REALM](https://arxiv.org/abs/2002.08909) · Guu et al., 2020 | 73 | Retrieval during pretraining anticipates runtime retrieval. Most of the contribution concerns model training |
| [ReAct](https://arxiv.org/abs/2210.03629) · Yao et al., 2022 | 74 | Interleaves reasoning, action and observation. Creates the trace later context policies must manage |
| [The Instruction Hierarchy](https://arxiv.org/abs/2404.13208) · Wallace et al., 2024 | 72 | Trains models to handle conflicting instructions. Relevant to source authority, with limited evidence on memory retention |
| [MMCL-Bench](https://arxiv.org/abs/2605.12703) · Chen et al., 2026 | 73 | Visual rules and demonstrations probe multimodal in-context learning. Focuses on the reader more than selection |
| [Data extraction commentary](https://pubmed.ncbi.nlm.nih.gov/42423712/) · Lu and Wang, 2026 | 71 | Domain application in evidence extraction. Commentary rather than a general controlled evaluation |

## 7. Weak-relevance map

| Work | R | Boundary |
|---|---:|---|
| [Context-aware application toolkit](https://www.tandfonline.com/doi/abs/10.1207/S15327051HCI16234_02) · Dey, Abowd and Salber, 2001 | 36 | Historical work on sensing application context. Different meaning of context |
| [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · Vaswani et al., 2017 | 43 | Architecture underlying many readers. Does not evaluate application-level information selection |

## 8. Reviews and evaluation guides

Start with [Mei et al.](https://arxiv.org/abs/2507.13334) for the broad terminology and [Hu et al.](https://arxiv.org/abs/2512.13564) for the distinction between factual, experiential and working memory. Both are survey preprints. Use the primary tests below to make decisions.

| Failure observed | First test | Control |
|---|---|---|
| Correct source present, answer wrong | Lost in the Middle, NoLiMa | Same source placed first, then paraphrased |
| Long requests fail | RULER | Same operation with fewer distractors |
| Assistant repeats outdated facts | LongMemEval updates, Supersede | Supply the verified current fact directly |
| Wrong API used | ToolRet | Offer only the right tool and compare success |
| Agent cost grows | Complexity Trap | Same task and model, older outputs masked |
| Literature answer lacks support | [ScholarBench](https://github.com/AkariAsai/ScholarBench) | Check individual claims against original passages |

## 9. Key laboratories and teams

Ranked for this question. Components are direct contributions / continuity / distinctive infrastructure / public releases / current project evidence / topical fit, capped at 30 / 20 / 15 / 15 / 10 / 10. Current evidence means a dated public signal, without implying funding. Named people are authors or contributors. A shared author can connect projects across institutions.

| Team and researchers | L and components | Role and reason | Public work and activity |
|---|---|---|---|
| Stanford collaborators · James Zou, Mirac Suzgun, Qizheng Zhang, Kunle Olukotun, with SambaNova on ACE | **92** · 28/18/13/15/8/10 | Direct competitor for adaptive strategy memory. Two systems test reuse and incremental revision | [Dynamic Cheatsheet](https://arxiv.org/html/2504.07952v1), [ACE collaboration](https://arxiv.org/html/2510.04618v1), [ACE code](https://github.com/ace-agent/ace), ICLR 2026 |
| UC Berkeley origin and Letta · Charles Packer, Sarah Wooders | **91** · 25/20/14/14/8/10 | Direct competitor for long-running agents. Connects memory management to file-based retrieval tests | [MemGPT](https://arxiv.org/abs/2310.08560), [Letta](https://github.com/letta-ai/letta), [March 2026 benchmark](https://leaderboard.letta.com/) |
| University of Washington and Ai2 collaborators · Akari Asai, Hannaneh Hajishirzi | **90** · 25/20/15/15/8/7 | Method source for selective retrieval and research synthesis | [Self-RAG](https://github.com/AkariAsai/self-rag), [Ai2 project](https://allenai.org/blog/openscilm), [2026 article](https://www.nature.com/articles/s41586-025-10072-4) |
| Microsoft Research · Huiqiang Jiang, Zhuoshi Pan, Lili Qiu | **87** · 30/17/14/15/2/9 | Method source for text compression. Three variants allow controlled comparisons | [2023 paper](https://www.microsoft.com/en-us/research/publication/llmlingua-compressing-prompts-for-accelerated-inference-of-large-language-models/), [2024 extensions](https://github.com/microsoft/LLMLingua). Recent pipeline unverified |
| Anthropic engineering teams · Prithvi Rajasekaran, Ethan Dixon and collaborators | **67** · 23/8/14/8/4/10 | Direct competitor for agent infrastructure. Describes separate worker contexts and compaction | [Research system](https://www.anthropic.com/research/multi-agent-research-system), [context guide](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), [public examples](https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents). Evidence here concentrated in 2025 |

Two additional groups merit attention for specific tests. [UCLA and Tencent AI Lab collaborators](https://arxiv.org/html/2410.10813v2) provide LongMemEval. [JetBrains Research](https://kairos.jetbrains.com/research/publications/complexity-trap) supplies the masking comparison. Each has one central work in this sample, insufficient for a sustained-program ranking.

## 10. Reusable artifacts

The strong table links each release to its source. A compact replication stack would combine four elements.

1. Use [RULER](https://github.com/NVIDIA/RULER) and [NoLiMa](https://github.com/adobe-research/NoLiMa) for controlled length and lexical-overlap tests.
2. Compare full input against [LLMLingua-2](https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank) and [observation masking](https://github.com/JetBrains-Research/the-complexity-trap) where the modality permits.
3. Run [LongMemEval](https://github.com/xiaowu0162/LongMemEval) with [EvalMem](https://github.com/ZeyuuLiu/EvalMem) diagnostics. The [Supersede adapter](https://huggingface.co/vedant33/supersede-qwen2.5-3b-grpo-lora) is a specialized training comparison.
4. Add [ToolRet](https://github.com/mangopy/tool-retrieval-benchmark) or [OpenScholar](https://github.com/AkariAsai/OpenScholar) according to the application.

These are release pointers. Repository execution, license compatibility and benchmark reproduction remain unverified. Current Letta code follows MemGPT’s lineage. Exact reproduction requires matching the historical release.

## 11. Funding, intellectual property and companies

- **Funded project.** [CORDIS 101331394, SubstellarLLM](https://cordis.europa.eu/project/id/101331394) lists a November 2026 start and combines multimodal astronomy, retrieval and automated research. This illustrates a downstream use of context selection. No grant attribution to the ranked teams was established.
- **IP signal.** [Red Hat’s US20260339929A1 record](https://patents.google.com/patent/US20260339929A1/en) covers reducing prompt size and links to [US12754903B1](https://patents.google.com/patent/US12754903B1/en). These concern one application family. A publication record gives no independent performance validation.
- **Implementation signals.** [Letta](https://www.letta.com/join-us/) commercializes persistent agent infrastructure. [SambaNova](https://arxiv.org/html/2510.04618v1) authors collaborated on ACE. Anthropic describes deployed research agents [18]. No market-share or purchasing conclusion follows.
- **Trials.** The scoped question concerns software behavior. No clinical claims or trial search were needed.

## 12. Citation and project relationships

| Earlier work → later work | Verified relationship |
|---|---|
| Dynamic Cheatsheet → [ACE](https://arxiv.org/html/2510.04618v1) | ACE explicitly builds on adaptive memory and changes how entries are revised |
| RULER → [NoLiMa](https://arxiv.org/html/2502.05167v1) | NoLiMa analyzes lexical overlap in prior tasks and designs a less literal test |
| Lost in the Middle → [Complexity Trap](https://arxiv.org/html/2508.21433v1) → [CTXAgent](https://arxiv.org/html/2610.34425v1) | Later authors cite position sensitivity and then the masking baseline. Each study uses a different setting |
| LoCoMo and LongMemEval → [Supersede](https://arxiv.org/html/2606.27472v1) and [EvalMem](https://arxiv.org/abs/2609.22231) | Supersede distinguishes the update subset. EvalMem reuses the suites to diagnose individual operations |
| LLMLingua and LongLLMLingua → [LLMLingua-2](https://arxiv.org/html/2403.12968v1) | The paper situates earlier compression approaches and discusses integration |

Several publications reuse the same questions. Results on the same underlying dialogue corpus count as multiple analyses, with limited independent evidence for transfer to new users.

## 13. Research gaps

**Correction versus history.** A request for the current address and a request for the address last March have different correct answers. Scoring only the current value could reward indiscriminate deletion. Pair current and historical questions and test abstention when the relevant date is unknown.

**Reproducible cost comparisons.** Masking a result can provoke another tool call. Summarization can create extra turns. Track input, output, cache use, tool calls, elapsed time, and failed runs in the same accounting system.

**Evidence after handoff.** The cited work provides separate tests for reading, storage, tool selection and collaboration. I found less direct evidence for whether a correction survives compression, delegation and later reuse with its source intact. Coverage is incomplete, particularly for enterprise systems and multimodal work.

## 14. Novelty and opportunity map

| Confidence | Supported judgment | Decision or experiment |
|---|---|---|
| Established in tested settings | Position, task difficulty and lexical overlap change effective context use [03, 11, 20]. Retrieval policy changes what the generator sees [04, 14, 25] | Include position, paraphrase and retrieval controls in regression tests |
| Emerging | Incremental strategy memory [09, 16], self-directed compaction [10] and explicit update training [17] have promising but task-dependent results | Compare against fixed recency, full history and simple masking with the same model |
| Underexplored in this sample | Joint measurement of time-sensitive facts, verifiable provenance and recovery cost across multiple handoffs | Build a paired test with conflicting updates and reproducible versus one-time observations |

### Recommended study

Construct two versions of each task. In one, a critical observation can be recovered by reopening a file. In the other, it appears only once. Later provide a correction, vary its position, and ask both a current and a historical question after handing the task to a second agent.

Compare full history where feasible, a recent window, masked outputs, a generated summary and a dated record with links to original observations. Use identical task pairs, models and tool permissions. Match the bounded policies on active tokens and report full history separately as a reference. Include a condition with verified evidence supplied directly to localize reader errors.

Report paired differences with confidence intervals for completion, stale answers, historical accuracy, valid source links, abstention, cost per success and 95th-percentile latency. Count the cost of restoring hidden evidence. Hold out entire users and task families. The hypothesis is that linked records help most when evidence cannot be recreated. If the advantage disappears at equal cost or historical accuracy falls, the proposed policy has not earned the added complexity.

## 15. Search log and remaining gaps

### Query ledger

Representative query strings and anchors are grouped below. Search ranking changes over time. The ledger supports rerunning a comparable search, without promising identical results.

| Family | Queries or title anchors |
|---|---|
| A · Exact | `context engineering LLM agents survey 2025 2026 arxiv`, `context engineering agents benchmark 2026 context management environment arxiv` |
| B · Model first | `site:arxiv.org "MemGPT: Towards"`, `"Self-RAG: Learning"`, `"Agentic Context Engineering" Zhang ACE` |
| C · Task first | `context management observation masking summarization simplicity`, `tool retrieval ToolRet benchmark tool selection API context` |
| D · Modality first | `agent context engineering multimodal context images benchmark`, `"LoCoMo" very long-term conversational memory Maharana` |
| E · Historical | `context engineering ubiquitous computing historical context aware Dey`, `retrieval augmented generation REALM 2020` |
| F · Reviews and benchmarks | `"Memory in the Age of AI Agents" survey`, `"LongMemEval: Benchmarking"`, RULER and NoLiMa |
| G · Recent | `"LongMemEval" memory agent benchmark 2026 stale updates provenance`, `"LongMemEval" "LoCoMo" benchmark 2026 deleting forgetting memory benchmark agent source attribution` |
| H · Artifacts | GitHub title and author searches for LLMLingua, ACE, Letta, Complexity Trap, ToolRet, EvalMem, FLARE and NoLiMa. Hugging Face searches for compression weights |
| I · Author and lab | `site:microsoft.com research llmlingua Jiang`, `site:jetbrains.com research agent context management 2026 Lindenbauer`, `site:allenai.org OpenScholar Asai SelfRAG` |
| J · Citation anchors | `"Dynamic Cheatsheet" test time Suzgun arxiv`, `"The Complexity Trap" context 2026 coding agent masking`, full-text checks in section 12 |
| K · Translation | `site:cordis.europa.eu retrieval augmented generation LLM project`, `site:nsf.gov award retrieval augmented generation LLM project`, `site:patents.google.com "context" "large language model" prompt compression` |

### Deduplication and audit

Publication identifiers and normalized title, author and project identity were used to group versions. Examples include [LoCoMo’s preprint](https://arxiv.org/abs/2402.17753) and ACL article, [OpenScholar’s earlier title](https://arxiv.org/abs/2411.14199) and Nature article, and ACE’s 2025 preprint and 2026 revision. Distinct methods sharing a repository remain separate. Counts describe retained entries only.

In the audit, **Y** means checked, **P** means partial or a related-work search, and **—** means unchecked or inapplicable. “Project” covers a public project or implementation signal. Funding and patents were searched by topic only. No per-work grant, patent or trial clearance is implied.

| Strong IDs | References | Forward or related | Author or team page | Code, model or data | Project |
|---|---|---|---|---|---|
| 01 | P | P | — | P | P |
| 02, 18, 19 | P | P | Y | P | Y |
| 03, 04 | — | P | — | Y | P |
| 05 | — | P | Y | Y | Y |
| 06, 09, 16 | P | P | P | Y | Y |
| 07, 08 | Y | P | Y | Y | Y |
| 10 | Y | P | — | P | P |
| 11 | P | Y | — | Y | Y |
| 12, 13 | P | Y | Y | Y | Y |
| 14, 15 | — | P | Y | Y | Y |
| 17 | Y | P | — | Y | Y |
| 20 | Y | P | — | Y | Y |
| 21 | P | P | Y | Y | Y |
| 22, 23 | — | P | — | Y | Y |
| 24, 25 | — | P | P | P | P |

The initial set was IDs 01–10. The first expansion retained 11–19 through benchmark, compression, memory and author links. The second retained 20–25 through follow-up diagnostics, retrieval projects and related searches. These mixed expansion rounds added 9/10 and 6/19 strong records relative to their starting pools. Neither met the below-5% criterion. Some references and author pages remain unchecked, and citation indexes did not supply complete forward lists. **Search saturation was not reached.** The proposed opportunity is a research hypothesis, with no claim of priority.
