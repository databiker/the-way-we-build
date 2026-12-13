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

## Who decides what sticks?

The people building the application decide what it records automatically, what the model can choose to save and what controls users get. A transcript might capture every turn. A separate process might ask a model to pick out lasting preferences. A user might edit a profile directly. Each can produce a different record of the same exchange.

Suppose you usually want short reports and say, “Include all the details this time.” That should change today's report while leaving your default alone. “From now on, include all the details” should change the default too. Both instructions can produce exactly the same report today. The difference appears when you ask for the next one. A system that simply appends each request to a list leaves a later model to work out which instruction still applies. A system that updates the default has to get that judgment right at the moment it writes.

**From chat alone, you can test behavior.** Ask for a harmless, unusual default, such as starting every report with “Orchid notes.” Check that it works, then change the default to “Iris notes.” Request a new report without naming either heading. Compare what happens in the same conversation and a fresh one. Repeated use of the distinctive new heading in fresh chats is evidence that information carries over. It can't tell you whether the system updated a profile or consulted your old chats. A missing heading doesn't prove deletion either. To check what was saved and what reached the model, you'd need access to the relevant records and model inputs.

## What survives a reset?

Consider [Pi's coding agent](https://github.com/earendil-works/pi/blob/main/packages/agent/src/agent-loop.ts). Suppose your first message says, “Fix the import, but keep accepting blank dates.” As work continues, test output and edits take up more of the context window.

Pi can shorten the history it sends to the model, a process called [compaction](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md). It summarizes older work and keeps recent messages in detail. The original entries remain in the saved session. Here the system selects information twice. First it decides what to preserve in the summary. Later it [builds the model's input](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/core/session-manager.ts#L444-L480) from that summary and the retained and newer messages.

If the summary says only “fix the import,” the exception may still be readable in the log. After a normal exit, [resuming the saved session](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/sessions.md) should bring back the shortened history. Unless another source supplies the exception, reopening alone won't put it back in view. With Pi's session saving disabled, there's no saved session to reopen after exit. Either way, an old test result tells you what happened then. To establish whether blank dates still work, run the test against the current files.

Keeping the full history preserves exact wording while it fits. It also leaves the model to find a few decisive words among many competing details. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), researchers moved a passage containing the answer among the same set of documents. Several models answered less accurately when the passage was in the middle. That's evidence that placement can matter, with no guarantee that summarizing will help a particular agent. A summary can make a correction prominent or erase it entirely.

So ask what a reset actually clears. A fresh conversation can leave a user profile intact. Restarting a program can erase a profile kept only in the running program while leaving a saved conversation on disk. **What a memory is for and how long it lasts are separate questions.**

## Can an agent learn from experience?

Continuing a task and learning across tasks both depend on selecting past information that changes what the agent does next. For unfinished work, the agent needs to know which decisions still stand and what's left to do. On a new task it has an extra judgment to make. Which parts of the old situation matter enough to justify trying the same approach?

Think about the difference between remembering “I found the pan beside the stove” and learning “When looking for an unfamiliar object, try the place where people use it.” The first records an event. From it you might infer a fact about where this kitchen keeps pans. The second offers a procedure that could help with a different object in a different kitchen.

Those distinctions matter when judging success. To check recall, ask where the pan was found. To check the inferred fact, see whether pans are usually there. To check the procedure, see whether the agent finds new objects more reliably. Watching it look beside the stove once can't tell you whether it learned a strategy, followed a developer's instruction or drew on prior training.

The researchers behind [ExpeL](https://arxiv.org/html/2308.10144v3) tried two ways to carry experience forward. Their system could retrieve a similar successful attempt as an example. It could also compare successes and failures and write advice for later attempts. Further comparisons could strengthen, revise or eventually remove a rule. The acting model received the results as text, so improvements could occur without retraining it.

On simulated household tasks set aside for testing, the comparison agent, called ReAct, succeeded on **40.3%** of first attempts. It had instructions and worked examples, but couldn't select from the successes accumulated during the study. ExpeL selected successful runs similar to each new task and reached **54.5%**. With those examples and the extracted rules it reached **59.0%**. Much of the gain appeared with examples alone. Testing on the first attempt rules out simply retrying the same test case, though a closely related example may still be easy to imitate.

Could a lesson help with a different kind of task? The team used GPT-4 to adapt advice from answering Wikipedia questions to checking factual claims. The agent doing the checking used GPT-3.5. Its success rate was 63% under ReAct, 65% when GPT-4 adapted the advice without seeing sample claim checks and 70% when GPT-4 saw them. In both transfer conditions the acting agent still saw fixed examples and had no collection of past runs to search. The two tasks shared a search interface. We don't know how much GPT-4 could have achieved by writing advice from the new examples alone.

For your own agent, a useful comparison is to give it unfamiliar cases with and without past lessons, keeping the model, tools, attempts and amount of work allowed the same. Include advice generated with equal effort from the new task alone. Look at the first action and the final result. That lets you distinguish a change in strategy from a change that actually helps.

## When remembering makes things worse

A memory can be accurate about the past and harmful today. Suppose a ticketing service reverses its priority scale. It still accepts the number 1, but a ticket that used to be urgent now goes to the back of the queue. The agent can recall the old convention perfectly, receive a successful response and report that it's done.

[Experience Rot](https://arxiv.org/html/2611.20922v1) studied changes like this in simulated services. In an exploratory comparison with incomplete documentation, agents succeeded on 100% of final tasks after relevant experience with the same version, 63% with no experience and 23% after experience with a different version. The comparison included only successful earlier runs for the experienced agents. Those rates belong to that particular setup. Reading back “1” only confirms that the number was stored. Before assigning an urgent ticket, check the current service's priority definitions. Afterward look for a label such as “Urgent” or verify which queue received the ticket. If the service exposes only numbers and the current mapping is unavailable, ask the queue owner to confirm the convention before relying on it. Until then, treat the urgency as unverified.

This is why it helps to preserve **where a memory came from, whom it applies to and when to reconsider it**. A user's explicit correction deserves different treatment from a model's guess about their preferences. A rule learned on one service version needs checking on the next. A private preference belongs with the right account. [LangChain's storage examples](https://docs.langchain.com/oss/python/langchain/long-term-memory) show how records can be grouped by user and application. The application still needs to enforce who can read and write each group.

Corrections and deletion have to follow the copies. If a conversation produced a profile entry and a summary, deleting the conversation alone may leave both in use. Check what a fresh session actually receives and whether an older source can recreate the entry.

## Did the agent forget?

If you can inspect the application, trace one decisive detail from the original exchange to the outcome. Where you lack visibility, keep the possible explanations open.

1. **Capture.** Did the original record contain the correction? Did the summary keep its conditions?
2. **Retrieval.** Was the right record available to this user and included in the actual model input? Check for an older, conflicting copy too.
3. **Interpretation.** If the correction was visible, did the agent apply it to the right case? Compare its proposed action with the instruction.
4. **Action.** What did the tool receive, and what changed in the world? A correct plan can still lead to a failed or misdirected action.

Each answer points to a different fix. Searching more often won't recover a qualification that was never recorded. Saving more history won't repair a tool that wrote the wrong value.

The measure of useful agent memory is whether the right part of an earlier experience changes a later decision for the better, and whether the agent can let that experience go when the circumstances change.
