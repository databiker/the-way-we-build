# From the file drawer to the desk

**Status:** Draft manuscript

The engineer knows a great deal about doors and refrigerators. But knowing how things are built is different from knowing what this team has decided to build.

### 01.04 · The size of the desk

Remember the door that would not close? We could give the engineer more time to think, but there was still something missing: information about *our* door. Time to think and information to think with are two different things.

Imagine that the engineer has arrived at a new job. There is a desk, a file drawer beside it and a question waiting on a piece of paper. The drawer holds the team's drawings, specifications and decisions. The engineer has never seen these particular records before.

A colleague has just filed a new refrigerator drawing. Is the engineer now able to tell us its width? Not necessarily. The drawing exists, but it has not yet been brought to the desk.

In a real project, the desk represents the model's **context window**: the limited amount of information a model can work with in a request. The drawer represents project information the agent can potentially find. The software around the model assembles the context for each request. It can include standing instructions, our question, selected conversation history, relevant editor information and material retrieved from files. What is included can change from one request to the next. [How VS Code assembles context](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

The size of that desk is measured in *tokens*, the units into which text and code are broken for the model. Our question and the instructions take up some of the available space. A drawing's specification, an earlier conversation message or the result of a search can take up more. Depending on the model and runtime, the total context budget may also need room for the response and reasoning. An advertised context length is not a promise that we can fill it with that many tokens of documents. [Managing the context window](https://developers.openai.com/api/docs/guides/conversation-state#managing-the-context-window)

A bigger desk can accommodate more information. It does not change what the engineer learned during training. And a full drawer is not the same as a full desk: the model does not automatically receive everything stored in a project.

If your agent's interface shows context usage, try asking it a short general question, then asking a question that requires information from several project files. Keep the model the same. Compare the displayed usage and which sources were actually included, where that information is available. Do not assume that opening a folder means every file inside it has been read.

We have a place to keep our information and a place to work with it. Now we need a way to decide what to bring to the desk.

### 01.05 · What belongs on the desk?

“Could you tell me what width was approved for the refrigerator?”

It sounds like a simple question. Yet the drawer contains two refrigerator drawings, both with perfectly legible dimensions. One belongs to an earlier design. If the engineer picks up the wrong one, a convincing answer could still be wrong.

At the front of the drawer is a small card:

> For approved appliance dimensions, read `drawing-index.md` first. Follow its current-revision reference, and report the source path, revision and dimension.

The card does not contain the refrigerator's width. It tells the engineer where to find the authoritative answer.

In a VS Code project using the Copilot harness, a root-level `AGENTS.md` file can serve as that card. It provides standing project directions that can be included in the model's context. We could also give the agent a file explicitly, but the point of the card is that the next person asking the question need not already know its filename. A reference to another file does not mean that file's contents have been included. [Project instruction files](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)

Let's follow the paper trail ourselves. Imagine a small practice project with these records. We will use text specifications instead of image drawings so the dimensions are readable and searchable.

| Project file | Contents |
| --- | --- |
| `AGENTS.md` | The direction on the card above. |
| `drawing-index.md` | Refrigerator: `drawings/refrigerator-r2.md` (current revision R2). |
| `drawings/refrigerator-r1.md` | Revision: R1. Refrigerator width: 900 mm. |
| `drawings/refrigerator-r2.md` | Revision: R2. Approved refrigerator width: 920 mm. |

Which width would you report? Follow the index, open the referenced record and check its revision and dimension. The answer for this fictional project is 920 mm, from `drawings/refrigerator-r2.md`, revision R2. The older drawing still exists, but it is not the current approval.

