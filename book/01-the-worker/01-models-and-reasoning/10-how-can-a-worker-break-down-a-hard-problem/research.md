# Research · How can a worker break down a hard problem?

[Guide 01.17](README.md)

## Evidence

Verified 2026-12-08. Scope: decomposition as a way to reason through a repair; execution and coordination belong to later guides.

- **01.17 — dependent subquestions.** Zhou et al., *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models*, ICLR 2023, [arXiv v3, 16 April 2023](https://arxiv.org/html/2205.10625v3), §2 and Figure 1: separate decomposition from solving, and supply earlier answers to later subproblems. §5 reports difficulty transferring decomposition prompts across and within domains. This establishes the historical method, not a recommendation to force every current model through separate prompts. The experiments used older models including code-davinci-002; no benchmark results or present-day performance claims are carried into this guide.
- **01.17 — use the simplest adequate structure.** Anthropic, *Building effective agents*, 19 December 2024, [“When (and when not) to use agents,” “Workflow: Prompt chaining,” “Agents”](https://www.anthropic.com/research/building-effective-agents): describes simplicity, intermediate checks and environment feedback. This is engineering experience, not a controlled comparison. The page now warns that its tooling landscape has changed; this guide uses the enduring design distinctions, not its product inventory.
- **01.17 — reasoning versus an executed chain.** Anthropic, [*Prompting best practices*, “Chain complex prompts”](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts), current documentation accessed 2026-12-08: distinguishes multistep reasoning from explicit sequential API calls whose intermediate outputs can be inspected. This supports the distinction; it does not prove which setup is best for this repair.

## Constructed teaching example

Our example supplies Ava / West / $20, Ben / East / $30, Mia / West / $40; an authoritative rule says West sales include West rows only; a supplied observation shows the faulty calculation includes all three rows and returns $90. Intended West selection is Ava and Mia, whose sum is $60. The proposed change is to apply the requested region before summing. After changing it, required whole-report checks compare West with $60 and all regions with $90, using the unchanged source rows and independently calculated answers. These are expected results, not executed tests or model transcripts.

The outline's repair is a report repair rather than a physical-door scenario. It uses familiar tables and makes the intermediate evidence inspectable. The three questions and checks are our teaching design. In a real investigation the observed inputs, rule or implementation might differ; a numerical match alone does not establish the cause. Verify the actual calculation before selecting a repair. A wrong split or an unchecked intermediate result can mislead the rest of the investigation.

## Boundaries

01.03 introduces more computation versus missing information. Here the rule and observed calculation are supplied so decomposition can be shown without guessing. 01.18 owns when to ask for missing facts or decisions. 01.29 owns plan revision during tool execution; 12.10 owns the dependency-aware work graph. No live product, screenshots, deployment, performance comparison or hands-on exercise is claimed. No material evidence gap remains for this bounded explanation.
