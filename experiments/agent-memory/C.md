# How agent memory works

Agent memory is how an AI system carries information from an earlier experience into a later decision. It lets an agent pick up where it left off, recall a preference you gave it last week, or change how it approaches a new problem after seeing what worked before.

The key question is **what gets carried forward, and how does it reach the next decision?** An agent can keep every word you said and still miss a correction. It can also lose the whole conversation and keep the one lesson that matters.

## What the model can see

An agent combines a model with software that can call the model repeatedly, run tools and keep records. Suppose you ask a coding agent to fix a failing test. The model asks to run the test. The software runs it and supplies the failure message when it calls the model again. Now the model can choose an edit based on what just happened. That's already a simple form of memory.

Three places can account for what the agent seems to know.

- **Current context** is the material the model receives for this decision, including instructions, messages and tool results. The amount that fits at once is called the context window.
- **External records** are things the surrounding software can recover, such as a saved conversation, a user profile or a list of successful fixes. A record can exist for years without ever reaching the model.
- **Model weights** are the numbers adjusted during training that shape what the model predicts. Training can explain why a model recognizes a common error on your very first interaction. Saving a note and supplying it on the next call can change the agent's behavior while leaving those numbers untouched.

This helps explain why two agents that say “I remember” can behave differently tomorrow. One application might replay the conversation. Another might automatically supply a short profile. A third might let the model decide whether to search past work. In that third system, even a perfect search engine is little help if the agent never asks.

Search itself tells you little about memory. Finding a public manual shows that the agent can get information. Finding a note about which part of that manual solved your last incident shows how your team's experience can enter the decision.

## What survives a reset?

Consider [Pi's coding agent](https://github.com/earendil-works/pi/blob/main/packages/agent/src/agent-loop.ts). Suppose your first message says, “Fix the import, but keep accepting blank dates.” As work continues, test output and edits take up more of the context window.

Pi can shorten the history it sends to the model, a process called [compaction](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md). It summarizes older work and keeps recent messages in detail. The original entries remain in the saved session. Here the system selects information twice. First it decides what to preserve in the summary. Later it [builds the model's input](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts#L444-L480) from that summary and the retained and newer messages.

If the summary says only “fix the import,” the exception may still be readable in the log. After a normal exit, [resuming the saved session](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sessions.md) should bring back the shortened history. Unless another source supplies the exception, reopening alone won't put it back in view. With Pi's session saving disabled, there's no saved session to reopen after exit. Either way, an old test result tells you what happened then. To establish whether blank dates still work, run the test against the current files.

Keeping the full history preserves exact wording while it fits. It also leaves the model to find a few decisive words among many competing details. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), researchers moved a passage containing the answer among the same set of documents. Several models answered less accurately when the passage was in the middle. That's evidence that placement can matter, with no guarantee that summarizing will help a particular agent. A summary can make a correction prominent or erase it entirely.

So ask what a reset actually clears. A fresh conversation can leave a user profile intact. Restarting a program can erase a profile kept only in the running program while leaving a saved conversation on disk. **What a memory is for and how long it lasts are separate questions.**

## Can an agent learn from experience?

Think about the difference between remembering “I found the pan beside the stove” and learning “When looking for an unfamiliar object, try the place where people use it.” The first records an event. From it you might infer a fact about where this kitchen keeps pans. The second offers a procedure that could help with a different object in a different kitchen.

Those distinctions matter when judging success. To check recall, ask where the pan was found. To check the inferred fact, see whether pans are usually there. To check the procedure, see whether the agent finds new objects more reliably. Watching it look beside the stove once can't tell you whether it learned a strategy, followed a developer's instruction or drew on prior training.

The researchers behind [ExpeL](https://arxiv.org/html/2308.10144v3) tried two ways to carry experience forward. Their system could retrieve a similar successful attempt as an example. It could also compare successes and failures and write advice for later attempts. Further comparisons could strengthen, revise or eventually remove a rule. The acting model received the results as text, so improvements could occur without retraining it.

On simulated household tasks set aside for testing, the baseline agent succeeded on **40.3%** of first attempts. Supplying similar examples raised that to **54.5%**. With examples and rules it reached **59.0%**. Much of the gain appeared with examples alone. Testing on the first attempt rules out simply retrying the same test case, though a closely related example may still be easy to imitate.

How far does that learning travel? In the same study, advice adapted from answering questions helped an agent check factual claims. Success rose from 63% to 70% when the adaptation used examples of the new task. Both tasks shared a search interface, and the researchers used a stronger model to adapt the advice. We can't tell how much of the gain came from past experience versus what that stronger model could have produced from the new examples alone.

For your own agent, a useful comparison is to give it unfamiliar cases with and without past lessons, keeping the model, tools, attempts and amount of work allowed the same. Include advice generated with equal effort from the new task alone. Look at the first action and the final result. That lets you distinguish a change in strategy from a change that actually helps.

## When remembering makes things worse

A memory can be accurate about the past and harmful today. Suppose a ticketing service reverses its priority scale. It still accepts the number 1, but a ticket that used to be urgent now goes to the back of the queue. The agent can recall the old convention perfectly, receive a successful response and report that it's done.

[Experience Rot](https://arxiv.org/html/2611.20922v1) studied changes like this in simulated services. In an exploratory comparison with incomplete documentation, agents succeeded on 100% of final tasks after relevant experience with the same version, 63% with no experience and 23% after experience with a different version. The comparison included only successful earlier runs for the experienced agents. Those rates belong to that particular setup. The practical lesson is to check what priority the service actually assigned, especially after a change.

This is why it helps to preserve **where a memory came from, whom it applies to and when to reconsider it**. A user's explicit correction deserves different treatment from a model's guess about their preferences. A rule learned on one service version needs checking on the next. A private preference belongs with the right account. [LangChain's storage examples](https://docs.langchain.com/oss/python/langchain/long-term-memory) show how records can be grouped by user and application. The application still needs to enforce who can read and write each group.

Corrections and deletion have to follow the copies. If a conversation produced a profile entry and a summary, deleting the conversation alone may leave both in use. Check what a fresh session actually receives and whether an older source can recreate the entry.

## Did the agent forget?

When an agent repeats a mistake, trace one decisive detail through the system.

1. **Capture.** Did the original record contain the correction? Did the summary keep its conditions?
2. **Retrieval.** Was the right record available to this user and included in the actual model input? Check for an older, conflicting copy too.
3. **Interpretation.** If the correction was visible, did the agent apply it to the right case? Compare its proposed action with the instruction.
4. **Action.** What did the tool receive, and what changed in the world? A correct plan can still lead to a failed or misdirected action.

Each answer points to a different fix. Searching more often won't recover a qualification that was never recorded. Saving more history won't repair a tool that wrote the wrong value.

The measure of useful agent memory is whether the right part of an earlier experience changes a later decision for the better, and whether the agent can let that experience go when the circumstances change.
