# Understanding Context · evidence log

[Research report](report.md) · 14 December 2026 · independent Rapid run

## Search design before collection

A covers per-call assembly and control. B covers behavioral evidence that models use particular inputs. A×B needs a concrete assembly intervention linked to an observed outcome. A treatment that changes document position alone can inform B without modeling a harness. A benchmark that merely includes code need not test a coding assistant.

| Axis | Terms and branches to try | Neighbors and exclusions |
|---|---|---|
| Problem | context window, context engineering, prompt construction, working memory | advertised limit, available repository vs delivered tokens, exclude general organizational context |
| Mechanism | retrieval failure, truncation, summarization, lost in the middle, distraction, instruction conflict | “rot” and “pollution” as search handles, exclude stale weights and literal decay |
| Data | messages, tool schemas, call traces, repository files, agent instructions, long documents | chat transcript vs request record, exclude unobserved internal reasoning |
| Task | coding, QA, rule adherence, file access, retrieval, end-to-end success | locating a string vs reasoning over it |
| Model | generative language model, LLM, transformer, retrieval-augmented generation (RAG), earlier language modeling | agent loop vs isolated inference, exclude human memory |
| Setting | API, editor, coding agent, skill discovery, hook, compaction, subagent | security boundary vs instruction priority |
| Artifact | papers, survey, benchmark, repository, data card, team page, protocol, product docs, patent and funding signals | disease and trials out of domain |

