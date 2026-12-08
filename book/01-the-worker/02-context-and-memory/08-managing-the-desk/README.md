# How do we manage context?

**Guide ID:** 01.06

**Status:** Illustrated draft

Manage context by choosing sufficient information for the current task, keeping it useful as work changes, and saving important state where it can be retrieved later. This ongoing selection is **context engineering**. It covers evidence and history as well as the wording of your prompt. Anthropic describes it as curating the information supplied across successive model requests. [Anthropic: context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#context-engineering-vs-prompt-engineering)

![Three illustrated panels show an approved July rule selected from stored records into a focused task folio, unrelated pages set aside, and a saved handoff read alongside the original rule into a later request.](01.06-manage-context.png)

The picture follows July's approved churn rule from the earlier guides. **Select:** the record supplies both “30 days inactive” and “July only.” **Keep focused:** the active folio carries the task, rule, approval and source, while other pages remain available outside it. **Save and reload:** a separate notebook preserves a handoff; later work reads that note and reopens the source. These are invented teaching records and a proposed working practice, not a captured agent run or a complete churn definition.

Start with the outcome and scope: “Explain July's approved rule and cite its approval.” Include the applicable instructions and enough source content to establish the answer. Keep the source location, revision and approval with consequential details. A path helps the agent find a record; its contents must still be supplied or read. VS Code assembles context for each model request, and an indexed repository is not automatically included in full. [Microsoft: context assembly and workspace indexing](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

Revisit that selection as the task develops. A comparison of revisions now needs the older rule too. An August question needs August evidence; the July approval cannot establish it. Set aside unrelated material and repeated output when the runtime permits, while retaining needed constraints and evidence. Leave room for generation within the [context budget](../06-what-is-a-context-budget/README.md). Focus means sufficient information for this question, rather than the fewest possible words. [Anthropic: the anatomy of effective context](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#the-anatomy-of-effective-context)

Before stopping or changing conversations, save a short handoff in an approved project record. We recommend recording the goal and scope, completed work and its checks, the next action, source references, and unresolved questions. Save approved decisions in their authoritative location; an agent's progress note does not approve a new rule. Anthropic's structured note-taking pattern likewise stores notes outside the context window and reads them back later. [Anthropic: structured note-taking](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#structured-note-taking)

On resuming, read the handoff, check the current project state and reopen consequential sources. Confirm that their revision and applicability still match the task. If the source is missing, inaccessible or contradictory, surface that uncertainty before proceeding. A note saying “July rule checked” cannot replace the actual approval when its details matter.

The runtime controls what it retains and compacts; exact behavior varies. VS Code can summarize older conversation, losing some detail, and offers fresh chats or sessions for work that does not need the current history. Saved files can remain available across that change, but must be included or retrieved to inform a later response. Starting fresh does not itself erase saved project knowledge. [Microsoft: context limits and compaction](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction)

The desk is selected working input, not the project's only record. The next guide examines what it means to retain information as memory.

**Keep context focused; keep important work recoverable.**

[Topic overview](../README.md) · [Supporting research](research.md)
