# What goes into one agentic workflow?

[View the first pass](question.png)

## Interpretation

A workflow connects a trigger, goal, rules, information, tools, decisions, checks and a handoff. Some steps are fixed. Others depend on evidence gathered during the run. Following a single request makes the distinction visible. A busy room changes the next search, while the rule against booking stays in force. The reader can see why giving an agent calendar access and asking for a suggestion can leave the final decision in their hands.

This invented example assumes a calendar tool that can return both availability and room capacity. The workflow checks the time and capacity before passing along the suggestion. If no room fits, it asks for another time. These are design decisions for this example. The room names, seats and availability are fictional.

## Primary sources

- [GitHub, What are Agentic Workflows?](https://github.github.com/gh-aw/introduction/overview/) shows a triggered workflow with natural-language instructions, permissions and limits on actions. The guide generalizes that structure beyond GitHub.
- [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents), published December 19, 2024, distinguishes predefined workflows from agents that choose actions dynamically. Its sections on agents and combining patterns describe feedback, human checkpoints and stopping conditions. Here the predefined workflow contains an agent that can adapt.
- [OpenAI, Function calling](https://developers.openai.com/api/docs/guides/function-calling), particularly “The tool calling flow,” explains how a model requests a tool, application software executes it and the result goes back to the model for another call or an answer.

## Art and inspection

Both original references were inspected and supplied together to the illustrator with the research. The first pass uses the workshop's green desk, cream worker, owl, noticeboard and press, and the anatomy guide's numbered medallions and serif lettering. The four flower-stamped slips pair blue requests with gold replies in reading order. Use this when a reader needs to see how a tool result changes the next request.

The exported 1122 × 1402 px PNG was inspected at reading size. The four arrows on the slips point in the intended directions, the suggestion respects the rule and all three sources are legible. The original and export have identical SHA-256 hashes. Independent reading remains separate from this inspection.

## Limitations

The drawing pulls the harness out into a brass relay for visibility. The model label points near the worker's face without showing the internal brain, so the boundary between model and whole agent is less explicit than in the anatomy reference. The double-ended arrow below the exchanges summarizes feedback. The four slips show the actual order. The date and time are implicit in the searches. A real scheduling system would need a duration and timezone and might need to recheck availability before booking. The diagram omits tool errors and retry limits. The page is a single raster illustration.

## SHA-256 records

- Workshop PNG `82eea45a26d2b2b69c23ac5d187dafd996d9e5f0837dccba3210106040fa6879`
- Anatomy WebP `07d25ab1ffd0e4a197b15cb07910f7bef5fd88415624501e40a59872da977cbc`
- Original and exported PNG `5e5f5c6473133899a6e27803b9258577509554388d97fb484cf3b59bcd6d3793`
