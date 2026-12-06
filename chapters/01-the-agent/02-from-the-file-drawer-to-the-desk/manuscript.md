# From the file drawer to the desk

**Status:** Draft manuscript

The engineer sits down. Beside the desk is a filing cabinet containing the team's drawings, notes and decisions.

### 01.04 · The size of the desk

A colleague puts a new refrigerator drawing in the cabinet. Can the engineer now tell us its width?

The drawing is available to find. It still needs to reach the desk.

The **context window** is the model's working space for a request. Our question, instructions, relevant conversation and information brought in from files can occupy it. The software working with the model assembles that information. The cabinet represents the project files that the agent may be able to discover. [How context is assembled](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

Desk space is limited. Models measure that capacity in **tokens**, small units used to represent text and code. We do not need to count them to understand the useful distinction: a bigger desk can hold more material, while an entire filing cabinet does not automatically sit on it.

Nor does a bigger desk change what the model learned during training.

**Available in the project and present in working context are different states.**

### 01.05 · What belongs on the desk?

We ask for the approved refrigerator width. The engineer brings over an old drawing, a current drawing and a pile of unrelated paperwork.

Both drawings look convincing. Which one answers our question?

A small index card says where to find the current approval. Following it leads to revision R2: the refrigerator is 920 mm wide. The older R1 drawing says 900 mm. The index and current drawing explain which answer to use.

This is **context** doing useful work. We need the relevant records and a way to recognize their authority. An unrelated compressor manual adds little. An outdated drawing can mislead.

We can supply useful information directly or help the agent discover it. The project need not be pasted into every request. Either way, check which record supports the answer. Search and retrieval depend on the tools and access available. [Finding workspace information](https://code.visualstudio.com/docs/agents/reference/workspace-context)

**Bring the information that helps answer this question, and keep its meaning clear.**

### 01.06 · Managing the desk

Later, the team approves a width of 940 mm. Tomorrow another worker will use the same cabinet.

File the new R3 drawing and update the index. The next worker can find the decision without inheriting today's conversation.

The same habit helps with agents. Long conversations may be summarized and lose detail; a new conversation does not automatically carry the previous discussion. Save decisions where future work can find them. A fresh conversation still needs the right records. [Context and conversation limits](https://code.visualstudio.com/docs/agents/concepts/context#context-window-and-compaction)

The desk is where today's work happens. The cabinet keeps the project knowledge that should survive it.

There is one part of the picture we have yet to explain: how does software reach into that cabinet and open a file?

[Chapter overview](../README.md) · [Next section](../03-watch-the-agent-work/manuscript.md)

