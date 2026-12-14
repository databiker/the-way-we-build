# Copilot says it loaded a skill. What changed, and why did it search Microsoft Learn?

When Copilot loads a **skill**, it makes instructions available to the language model for a particular kind of work. Those instructions can suggest where to look something up. **The search is a separate action.** It can bring back evidence that helps answer your question.

A language model takes in information and produces a response. That response can be an answer for you or a request for the software to do something. When you see a search in the activity log, you’re looking at part of that exchange.

## What did Copilot load?

The task, in plain language, was to trace how several pieces of code worked together without running them. Two entries appeared one after the other. I’ve shortened them here.

> Loaded skill `microsoft-code-reference`
>
> Microsoft Learn · Microsoft Docs Search · Fabric notebook %run …

A [skill](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations#agent-skills) is a folder. Inside it is a text file called `SKILL.md`. You can [open Microsoft’s public copy](https://github.com/MicrosoftDocs/mcp/blob/main/skills/microsoft-code-reference/SKILL.md) and read it yourself.

At the top you’ll find the **name**, `microsoft-code-reference`, and a **description**. The description says when the skill might help, including when you’re reviewing code that uses Microsoft services. Copilot can give the model [a list of these names and descriptions](https://agentskills.io/client-implementation/adding-skills-support) alongside your **work order**, the request you gave it. That gives the model enough information to pick a likely match before it reads the full instructions.

Farther down, the **instructions** pair different questions with different tools. One row points to `microsoft_docs_search` for looking up a method or class. In plain English, that can mean checking whether a particular command exists and how to use it. A different row recommends a tool for finding code samples. Naming a tool in a skill doesn’t give the agent access to it.

That’s how Copilot can find a procedure you never mentioned. The name and description help it choose. Loading makes the instructions available in **context**, the information the model can use for its next response. Extra files and scripts can stay in the folder until needed. Loading alone tells you nothing about which steps succeeded.

## Who actually did the search?

A **coding agent** combines a model that can propose a next step with software that can carry it out. The software around the model is called the **harness**. Here’s [one way they work together](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow).

1. The harness tells the model which tools are available, what they do and what information to supply. A search tool needs a query.
2. The model can respond with a request to search, including the words to look for.
3. The harness checks whether it can allow that request. If allowed, the search tool sends the query to Microsoft Learn and returns what it found.
4. The harness can include a passage from the result the next time it asks the model for a response. Only then can that passage inform what the model says next.

The public skill suggests a reason for the search. The agent was investigating a Microsoft product and had a question about how it works. The instructions point to a tool that can help.

**Did the skill cause the search?** We can’t tell from the order of those two lines. The installed copy could differ from the public one. Microsoft even [shows how to give an agent a standing instruction to check Learn](https://learn.microsoft.com/en-us/mcp-servers/reference/m/microsoftlearndocsmcpserver/) in another product, Copilot Studio. We don’t know whether any such instruction applied here. The model could have requested the same search with the tool available and no skill at all.

![The skill can supply instructions, the model can request a search and the harness can allow the tool to run. The activity excerpt shows no returned passage.](01-skill.png)

*The question mark marks a gap in the record we can see. The search may still have returned a useful passage.*

## How far can you trace the answer?

When a total surprises you, you might open the calculation and follow it back to the rows it counted. You can do something similar here. Pick one sentence from the answer and work backward.

| What you can inspect | What you can establish |
| --- | --- |
| The search words | What the agent went looking for. |
| The returned passage | What the source actually says. Read it beside the claim. |
| The input to the next model call, if available | Whether the passage reached the model before it answered. |
| The answer and its source | Whether the evidence supports the claim. Even a match leaves open whether the passage changed the answer. |

The activity excerpt stops at the query. It leaves the result unknown. If you can’t expand the entry to see what came back, ask for the passage or open the source yourself.

Documentation can tell you what the software allows. A project file can show how the work was set up. To confirm what happened on a particular day, look for a record of that run.

## What would you change next time?

Find the first place the work went wrong. If the agent missed the skill, check whether it was available and whether its description fits the request. If the skill loaded but the tool couldn’t run, check the connection and permissions. If the search worked but the answer went too far, change the evidence you ask for.

Start with one sentence you can use again.

> For each conclusion, show me the passage or line of code that supports it. If the evidence runs out, tell me what’s still unknown and what would settle it.

Put the specific question and files in today’s work order. If you keep asking for the same evidence, put that sentence in the shared procedure. Choosing what information the model needs and when it should get it is **context engineering**. Changing the software to make the tool available or flag an answer with no source is **harness engineering**. A check can catch a missing citation. You still need to judge whether the citation supports the claim.

Try the revised instruction on several comparable requests, including one the available sources can’t answer. Count supported answers, unsupported answers and times the agent correctly asked for more evidence. More searches alone won’t tell you whether the work improved.

## What did Microsoft Learn settle?

The search in this session concerned two Microsoft Fabric notebooks. A **notebook** is a document with sections of code you can run. If the first notebook runs the second with a command called `%run`, can the first use a value defined in the second?

With only those two activity lines, I’d leave that question open.

Now read the [Fabric documentation under “Reference run a Notebook”](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook#reference-run-a-notebook). The nearby section about running a script also mentions `%run`, so check the heading. I opened this page independently. We don’t know which passage came back in the original session.

**Yes.** When one notebook successfully runs another in the same workspace with `%run`, it can use the variables defined there. A variable is a name for a value. That gives you a reason to open the second notebook when you’re tracing where a number came from.

Suppose you’re reviewing yesterday’s report. Would you sign off on the value it used? Before you read on, write the next instruction you’d give Copilot. Where would you ask it to look? When should it stop?

Here’s what I’d ask.

> Find the versions of both notebooks that ran yesterday. Show me where the second notebook set the value, whether the first changed it afterward, and what record confirms which value the report used. Keep this investigation read-only. If the record is missing, leave yesterday’s value open.
