# From the file drawer to the desk

**Status:** Draft outline

Find and manage the information an agent needs in its working context.

### 01.04 · The size of the desk

Draw the engineer at a desk beside a file drawer. The drawer holds the project records the agent can search. The desk has a limited surface, just as the model’s *context window* has a limit, measured in tokens, on how much it can consider in one request. The question and project instructions already take up room. When the agent searches the drawer, a matching line from the index or an excerpt from a drawing can join them on the desk. Ask the reader where a newly filed drawing is before anyone has looked it up. [How context works](https://code.visualstudio.com/docs/agents/concepts/context)

Tokens are units used to represent text or code. Retrieved files, tool results and conversation messages also occupy context. A larger desk does not change the engineer's training. If the interface exposes context usage, compare a short question with a task requiring several files.

### 01.05 · What belongs on the desk?

Ask the engineer, “What width was approved for the refrigerator?” Leave the drawings in the drawer. A card at the front reads, “For approved dimensions, start with the drawing index. It lists the current revision for each appliance.” In a Copilot project, a root `AGENTS.md` can serve as that card. It gives standing directions across assignments. The question about width gives the engineer a reason to use them. [Project instruction files](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)

Follow the engineer from the index to the named drawing. An older revision in the drawer shows a different width. Have the reader verify the answer in two places. Which revision does the index mark current? What width does that drawing show? The learner can check the work even though they never supplied a filename.

For an optional comparison, run the same refrigerator question in three fresh conversations: one with the current refrigerator specification, one with an unrelated air-compressor specification, and one with a pile of mixed blueprints. Notice unsupported answers, misunderstandings and requests for clarification. Relevant, current information matters more than its volume.

### 01.06 · Managing the desk

Suppose the team approves a revised width during the conversation. Put the revised drawing in the project and update the index to point to it. Show a fresh conversation starting with the same standing directions. Could the engineer now find the new width and show the reader where it came from? This makes a short illustrated sidebar in the book. It also leads into tools. How did the agent actually search the index and open the drawing?

Conversations accumulate working context; long sessions may summarize earlier material to make room. A fresh conversation starts without the old chat history in its active context, although configured instructions or retrieved memory can still apply. Have the learner record durable decisions in the project, then verify that the next session can recover them.

[Chapter overview](../README.md) · [Next section](../03-watch-the-agent-work/manuscript.md)
