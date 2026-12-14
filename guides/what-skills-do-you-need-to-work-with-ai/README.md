# What skills do you need to work with AI?

An agent drafts “Your order shipped.” You know the customer ordered a lamp and a shade. The lamp left this morning. The shade is still on the bench.

What did you know to look for? That’s the first clue to what you can teach the workflow to check.

![The robot says the order shipped. The lamp shipped and the shade is waiting. Five human skills turn that discrepancy into two reusable tests. The owl asks what the agent should check next time.](what-skills-do-you-need-to-work-with-ai.png)

## Five skills you can practice

1. **Problem framing.** Ask what the customer will do with the answer. If they’re deciding whether to report a missing shade, “Your lamp shipped today. Your shade will ship separately” saves them a call.
2. **Domain knowledge.** Find the evidence behind each claim. The order lists what the customer bought. The packing list tells you which items went into each box. The dispatch record tells you which boxes left. You need all three to name the item still waiting.
3. **Delegation.** Give the agent the records and let it draft the message. Decide when you’ll step in. If the shade has no record, the agent should hold the draft and ask you to investigate. A missing record and a box marked waiting mean different things.
4. **Testing.** Change one fact at a time. Write down what the customer should learn before you read the draft.
5. **Process improvement.** Trace the first wrong step. If the agent only saw the lamp, fix how it gets records. If it saw both boxes and still said everything shipped, change the rule for making that claim. Keep the cases below and rerun them after each change.

| Lamp | Shade | What a good result does |
| --- | --- | --- |
| Shipped | Shipped | Confirms both items shipped. |
| Shipped | Waiting | Names the lamp as shipped and the shade as waiting. |
| Shipped | No record | Holds the message for review without guessing. |

## Try it on your own work

Pick a correction you made to an AI draft this week. Finish this sentence in your own words.

> I knew ___ was wrong because I checked ___.

Now give the agent two examples where only that detail changes. Does its answer change when yours would? If it doesn’t, check whether it had access to the same evidence you used.

## Sources

The packing bench is a fictional example. The five skills are our synthesis.

- [Anthropic, AI Fluency terminology](https://www-cdn.anthropic.com/4286688a2f9d88c74d98f740778a9fc81fb18ba7.pdf) explains how people divide work with AI, describe goals, judge results and take responsibility.
- [OpenAI, Harness engineering](https://openai.com/index/harness-engineering/) describes how engineers give agents access to missing information and build feedback into their work.
- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains how to turn observed failures into repeatable tests and examine what happened during a run.
