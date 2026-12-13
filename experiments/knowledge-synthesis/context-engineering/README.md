# Context engineering

*Research synthesis · 13 December 2026*

An agent can read every word it receives and still have no basis for its answer. In [LOCA-bench](https://arxiv.org/pdf/2602.07962#page=6), an agent found no matches among the first 100 products and stopped. More than 200 products were available. The missing information was a fact about the search itself. **How much of the catalog had the agent actually checked?** [Gemini report][G]

Context engineering determines what information reaches a model at each decision, what persists across decisions and what the system can recover. Across these reports, the evidence that matters falls into two categories. One supports the answer. The other establishes how far the answer can be trusted. A search needs its coverage, a remembered fact needs its effective date, and a summary needs a way back to what it left out. This distinction is an inference from the four reports. [Gemini][G] · [Last30Days][L] · [DeerFlow][D] · [Atlas][A]

## How much evidence is enough?

A system can retrieve a relevant passage while missing most of what the question requires. In [Banerjee et al.](https://aclanthology.org/2026.findings-emnlp.2222.pdf), the top ten passages contained at least one annotated fact for 82% of queries and all annotated facts for 19%. Those figures apply to one retrieval setup. They show how a system can look successful under one definition of relevance and unreliable under another. [DeerFlow, retrieval section][D]

Reading the complete document removes one opportunity to lose evidence. The model still has to use it. [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) found that moving the same evidence within the input changed performance. [NoLiMa](https://arxiv.org/abs/2502.05167) probes a different weakness by reducing word overlap between question and evidence. Together these findings suggest testing whether the system can locate a fact when the user describes it differently, even when it fits comfortably in the window. [Gemini][G] · [DeerFlow][D] · [Atlas §5][A]

### Two readings of the same experiment

[Li et al.](https://aclanthology.org/2024.emnlp-industry.66.pdf) tested a fallback strategy. The model first tries retrieved passages and can request fuller context when it judges them insufficient. The two reports give different GPT-4o averages.

| Reading of the paper | Retrieval with fallback | Full context | Tokens used by fallback relative to full context |
|---|---:|---:|---:|
| [Gemini][G], following Table 1 | 48.89 | 48.67 | 61.4% |
| [DeerFlow][D], reported aggregate | 46.83 | 47.04 | About 61% |

Gemini flags a discrepancy between Table 1 and section 4.3. The ranking reverses. Both readings support similar average scores at substantially lower token use in this experiment. Neither supports declaring a quality winner. The two reports describe one experiment, and the averages can hide failures on questions requiring exhaustive coverage. [Gemini, unresolved questions][G] · [DeerFlow, retrieval section][D]

For the catalog task, the model might see nothing suspicious about an empty first page. A continuation cursor or a count of unchecked items would give the application an independent reason to keep looking. Gemini proposes that design. Its effect on this task remains unmeasured. [Gemini, practical design][G]

## What should survive when history shrinks?

The strongest reason to keep a piece of information is that a later decision may depend on it and there may be no other way to recover it. Three kinds of evidence explain why the answer changes with the task. [Atlas §§5, 13–14][A] · [Gemini][G] · [Last30Days][L]

| Evidence | What happened | What remains uncertain |
|---|---|---|
| Coding benchmark, [The Complexity Trap](https://arxiv.org/abs/2508.21433) | Hiding old tool output reduced mean cost per attempted issue from $1.29 to $0.61. Solve rates were close, 53.4% with raw history and 54.8% with masking. [Gemini][G] · [Atlas][A] | Whether this holds when the original observation cannot be reproduced. |
| Memory benchmark, [Supersede](https://arxiv.org/abs/2606.27472) | GPT-5.4 scored 92% with full context and 77% with bounded, self-maintained memory on a knowledge-update subset. [Atlas §1][A] | How much of the gap transfers to other models or memory policies. |
| Merged software fix, [June, 10 December](https://github.com/sboy99/june/pull/200) | A conversation turn could drop out before a summary covered it. Maintainers added a check to account for removed turns. [Last30Days][L] | Whether a summary that accounts for every turn preserves the meaning of each correction. |

These results address different risks. An old log may be available on disk. A correction in a conversation may be the only record that something changed. Even retaining the latest value can destroy the evidence needed to answer a historical question. A useful memory test therefore asks both what is true now and what was true at a specified earlier time. [Atlas §13][A] · [Gemini, long conversations][G] · [DeerFlow, long sessions][D]

A further distinction matters for systems that learn from previous work. A dated fact can supersede an earlier fact. A successful procedure may remain useful only under the conditions where it worked. Atlas proposes evaluating these separately. The reports contain little direct comparative evidence for how best to store them. [Atlas §5][A]

## Where did the work go?

In a [12 December developer experiment](https://github.com/rakheen-dama/agentic-system-design/pull/2), delegation reduced the additional tokens reaching the parent agent from 1,250 to 442. The job grew from two calls to seven and from about 10 seconds to 49. The agents shared a local inference server. This is one installation, with limited grounds for predicting performance elsewhere. [Last30Days][L]

A separate [compression study](https://arxiv.org/abs/2609.32961) found that some policies used about a third as many tokens yet took 20–80% longer in one configuration. A [GitHub Copilot study](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/10/CompactionBench_preprint.pdf) found that 7.8% of sessions triggered compression and accounted for 44.2% of token consumption. Long sessions already contain more work, so the production figures cannot tell us how much cost compression caused. [DeerFlow, long sessions][D]

The common measurement problem is clear. Counting only the next model input leaves out the work of producing it. Compare the cost per successful task across all attempts and measure elapsed time separately. Include the calls that create summaries, repeat searches or recover discarded evidence. [Gemini, evaluation][G] · [Last30Days][L] · [DeerFlow][D] · [Atlas §13][A]

## Who can change what counts as correct?

A [9 December Context Workbench proposal](https://github.com/rdelgd/context-workbench/pull/1) separates checking a deployed metric against its approved definition from checking an assistant’s answers against a benchmark. A higher score could follow a change to the definition itself. The proposal documents a governance choice and leaves acceptance tests open. [Last30Days][L]

The same issue arises when retrieved material contains instructions. A record can provide evidence about an action without granting permission to perform it. Gemini and DeerFlow recommend enforcing access and action permissions in application code. Together these observations suggest preserving the source, effective date and authority of a claim when passing it between agents. The reports do not quantify how reliably that information survives a handoff. [Gemini][G] · [DeerFlow][D] · [Atlas §13][A]

## The open question

**Can a second agent reconstruct why the first agent believed something, what changed afterward and which evidence is still missing?** The reports cover individual parts of that problem much better than the complete sequence. [Atlas §§13–14][A] · [Last30Days][L] · [DeerFlow, evaluation][D]

Atlas proposes comparing a recoverable observation with one seen only once, introducing a correction and testing both current and historical answers after a handoff. DeerFlow’s reference run adds a useful control. Give the receiving agent the verified evidence directly. If it still fails, improving the handoff alone may leave the error intact. If it succeeds, inspect what the earlier steps selected, discarded or changed. This combined test is a proposal. None of the four reports establishes its outcome. [Atlas §14][A] · [DeerFlow][D] · [Gemini, evaluation][G]

## Sources and limits

This synthesis uses four research reports. Links to underlying studies and projects identify the evidence cited in those reports. Repeated references to the same study count as one source. No experiments were rerun.

- [Gemini Deep Research · #383][G] — *Context engineering for language models and agents*. Benchmark comparisons, a catalog design and evaluation proposals.
- [Last30Days · #384][L] — *Context engineering, 13 November–13 December 2026*. Direct searches failed. The fallback selected 12 matches from 32 GitHub records and added two web sources. These observations cannot establish community consensus.
- [ByteDance DeerFlow · #385][D] — *Context engineering for language models and AI agents*, 13 December 2026. Research brief covering retrieval, session costs and permissions.
- [Research Atlas · #386][A] — *Context engineering for language models and agents*, 13 December 2026. A landscape of 32 works. Two partial rounds of citation and project discovery were still yielding relevant material.

[G]: https://github.com/databiker/the-way-we-build/blob/86fd306a84628a9e3766ff938a67ae564dca2d22/experiments/gemini-deep-research/context-engineering/README.md
[L]: https://github.com/databiker/the-way-we-build/blob/e78df60b0f45c26c240c623f17c0f2cbe70ee215/experiments/last30days/context-engineering/README.md
[D]: https://github.com/databiker/the-way-we-build/blob/328079da141c14302770e8994bec1238e510ed3f/experiments/deerflow-deep-research/context-engineering/README.md
[A]: https://github.com/databiker/the-way-we-build/blob/6f8b76c072944ba93bf4ca9e937b8b3d338ee0af/experiments/research-atlas/context-engineering/README.md
