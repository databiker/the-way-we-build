# What context does a model need?

**Guide ID:** 01.05

**Status:** Illustrated draft

The model needs enough information to do **this task**: the desired result, its scope, the instructions that apply, and the evidence needed to support the answer. Include where that evidence came from and why it applies. A repository can contain everything needed while the model's current input still lacks the decisive record.

![A task asks for July's approved churn rule. A shelf holds a superseded 60-day rule, unrelated regional sales and an approved 30-day rule. Only the approved rule, its Data team approval record and the task point into a context folio carrying goal, July scope, evidence, source and approval.](01.05-needed-context.png)

Read the shelf before the folio. Both churn files concern the right topic, but `churn-r1.md` is superseded. The sales file answers a different question. The approval record identifies `churn-r2.md` as the Data team's approved source for July. The blue arrows carry that rule, its approval and the task into **Context for this task**. The excerpts, filenames and approval are invented to make source selection visible; this is neither a complete churn definition nor a recorded model run.

Two tests help choose evidence. **Relevance:** does this information help answer the question at the requested scope? **Authority:** is it the agreed source for that period and decision? A matching filename establishes neither. The approval record matters because it connects a particular revision to July; simply choosing the newest-looking file would lose that reason. Here the useful context includes the 30-day rule *and* the record that makes it applicable. These are engineering checks we recommend, not guarantees supplied by a search tool.

The folio also keeps the goal and scope beside the evidence. “Explain July's approved rule” is a different task from “compare revisions” or “calculate July's churn rate.” Comparing revisions would require both rules. Calculating a rate would require the full calculation definition and the appropriate customer data as well. Excluding information is useful only while the remaining context is sufficient. Anthropic's context-engineering guidance similarly recommends focused information that still fully describes the expected behavior. [Anthropic: the anatomy of effective context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context)

You can supply an important source directly or let the agent find it through available tools. In VS Code, workspace search can locate records and file-reading tools can return their contents; an index does not place the whole repository into every request. Search can miss relevant material. Point to a known authoritative record and inspect what was actually returned. A path is a way to locate evidence, not a substitute for its contents. [Microsoft: workspace search and reading](https://code.visualstudio.com/docs/agents/reference/workspace-context#search-and-read-tools)

Before relying on the answer, check its source, revision and applicability against the actual record. If the July approval is missing or two records conflict, ask for the missing decision or report the uncertainty rather than silently choosing one. Having evidence in context makes an answer possible; it does not establish that the model used it correctly.

The shelf represents discoverable project knowledge; the folio represents selected input, alongside other applicable instructions and history. Saving a rule makes it available for later retrieval, not automatically present in a future request or learned through model training. [Microsoft: context, knowledge and memory](https://code.visualstudio.com/docs/agents/concepts/context#context-knowledge-and-memory) The next guide follows how the agent finds and reads a source.

**Supply the task, sufficient relevant evidence and the basis for trusting it.**

[Topic overview](../README.md) · [Supporting research](research.md)
