# What does agent autonomy mean?

**Guide ID:** 01.32

**Status:** Illustrated draft

You can ask an AI worker what is wrong with a sentence, tell it exactly which correction to make, or ask it to fix the spelling and choose the steps. What changes between those requests?

**Agent autonomy is the freedom delegated to an agent to choose intermediate actions toward an agreed outcome.** The important question is which decisions you leave to it. An agent can select tools and adapt its next action using their results, while a prescribed sequence fixes more of the path in advance. [Model-directed processes and tool use](https://www.anthropic.com/research/building-effective-agents#what-are-agents)

![Three requests compare explaining the typo in “Bring teh book.”, performing a prescribed read–edit–read-back sequence, and choosing read, edit and check actions in a loop. A shared boundary limits file changes to note.txt and requires checking other words; a closed “Ask first” gate separates that work from sharing the note.](01.32-agent-autonomy.png)

The picture compares **three constructed requests**, not product modes or a recording of an executed session. Each concerns the same sentence. No software setup is needed to follow them.

In **Explain**, the answer identifies “teh → the”. The original sheet still says “Bring teh book.” Producing a correction in a response has not changed the file. You decide whether to act on it. A request for an explanation can still involve choosing which information to read; answering and modifying are different kinds of work.

In **Make this change**, you prescribe the actions: read `note.txt`, replace “teh” with “the”, then read it back. The illustrated result is “Bring the book.” The worker has permission for this bounded correction, assuming its configured access allows it. It has little discretion about the requested sequence, though it may still choose details of how to perform each step.

In **Reach this outcome**, you delegate more of the route. The worker chooses an edit after reading, checks the result and decides whether another correction is needed. Follow the straight arrows to **Check** and the curved “if needed” arrow back to **Choose an edit**. Those intermediate decisions belong to the agent within this assignment. The model proposes actions; the **runtime**, the software coordinating the loop, applies configured approval rules and invokes tools. [How a runtime handles actions and results](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

These requests are not a ladder from bad to good. If you only want to understand a sentence, an explanation is the useful outcome. If the correction is already known, prescribing it may be enough. Delegating the route can help when the next useful step depends on what the worker discovers, but it also leaves more decisions to check. Feedback and boundaries matter because an agent can make mistakes and compound them across steps. [When agents are useful, and their limits](https://www.anthropic.com/research/building-effective-agents#agents)

Look below the panels. **Only note.txt** limits the resource. **Check other words unchanged** defines part of success. **Stop when checked** limits how long the worker should keep changing things. For this example, “checked” means reading the result and comparing it with the original: “teh” became “the”, and the remaining words and punctuation stayed the same. If writing is denied or the right correction is uncertain, it should pause the affected work and report that limit rather than claim success.

The envelope sits beyond **Ask first**. Even if a sharing tool is available, the request to fix the file does not authorize sending it to someone else. The person retains that decision. Approval before an action and review of the finished result serve different purposes: approval authorizes the proposed action; review checks what actually happened. You remain responsible for deciding which changes to keep. [Control over tools, approvals and review](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control)

**Capability is not authority.** Being able to propose or technically execute an action does not make it part of the assignment. Conversely, writing “you may edit” does not supply missing access. Instructions guide the model, while tool availability, runtime rules and service permissions control what can execute. Configure the controls your environment supports; a sentence in a prompt is not an access restriction. For example, filesystem and network isolation can enforce resource boundaries independently of the model's choices. Controls and their coverage vary by environment. [Instructions and permission controls](https://code.visualstudio.com/docs/agents/concepts/agents#choose-what-the-agent-should-do) · [An implementation of enforced boundaries](https://www.anthropic.com/research/claude-code-sandboxing#sandboxing-a-safer-and-more-autonomous-approach)

Before delegating a task, make its scope concrete. For the illustrated correction, our proposed instruction is:

> Fix spelling only in `note.txt`. You may choose the reading, editing and checking steps. Keep other words and punctuation unchanged. Report the final text and what you checked, then stop. Pause if access is denied or the correction is uncertain. Ask before sharing the note or changing another file.

This is an example of bounding discretion, not a command that configures permissions. It gives the worker choices inside the assignment and names decisions still reserved for a person.

Now suppose the worker finds a typo in another file. May it fix that too? Under this instruction, it should report the finding and ask before changing that file. Discovering useful extra work does not expand its authority.

**Agree the goal, allowed actions and approval points. Autonomy concerns choices inside that boundary.**

Next, [what is another agent or subagent?](../09-what-is-another-agent-or-subagent/README.md): what happens when part of the work is delegated again?

[Topic overview](../README.md) · [Supporting research](research.md)