Seed · [The Complexity Trap](https://arxiv.org/html/2508.21433v3) compares masking and summarization under a shared agent and benchmark. Its Table 1 reports costs and resolution together.

Snowball · References 15, 16 and 35 in that paper led to [CTIM-Rover](https://aclanthology.org/2025.realm-1.30/), [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) and [SWE-agent](https://arxiv.org/pdf/2405.15793). Only the first added a work. In the other direction [Mehtiyev, references 3–4](https://arxiv.org/html/2611.09802v1) cites both AGENTS.md comparisons.

Coverage · 30 distinct retained works and product features. Initial screen 24 with 19 strong, expansion 6 with 4 strong. One round added 4/19 or 21% relative to initial strong works, including cross-task memory. No saturation.

## Coverage and intersections

Search used public web indexing and direct opens. Five broad families are papers and reviews, technical documentation, artifacts, team pages, and project or IP records. Credit a strong item once by primary evidence type. Supplementary URLs do not inflate counts.

| Source family | Status | Queries | Strong additions |
|---|---|---|---|
| PubMed, PMC, Europe PMC, biomedical preprints, clinical trials and clinical datasets | Not relevant | No clinical target | 0 |
| Scholar, WoS, Scopus | Pending | No direct database run | 0 |
| Semantic Scholar, Crossref, OpenAlex | Pending | Citation paths manually checked instead | 0 |
| arXiv and OpenReview | Searched | A, G, T, J, P | 6 (2, 6, 11, 24, 26, 27, including COLM via arXiv) |
| Proceedings and journals | Searched | B–F, G, J, T, I | 9 (1, 3–5, 7–10, 25, including two workshop records checked via team or preprint) |
| Official API and editor references | Searched | H, T, J, P | 8 (12–18, 28) |
| GitHub, Hugging Face, project pages | Searched | D, G4, I, J, P | 0 separate, linked artifacts |
| Institution and author pages | Searched | I, J7 | 0 separate |
| NSF, CORDIS | Searched via web | K2, K3 | 0, NSF hit was a paper |
| Google Patents | Searched | K1 | 0 |
| Companies, technical announcements | Searched | H, I, P7 | 0 additional, general news pending |

Two tracks. Both strong and bridge ≥75 gives eight explicit intersections (1–6, 24, 25). Assembly only gives eight (12–18, 28). Behavior only gives seven (7–11, 26–27). No third track. In particular 27 varies conversation format too broadly for an exact bridge.

## Score components and checks

One reader's ordinal judgments of topical fit. For each track add problem /30, task /20, modality /20, method /20, direct link /10. Use higher track for inclusion. Bridge adds direct A /30, direct B /30, shared mechanism /20, integrated experiment /20. A formal interface rates highly for assembly and lacks a behavioral intervention. Authority and evidence quality are separate. Small score differences have little meaning.

Checks in order are backward references, citations or related work, author or team page, artifact, and project or funding signal. Y means a linked record or substantive entry was found, P means partial or pending, dash inapplicable to reference docs. A dataset described in a paper counts as an artifact signal. For docs, the vendor project and its documented interface count. No inference about grant, IP, trial or deployment status from a project signal. No per-work patent clearance or downloaded weights.

| ID · route | Candidate | A | B | Bridge | Checks |
|---|---|---|---|---|---|
| 1 · A | [Gloaguen et al. · Evaluating AGENTS.md](https://arxiv.org/html/2602.11988v3) | 30 20 20 20 10 = 100 | 29 20 20 19 10 = 98 | 30 30 20 20 = 100 | Y Y Y Y Y |
| 2 · G2 | [Lulla et al. · Impact of AGENTS.md](https://arxiv.org/html/2601.20404v2) | 28 19 20 18 10 = 95 | 27 16 20 19 10 = 92 | 28 25 20 18 = 91 | Y Y P Y Y |
| 3 · G1 | [Lindenbauer et al. · The Complexity Trap](https://arxiv.org/html/2508.21433v3) | 30 20 20 20 10 = 100 | 29 20 20 20 10 = 99 | 30 30 20 20 = 100 | Y P Y Y Y |
| 4 · C | [Yang et al. · SWE-agent](https://arxiv.org/pdf/2405.15793) | 29 20 20 20 10 = 99 | 26 20 20 19 10 = 95 | 30 28 20 20 = 98 | Y Y Y Y Y |
| 5 · D | [Zhang et al. · RepoCoder](https://aclanthology.org/2023.emnlp-main.151/) | 27 16 20 19 9 = 91 | 24 16 20 18 8 = 86 | 26 24 19 18 = 87 | P P P Y Y |
| 6 · G1 | [Sam-Bodden · What Context Does a Coding Agent Actually Need to Act?](https://arxiv.org/html/2607.09691v1) | 28 19 20 19 10 = 96 | 28 19 20 20 10 = 97 | 29 28 20 20 = 97 | Y P P Y Y |
| 7 · B | [Liu et al. · Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) | 18 10 15 12 6 = 61 | 30 20 19 20 10 = 99 | 12 30 10 0 = 52 | P Y Y Y Y |
| 8 · G4 | [Modarressi et al. · NoLiMa](https://proceedings.mlr.press/v267/modarressi25a.html) | 15 9 14 10 5 = 53 | 30 20 19 20 10 = 99 | 9 30 8 0 = 47 | Y P Y Y Y |
| 9 · G5 | [Du et al. · Context Length Alone Hurts](https://aclanthology.org/2025.findings-emnlp.1264/) | 19 12 16 11 7 = 65 | 30 19 19 20 10 = 98 | 13 30 10 0 = 53 | Y P P P Y |
| 10 · G6 | [Shi et al. · Easily Distracted](https://proceedings.mlr.press/v202/shi23a) | 12 8 12 8 5 = 45 | 27 17 15 18 8 = 85 | 8 27 6 0 = 41 | P P P Y P |
| 11 · G7 | [Wallace et al. · Instruction Hierarchy](https://arxiv.org/abs/2404.13208) | 19 14 17 12 8 = 70 | 26 17 17 17 9 = 86 | 16 25 12 0 = 53 | P P P P P |
| 12 · H1 | [Microsoft · Debugging agent work](https://code.visualstudio.com/learn/foundations/debugging-and-whats-happening-behind-the-scenes) | 30 20 20 19 10 = 99 | 18 11 18 10 6 = 63 | 30 12 10 0 = 52 | – – Y Y Y |
| 13 · H2 | [OpenAI · Responses](https://developers.openai.com/api/reference/python/resources/responses/methods/create) | 29 19 20 20 10 = 98 | 16 8 16 8 5 = 53 | 29 7 5 0 = 41 | – – Y Y Y |
| 14 · H4 | [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) | 30 20 20 20 10 = 100 | 16 9 16 9 5 = 55 | 30 8 6 0 = 44 | – – Y Y Y |
| 15 · H5 | [Anthropic · How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) | 30 20 20 20 10 = 100 | 17 9 19 10 6 = 61 | 30 9 7 0 = 46 | – – Y Y Y |
| 16 · H7 | [Anthropic · Hooks](https://code.claude.com/docs/en/hooks) | 28 20 20 19 10 = 97 | 16 10 16 8 6 = 56 | 28 8 6 0 = 42 | – – Y Y Y |
| 17 · H8 | [Anthropic · Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) | 29 19 20 19 10 = 97 | 16 8 16 9 5 = 54 | 29 7 6 0 = 42 | – – Y Y Y |
| 18 · H3 | [Anthropic · Tool reference](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference) | 29 19 20 19 10 = 97 | 16 8 16 9 5 = 54 | 29 7 6 0 = 42 | – – Y Y Y |
| 19 · E | [Brown et al. · Few-Shot Learners](https://proceedings.nips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html) | 13 8 13 10 5 = 49 | 21 12 14 16 8 = 71 | 7 19 6 0 = 32 | outside strong set |
| 20 · F | [Sun et al. · Data Foundations](https://aclanthology.org/2026.tacl-1.81/) | 11 7 12 9 4 = 43 | 21 13 15 14 7 = 70 | 7 21 5 0 = 33 | outside strong set |
| 21 · K1 | [Summarizing chat sessions](https://patents.google.com/patent/US20260281066A1/en) | 21 12 17 12 6 = 68 | 10 5 12 6 3 = 36 | 20 4 4 0 = 28 | outside strong set |
| 22 · K3 | [BrainAlign](https://cordis.europa.eu/project/id/101221906) | 6 3 6 4 2 = 21 | 12 5 8 8 3 = 36 | 2 9 2 0 = 13 | outside strong set |
| 23 · G8 | [Gabriel et al. · AI agent ethics](https://arxiv.org/pdf/2509.10289#page=2) | 8 6 7 6 3 = 30 | 6 6 6 6 2 = 26 | 4 4 1 0 = 9 | outside strong set |
| 24 · A | [Mehtiyev et al. · When Instruction Files Go Stale](https://arxiv.org/html/2611.09802v1) | 29 20 20 19 10 = 98 | 29 20 20 20 10 = 99 | 29 30 20 20 = 99 | Y P P Y Y |
| 25 · J3 | [Lindenbauer et al. · CTIM-Rover](https://aclanthology.org/2025.realm-1.30/) | 26 18 20 18 9 = 91 | 25 18 20 18 9 = 90 | 26 25 18 19 = 88 | P Y Y P Y |
| 26 · J8 | [Hsieh et al. · RULER](https://arxiv.org/abs/2404.06654) | 14 9 14 10 5 = 52 | 30 20 19 20 10 = 99 | 9 30 7 0 = 46 | Y Y Y Y Y |
| 27 · P4 | [Laban et al. · Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) | 22 14 17 13 8 = 74 | 27 18 18 18 9 = 90 | 18 26 13 12 = 69 | P P P P P |
| 28 · P1 | [Ollama · Local context setting](https://docs.ollama.com/faq) | 29 19 18 20 10 = 96 | 14 8 13 8 5 = 48 | 28 7 5 0 = 40 | – – Y Y Y |
| 29 · P5 | [Y. Liu · Length Is Cheap](https://arxiv.org/abs/2611.04169) | 12 8 13 8 5 = 46 | 25 14 15 14 6 = 74 | 8 24 6 0 = 38 | outside strong set |
| 30 · P7 | [OpenAI · SWE-bench Verified limitations](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) | 12 9 15 9 5 = 50 | 18 13 17 12 6 = 66 | 9 15 6 0 = 30 | outside strong set |

## Query record

Exact queries by route. First-hit links record discovery, including false leads. Only the scored set contributes to synthesis. A–F are intersection, model, task, modality, historical and survey queries. G samples recent studies, H features, I teams and artifacts, K projects, T title and documentation checks, J citation and entity follow-up, P targeted probes. Numerical IDs are local to this report.

| Route | Query | Result |
|---|---|---|
| A | coding agent context file AGENTS.md evaluation instructions cost ETH arxiv | [first hit](https://arxiv.org/abs/2602.11988) |
| B | long context LLM position Lost in the Middle TACL paper authors | [first hit](https://aclanthology.org/2024.tacl-1.9/) |
| C | SWE-agent agent computer interfaces file viewer context history abridged ablations paper | [first hit](https://proceedings.nips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html) |
| D | repository context retrieval iterative code completion RepoCoder EMNLP repository | [first hit](https://aclanthology.org/2023.emnlp-main.151/) |
| E | Language Models are Few-Shot Learners without gradient updates in-context 2020 NeurIPS | [first hit](https://proceedings.nips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html) |
| F | long context survey effective capacity LLM long context evaluation survey 2025 benchmark ACL | [first hit](https://aclanthology.org/2026.tacl-1.81/) |
| G1 | site:arxiv.org coding agent context management observation masking summarization complexity trap JetBrains | [first hit](https://arxiv.org/abs/2508.21433) |
| G2 | site:arxiv.org coding agents context file AGENTS.md contradictory efficiency time cost 2026 | [first hit](https://arxiv.org/abs/2602.11988) |
| G3 | site:aclanthology.org RULER real context size long context language models | [first hit](https://aclanthology.org/2026.findings-acl.640.pdf#page=7) |
| G4 | NoLiMa long context latent matching proceedings ICML github | [first hit](https://proceedings.mlr.press/v267/modarressi25a.html) |
| G5 | site:arxiv.org context length alone hurts LLM performance perfect retrieval same distractors | [first hit](https://arxiv.org/abs/2510.05381) |
| G6 | site:proceedings.mlr.press language models irrelevant context GSM-IC distraction | [first hit](https://proceedings.mlr.press/v202/shi23a) |
| G7 | site:arxiv.org instruction hierarchy privilege instructions LLM training Wallace | [first hit](https://arxiv.org/abs/2404.13208) |
| G8 | site:arxiv.org 2026 agent timing delivering instructions coding agents context just in time rules loading | [first hit](https://arxiv.org/pdf/2509.10289#page=2) |
| H1 | site:code.visualstudio.com copilot troubleshoot chat debug view raw request system tools JSON logs sensitive | [first hit](https://code.visualstudio.com/learn/foundations/debugging-and-whats-happening-behind-the-scenes) |
| H2 | site:developers.openai.com responses API context window truncation auto disabled compaction encrypted | [first hit](https://developers.openai.com/api/reference/python/resources/responses/methods/create) |
| H3 | site:platform.claude.com tool search defer_loading tool definitions token counts | [first hit](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference) |
| H4 | site:developers.openai.com function calling tool definition counts input tokens tool search tool outputs | [first hit](https://developers.openai.com/api/docs/guides/tools) |
| H5 | site:code.claude.com subagents skills metadata loaded context separate hooks PreToolUse deny | [first hit](https://code.claude.com/docs/en/how-claude-code-works) |
| H6 | site:code.claude.com skills context descriptions auto load fork | [first hit](https://code.claude.com/docs/en/how-claude-code-works) |
| H7 | site:code.claude.com hooks pretooluse deny permissionDecision posttooluse | [first hit](https://code.claude.com/docs/en/troubleshooting) |
| H8 | site:platform.claude.com compaction context editing threshold clearing tool uses | [first hit](https://platform.claude.com/docs/en/build-with-claude/context-editing?s=15) |
| H9 | site:developers.openai.com agents sdk tracing sensitive data enabled capture | [first hit](https://developers.openai.com/api/docs/guides/agents/integrations-observability) |
| T1 | "Length Is Cheap, Competition Is Not" authors site:arxiv.org | empty |
| T2 | "RULER: What’s the Real Context Size" EMNLP Hsieh site:aclanthology.org | [first hit](https://aclanthology.org/2026.findings-acl.1380.pdf#page=11) |
| T3 | site:openreview.net "Evaluating AGENTS.md" ICML 2026 | [first hit](https://openreview.net/pdf?id=0DyJeJ3iia#page=1) |
| T4 | site:aclanthology.org "Context Length Alone Hurts" Du | [first hit](https://aclanthology.org/2025.findings-emnlp.1264/) |
| T5 | site:openreview.net "The Complexity Trap" context management workshop | [first hit](https://openreview.net/pdf/741655130e873bac88076fafdbc4e5114e87a6a3.pdf#page=1) |
| T6 | site:developers.openai.com "tokens" function calling injected context strict function_call_output | [first hit](https://developers.openai.com/api/docs/guides/function-calling?site_locale=en) |
| T7 | site:code.claude.com/docs/en/hooks "permissionDecision" deny PreToolUse | empty |
| T8 | site:developers.openai.com compaction encrypted item input context window guidance | [first hit](https://developers.openai.com/api/docs/guides/compaction?site_locale=en) |
| I1 | site:sri.inf.ethz.ch Gloaguen AGENTbench evaluating agents.md github | [first hit](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd) |
| I2 | site:jetbrains.com research agent context observation masking Lindenbauer github | [first hit](https://kairos.jetbrains.com/research/publications/complexity-trap) |
| I3 | site:princeton.edu SWE-agent SWE-bench Yang Jimenez NLP Github | [first hit](https://researchcomputing.princeton.edu/services/research-software-engineering/rse-projects) |
| I4 | site:stanford.edu Nelson Liu lost middle github long context | [first hit](https://cs.stanford.edu/~nfliu/papers/lost-in-the-middle.tacl2023.pdf#page=1) |
| I5 | site:research.nvidia.com RULER long context github Hsieh | [first hit](https://research.nvidia.com/labs/nemotron/Nemotron-3/) |
| I6 | site:github.com JetBrains research complexity trap context management observation masking | [first hit](https://github.com/JetBrains-Research/the-complexity-trap/blob/main/README.md) |
| I7 | site:huggingface.co datasets SWE-bench Verified princeton | [first hit](https://huggingface.co/datasets?search=swe-bench) |
| I8 | site:github.com github Gloaguen agentbench AGENTS.md | [first hit](https://github.com/agentpatterns-ai/website/blob/main/instructions/evaluating-agents-md-context-files.md) |
| K1 | site:patents.google.com context window prompt truncation summarization language model tools | [first hit](https://patents.google.com/patent/US20260281066A1/en) |
| K2 | site:nsf.gov award long context language models retrieval evaluation language model prompts | [first hit](https://par.nsf.gov/servlets/purl/10462290#page=7) |
| K3 | site:cordis.europa.eu long context language models RAG retrieval EU grant | [first hit](https://cordis.europa.eu/project/id/101221906) |
| J1 | "The Complexity Trap" "observation masking" coding agent 2026 cites Lindenbauer site:arxiv.org context | [first hit](https://arxiv.org/abs/2508.21433) |
| J2 | "Evaluating AGENTS.md" Gloaguen "Lulla" without files 2026 site:arxiv.org | empty |
| J3 | site:aclanthology.org CTIM rover episodic memory software agents Lindenbauer | [first hit](https://aclanthology.org/2025.realm-1.30/) |
| J4 | "lost in the middle" "RULER" "NoLiMa" long context papers cite 2026 LLM site:arxiv.org | [first hit](https://arxiv.org/abs/2611.09554) |
| J5 | "Context Length Alone Hurts" critiques "Du" 2026 filler visible performance site:arxiv.org | empty |
| J6 | "SWE-agent" history processor ablation last 5 observations site:arxiv.org | [first hit](https://arxiv.org/pdf/2609.08318#page=6) |
| J7 | site:github.com "Lost in the Middle" nfliu | [first hit](https://github.com/nelson-liu) |
| J8 | site:github.com RULER NVIDIA benchmark real size 2024 | [first hit](https://github.com/NVIDIA/RULER/blob/main/README.md) |
| J9 | site:github.com ETH SRI CTXbench benchmark github agents Gloaguen | [first hit](https://github.com/eth-sri/agentbench/blob/main/README.md) |
| J10 | site:developers.openai.com function tool "count" "context" function definitions input tokens pricing | [first hit](https://developers.openai.com/api/docs/guides/function-calling?strict-mode=disabled) |
| J11 | site:platform.claude.com tool input tokens pricing definitions system prompt cost | [first hit](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) |
| J12 | site:arxiv.org timing early late instructions coding agent "just-in-time" deferred loading tool contexts | [first hit](https://arxiv.org/pdf/1409.3144#page=2) |
| P1 | site:docs.ollama.com num_ctx context length API set context window ollama ps | empty |
| P2 | site:docs.ollama.com context length memory VRAM settings Ollama model | empty |
| P3 | site:arxiv.org context agent tool progressive disclosure coding agents skill context timing files on-demand evaluation | [first hit](https://arxiv.org/abs/2607.17598) |
| P4 | site:arxiv.org LLM agent instructions multi-turn conversations get lost in multi-turn Laban sharded | [first hit](https://arxiv.org/abs/2505.06120) |
| P5 | site:arxiv.org 2611.04169 length is cheap attention predicts context rot | [first hit](https://arxiv.org/abs/2611.04169) |
| P6 | site:aclanthology.org Hsieh RULER 2024 emnlp real 13 tasks 32k | [first hit](https://aclanthology.org/2025.emnlp-main.970.pdf#page=23) |
| P7 | site:openai.com SWE-bench Verified contamination no longer evaluating frontier coding | [first hit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) |
| P8 | site:github.com SWE-agent SWE-bench Princeton SWE-agent repo | [first hit](https://github.com/SWE-agent) |
| P9 | site:aclanthology.org RepoCoder authors code completion retrieval benchmark 2023 | [first hit](https://aclanthology.org/2023.emnlp-main.151/) |

## Version and access audit

Merged by DOI where supplied, then arXiv ID, normalized title and author, or canonical project URL. A duplicate version, a project mirror or a second page explaining one mechanism is not another experiment. These are retained records, not a count of every search hit. In particular:

- [Liu 2307.03172](https://arxiv.org/abs/2307.03172) → TACL 2024. [RepoCoder 2303.12570](https://arxiv.org/abs/2303.12570) → EMNLP 2023. [NoLiMa 2502.05167](https://arxiv.org/html/2502.05167v1) → ICML 2025. [Du 2510.05381](https://arxiv.org/html/2510.05381v1) → EMNLP Findings. [RULER HTML](https://arxiv.org/html/2404.06654v1) and NVIDIA code counted once.
- [SWE-agent proceedings](https://proceedings.nips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html) matched the PDF by title and author. Versioned HTML failed. The adjacent [Loong benchmark](https://aclanthology.org/2024.emnlp-main.322/) was a wrong venue lookup for RULER and outside the scored shortlist.
- Gloaguen's [workshop record](https://www.sri.inf.ethz.ch/publications/gloaguen2026agentsmd) and revised v3 share a work. Use v3 for numbers. Older public harness names differ from CTXbench. [Complexity Trap workshop](https://openreview.net/pdf/741655130e873bac88076fafdbc4e5114e87a6a3.pdf) and v3 merged.
- [Progressive disclosure 2607.17598](https://arxiv.org/abs/2607.17598) abstract and HTML were inaccessible and the search excerpt insufficient. No score. Item 29 had a complete indexed abstract from P5 but abstract page, HTML and PDF failed direct access. Treat as a lead only. No finding depends on it.
- Direct documentation opens recovered hooks and Ollama after empty searches. Some targeted citation queries returned nothing or unrelated compilation papers. An absent hit is not a negative result. Other papers vary from abstract-level checks to inspection of methods, tables and references. No fresh benchmark executions or captured requests.