This is also how an agent can discover information it was not given in the original question. Copilot can use workspace indexing, file searches and file reads to locate relevant material. The harness can include the results in later model requests rather than sending the entire repository at once. What the agent can discover depends on the available capabilities, permissions, file types and search results. [How Copilot understands your workspace](https://code.visualstudio.com/docs/agents/reference/workspace-context)

The card is guidance, not a guarantee that the agent has followed it. Even information that reaches the desk can be overlooked. Research on long-context models has found that the ability to fit information into a context window does not guarantee that the model will use it reliably. The effects vary with the model, task and arrangement of the information. [Lost in the Middle (2024)](https://aclanthology.org/2024.tacl-1.9/) · [ATLAS (2026 preprint)](https://arxiv.org/html/2605.28079v1)

Nor is a thicker instruction card automatically better. Studies of repository-level instructions for coding agents have found differing effects on efficiency, without establishing that more guidance universally improves correctness. A useful starting point is a short direction that resolves something the agent would otherwise have to guess, followed by a check of whether the direction was actually followed. [Repository instruction evaluation](https://arxiv.org/html/2602.11988v3) · [AGENTS.md efficiency study](https://arxiv.org/html/2601.20404v2)

When you have an agent environment available, try a small comparison. Ask the same refrigerator question in three fresh conversations, using the same model and settings:

1. Supply the current refrigerator specification.
2. Supply only an unrelated air-compressor specification.
3. Supply the current refrigerator specification alongside the old revision and several unrelated records, including the drawing index.

If you want to compare the information you supplied rather than the agent's search abilities, isolate the files available to each conversation so it cannot independently find a missing drawing. In the first condition, use a copy of the specification identified as the current approved revision. If the environment cannot isolate access, record any additional retrieval and interpret the comparison accordingly.

These three conditions illustrate different evidence situations; they do not isolate the effect of context length alone. Look at the answers rather than predicting the winner. Did the agent report the correct width and revision when the evidence was available? Did it name a source? Did it acknowledge missing or conflicting information? A request for the current drawing may be a much better answer than an unsupported number. Repeat the comparison if you can; a single run is not a reliable measure of a model's abilities.

This is a proposed exercise, not a report of three completed runs. You can already verify the expected answer from the example records yourself.

### 01.06 · Managing the desk

Later that afternoon, the team approves another change. The refrigerator should now be 940 mm wide. The engineer has been working all day, and the earlier conversation still contains the answer of 920 mm.

Where should we put the new decision?

We could tell the engineer in the conversation. But tomorrow another engineer might sit down at the desk, with no record of today's discussion. So we file a new drawing, `drawings/refrigerator-r3.md`, recording revision R3 and the newly approved width of 940 mm. We update `drawing-index.md` to point to R3. The old revisions remain in the drawer, and the card still says to start with the index.

Conversations can accumulate context as work progresses. When they grow long, VS Code can compact earlier conversation material into a summary to make room, and some details may be lost. A new chat does not automatically carry the earlier chat history into its active context, although applicable project instructions, saved files and supported persistent memory can still be available. Starting a new chat is different from forking the old one, which carries its history. [Managing agent sessions](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)

Try the refrigerator question again after saving the new revision and updating the index in the practice project. Start a genuinely new chat, not a fork, using the same project and standing directions. Don't mention the new width in the question. Check whether the agent finds revision R3, identifies the correct source and reports 940 mm. If the old width comes back, inspect which records it used and whether the directions were included, where the interface lets you see that.

The revised answer is not established merely because we saved a file. We have made the new decision discoverable; we still need to verify that the agent recovered and used it. The example has not been run in a live Copilot workspace.

The lesson is a habit worth carrying into every project: when a decision needs to survive a conversation, record it somewhere the next session can find and verify it. A chat is a useful place to work through a decision. The current project record is a better place to leave it for others.

There is one part of our story we have not yet explained. The engineer walked to the drawer, found the index and opened a drawing. How did a language model actually find and open a file? That is what makes the difference between a model that can talk about our work and an agent that can participate in it.

[Chapter overview](../README.md) · [Next section](../03-watch-the-agent-work/manuscript.md)
