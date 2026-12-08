# What changes in a fresh session?

**Guide ID:** 01.25

**Status:** Illustrated draft

A fresh conversation changes the information available for the next decision. The project can still exist in the same repository while the earlier discussion is absent from the new chat. In VS Code, other chats do not automatically inherit conversation history; retained instructions and memory can supply context when discovered and included. [Microsoft: why context matters](https://code.visualstudio.com/docs/agents/concepts/context#why-context-matters)

![An earlier conversation is closed and not supplied to the new chat. In the same project records, an approved July rule and a handoff about unapproved August each have their own read arrow into a new conversation's current context. July is verified; August remains unknown.](01.25-fresh-session.png)

Read the picture from left to right. “We also discussed August…” stays with the closed conversation. The retained records tell a more precise story: the approved rule covers **July only**, using **30 days inactive**, at **decision v1**. The handoff says to check August and explicitly records that its rule is unapproved. After reading both, the new conversation has evidence for July and an unresolved question about August. A remembered next step cannot extend an approval.

These are invented teaching records continuing the previous guides' example, not a captured run or a complete churn definition. “Verified” means the pictured July statement was checked against decision v1; it does not establish a correct implementation or completed August work. The arrows show information entering context, not files moving between repositories.

Separate what is stored from what is available now:

| At the boundary | What to check |
| --- | --- |
| Earlier messages and observations | Were they explicitly supplied, summarized or restored? Unsupplied discussion cannot guide this request. |
| Repository and project records | Are the same files and revisions accessible, and have the relevant parts been read? |
| Configured instructions and memory | What does this runtime retain and retrieve for this conversation? |
| Current working context | Does it contain the goal, applicable evidence and unresolved questions needed for the next decision? |

“Fresh session” is not a universal reset command. For this comparison it means a new conversation without the old discussion, using the same retained project records. Resuming a saved thread differs from starting another one. LangGraph, for example, distinguishes checkpointed thread state from memory stored across threads. [LangGraph: memory overview](https://docs.langchain.com/oss/python/concepts/memory)

We recommend a short, discoverable handoff with references that the next worker can reopen. For the pictured example it could preserve:

| Handoff field | Example content |
| --- | --- |
| Goal and scope | Establish whether an approved August inactivity rule exists. July's approval is limited to July. |
| Sources and revisions | Approved July decision v1; point to its actual location in the project. |
| Progress and checks | July wording checked against v1. No August calculation or implementation verified. |
| Unknowns | August approval has not been established. |
| Next step and stop condition | Find the authoritative August decision. If it is missing or inaccessible, report the gap before calculating August churn. |

Before stopping real work, replace those descriptions with the actual paths or links, revision, current work location, and check results. Distinguish completed work from intended work. At the next start, reopen the records, inspect the current state and confirm which claims still hold. Anthropic's long-running-agent example similarly uses progress notes, Git history and startup checks to orient later sessions; that is an engineering example, not a guarantee for every runtime. [Anthropic: getting up to speed](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents#getting-up-to-speed)

**Carry evidence forward, then reopen and verify it.** A useful handoff preserves both what is known and what the next session must still discover.

[Topic overview](../README.md) · [Supporting research](research.md)
