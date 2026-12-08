# How does an agent make a plan?

**Guide ID:** 01.29

**Status:** Illustrated draft

You ask an AI worker to move the meeting to Wednesday in `meeting.txt`, keeping the meeting time and the reply deadline unchanged. How can it organize the work before it knows what is in the file?

A **plan** is a proposed route from the current situation to the requested outcome. The model uses your goal, constraints and available context to suggest smaller steps. Those steps can include finding missing information, making a change and checking it. The route is **provisional**: later observations may require more specific steps or a different approach. An agent can use feedback from its tools to decide what to do next. [The agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

![Four illustrated stages show a proposed read–update–check plan, a read revealing Tuesday in both the meeting and reply-deadline lines, a revised plan targeting only the meeting line, and an edit followed by a readback showing Wednesday at 10:00 while the reply deadline remains Tuesday at 09:00.](01.29-agent-planning.png)

Start with the pencil plan in panel 1. “Read meeting.txt” comes first because the worker has not yet seen its contents. “Update the meeting day” names the intended change; “Read back and check” names how to inspect the result. None of these lines is evidence that a tool has run. A plan can describe future work accurately while all of it remains undone.

Panel 2 supplies something the plan could not: the file's contents. The **model** requests the read; the **runtime**, the coordinating software around it, applies the session's permission rules, invokes the tool and returns the result to the model. That observation is available when the model chooses the next action. [How a harness handles calls and results](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

The returned sheet has **two Tuesday entries**. The meeting is Tuesday at 10:00; the reply deadline is Tuesday at 09:00. Replacing every “Tuesday” would violate the request. Panel 3 makes the remaining plan more precise: edit the meeting line only, keep the deadline, then verify both lines. The goal stays the same; the observed file changes how the worker proposes to reach it. Environmental feedback can guide agent work, but the model can still misinterpret it. [Planning and feedback](https://www.anthropic.com/research/building-effective-agents#agents)

Panel 4 separates the edit from the readback. In this **constructed example**, tools change the text and then read it again. The final sheet supports the claim that the meeting day changed to Wednesday, its time stayed 10:00 and the reply deadline stayed Tuesday at 09:00. This is an invented walkthrough, not a recording of an executed agent session. It changes a local text file; it does not update a calendar or send an invitation.

When reading an agent's plan, look for the target, constraints, unknowns and checks. Ask for a missing decision when it affects the outcome. For example, if the read returned two different meetings, the worker would need to identify which one you meant before editing. A polished checklist alone cannot resolve that ambiguity.

A separate written plan is useful when the approach is uncertain or a change spans several parts of a project; a small, clear edit can proceed directly. Planning and implementation are separate outcomes, and reviewing a plan is separate from permitting its tool actions. The picture teaches a possible sequence, not a planning algorithm or interface every agent uses. [When to plan and how to review it](https://code.visualstudio.com/docs/agents/run/planning)

Try stopping the picture after panel 3. Could the worker truthfully report “the file is updated”? No: only the revised proposal is visible. It still needs the edit and evidence from the resulting file. The written plan is an inspectable summary of intended work, not a transcript of the model's private reasoning.

**A plan proposes work. Observations guide revisions. Checks support completion.**

Next, [how does an agent know when to stop?](../07-how-does-an-agent-know-when-to-stop/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
