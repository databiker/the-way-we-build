🌐 last30days · context engineering in AI agents · Nov 15 to Dec 14, 2026 · v4.10.0

What I learned:

**The native search returned no usable evidence** - All five sources failed during retrieval. The seven Reddit links supplied for checking produced no usable threads. The [run log](log.md) distinguishes the failures from a search that found no discussion.

**The following evidence comes from separate GitHub and web checks** - Six merged changes show what developers implemented or tested. One issue describes an observed session. Three preprints report experiments. These sources cannot establish community consensus, how often a defect occurs or which releases contain a fix.

**A message can arrive one decision too late** - On December 7, a contributor to [openai/codex#66262](https://github.com/openai/codex/issues/66262) reported that a parent agent got confirmation of a send. After compaction the worker asked for the same approval again. Its first resumed response preceded the acknowledgement in its history. The next tool call used the original acknowledgement before the resend arrived. This is one account of event ordering. The underlying cause remains unconfirmed.

**The first request after compaction is worth testing directly** - A separate change merged December 9 in [openai/codex#66531](https://github.com/openai/codex/pull/66531) checks a user correction submitted during compaction. The old test allowed any later request to contain it. The new test requires it exactly once in the first request after compaction. A December 2 change in [openai/codex#65128](https://github.com/openai/codex/pull/65128) addresses a different problem, preserving the order of retained instructions and earlier user turns *inside* the rebuilt history. Neither change establishes a fix for the worker report.

**What the agent can find differs from what a call carries** - The December 11 change in [openai/codex#67076](https://github.com/openai/codex/pull/67076) lets a catalog show plugin descriptions with or without skill names. In Talon, a December 9 [langchain-ai/deepagents#8296](https://github.com/langchain-ai/deepagents/pull/8296) test registers a tool with a 160,000-character description. With a simulated 32,000-token input limit, a greeting succeeds while the tool is deferred. Selecting it triggers a context overflow. This measures a harness budget check. Provider billing was outside the test.

**A summary can leave too little space for the next turn** - In the six-turn example from [openclaw/openclaw#204758](https://github.com/openclaw/openclaw/pull/204758), an 8,192-token window with 2,048 tokens reserved left a trigger at 6,144. Compaction ended at 6,142 and repeated on turns four, five and six. The November 24 change aimed to use half the summary budget where feasible. The author reports 4,788 tokens after compaction and compactions only on turns four and six. This fixture says nothing about answer quality.

**Seeing the rule still left room for mistakes** - In a [December 8 preprint, Tables 2 and 4](https://arxiv.org/html/2612.09551v2), the researchers checked the requests sent by OpenClaw to gpt-oss-120b. With rules far back in chat they recorded 59 runs with an executed violation out of 180. With rules just before the task they recorded 3 out of 180. Both placements preceded the action. The study pooled three tasks, and 28 and 30 turns respectively were cut short. It gives a reason to test placement on your tasks, with aborted runs reported separately.

KEY PATTERNS from the research:

1. **Record the path from source to decision.** Track what was available, what the retriever returned, and what survived assembly in the request that produced the action. A tool listing or an estimate alone leaves gaps. [langchain-ai/deepagents#8244](https://github.com/langchain-ai/deepagents/pull/8244), merged December 7, reads the thread's tool selections to distinguish active from deferred definitions in a diagnostic. Redact sensitive content before retaining any trace. Treat a correct action as evidence of behavior, with causal attribution left for a controlled comparison.
2. **Separate delivery time from position.** Try the same file-edit request twice, supplying the same rule just after the first proposal in one run and just before it in the other. Score the first proposal and the revision separately. A late rule can steer a revision. It cannot change the earlier proposal. Test placement separately with the rule present both times. For a hard requirement, make the write operation check authorization before execution.
3. **Separate capacity from content.** Hold the request, model and source fixed. If the harness allows it, vary only the window with identical supplied input. Then fix the window and vary whether the critical excerpt is missing, cut short or complete. Extra space can accommodate text that was cut. It cannot retrieve a missing file. Try plausible distractors at matched length as another test. A [December 4 preprint](https://arxiv.org/abs/2612.07339) found that answer-like distractors made evidence harder to use in controlled tasks. It supplies no general threshold for coding agents.
4. **Score the resumed work.** [CompAct-Bench](https://arxiv.org/html/2611.25673v1), posted November 19, selected tasks solved on all three initial runs and resumed the same executor after compressing history. The authors found that a summary could turn an unresolved question into an apparent decision. For your own evaluation, repeat paired trials, track completion, incorrect actions, retries, usage and latency, and report uncertainty. These proposed trials were not run here.

Optional source omitted: X/Twitter was not enabled; research continued with the available sources.

---

Which check would you try first?

- Can the next request prove when the correction arrived?
- Does a deferred tool count against the budget before selection?
- Does the agent still know which decision remains open after compaction?
