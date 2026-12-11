# Anatomy of Context

![A robot studies four cards on a green desk. A search adds a ferry timetable. The last sailing is at 8 pm, but a bicycle mentioned earlier makes 6 pm the last usable departure.](./anatomy-of-context.png)

You told the agent you’re bringing a bike. A few messages later, you ask, **“What’s the last ferry I can take?”**

In this fictional timetable, the 8 pm ferry takes foot passengers only. The 6 pm ferry takes bikes. The search can find exactly the right schedule and still leave the model one clue short.

## Follow the bike

**Before the search**, the agent’s software puts your question, the earlier bike message, an instruction to check the timetable and a description of the search tool into a request. These are the papers on the desk. The model can ask for a lookup. It hasn’t seen the departures yet.

**After the search**, the software includes the result in the next model request. Follow the gold flower from the folder to the loose page. The original stays in the cabinet. Only the selected details need to travel.

**Now take away the bike card.** The model can still identify the last departure. It has lost the reason to rule it out for you. A summary as short as “Traveler is bringing a bike” would preserve that reason. “Traveler is planning a ferry trip” would lose it.

## What fits, and what matters?

The **context** is the information supplied to the model for this response. The **context window** is the desk’s capacity, measured in tokens, the units a model processes. A bigger desk can hold more papers. It can’t make a missing clue appear or guarantee the model will use a clue it receives.

If an agent recommends 8 pm, check the request that produced the answer, if you can inspect it.

- Did the search return the boarding restrictions along with the times?
- Did the earlier bike detail survive in the conversation or its summary?
- If both were present, did the model apply the restriction? Ask it to show which sailings it ruled out and why.

If you only have the chat, try asking “Which is the last sailing that accepts my bike? Quote the boarding rule.” A changed answer is a useful clue, though it can’t prove what the original request contained.

## Sources

- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) explains context selection, retrieval and what summaries can lose.
- [OpenAI, Function calling](https://developers.openai.com/api/docs/guides/function-calling/) walks through the separate steps of describing a tool, requesting a call, executing it and passing the result back to the model.
