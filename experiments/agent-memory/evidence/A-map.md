“Teach me about agent memory.”

Explanation for a curious operator building AI systems. Use one recurring example to connect the ideas. A scheduling agent learns “I prefer mornings,” then hears “Afternoons work better now.” What would make it use the newer preference next week?

- A model can use a preference visible in the current conversation. Across sessions, the application must carry information forward somehow. Distinguish an agent reading saved state from a model learning through training. A correct answer alone cannot tell us which happened.
- Follow the preference from message → decision to save → user-specific record → selection for the next task → information the agent can act on. Saving and finding are separate points of failure. A stored transcript, a summary and an editable preference preserve different details. A search index helps find records but cannot decide which preference still holds.
- A one-off exception (“tomorrow afternoon”) changes the lesson. Should the agent infer a standing preference or ask first? Compare the costs of missed personalization, stale instructions and exposing another person’s data. Claims that more memory helps need a comparison against a simpler system on the same tasks.

**A — How does information travel between sessions?** Trace two runs using teaching material and a working implementation. Show what the model sees, what the application keeps, and how a direct lookup differs from searching past conversations. Identify where the original wording can be lost. Deliver a plain-language trace with source links.

**B — When should an operator trust remembered information?** Use original evaluation research and a practitioner account to investigate corrections, exceptions, forgetting and user boundaries. Design a small test comparing no saved history, full available history and selected records. Specify expected behavior, including when to ask, and separate published findings from proposed tests. Flag evidence gaps around real deployments.

At synthesis, check that each failure maps to a step in A and a test in B. Remove duplicate evidence and reopen only unsupported claims.
