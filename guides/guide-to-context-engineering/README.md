# Guide to Context Engineering

A search can succeed and the model can still miss the answer. Between the search and the next model call, software decides which parts of the result to send. Follow the gold flower to see what crosses that boundary.

![A filing cabinet holds the sources. A robot at a green desk sees a file path on the first call and a selected passage on the second. Below, three ways of managing a long task show what each can lose.](guide-to-context-engineering.png)

## Who sets the desk?

The **context window** is the size of the desk. The **context** is what the model has in front of it for one call. The **harness** is the software that runs the agent. It assembles the request, runs permitted tools and decides how to present their results. **Context engineering** is designing those choices across calls.

The prompt supplies part of the request. Instructions, conversation history, tool descriptions and evidence all compete for space. Leave room for the response, too. Even when everything fits, a single exception can be hard to find among repeated results.

## Follow one passage through two calls

The small desks show just the part that changes. The path in the illustration is an example.

1. **Call 1.** The model sees a path and a description of a search tool. That description tells it how to ask for a search. The file contents are still in the cabinet.
2. **Execution.** The harness runs the search. The tool can examine a whole file even if the model receives only a paragraph.
3. **Selection.** A filter chooses what to return. A matching sentence is cheap to send. Its heading and the next sentence may be essential if they define where the rule applies. Include a source location so the agent can reopen the passage.
4. **Call 2.** The harness supplies the result alongside the tool request and relevant earlier context. The model can now use the wording, request more surrounding text or answer.

The order can change. If every task needs a short rule, include it up front. If the relevant source depends on the question, the application can search before the first call. Letting the model choose what to fetch works well when each discovery shapes the next search, at the cost of extra calls and the chance it skips a lookup.

## Decide what has to survive

| Technique | What crosses into the next request | What to check |
| --- | --- | --- |
| Compact older turns | A summary plus recent messages | Did an exception or unresolved question disappear? |
| Save and retrieve | Selected notes read back from storage | Can the agent find the note, and is it still current? |
| Isolate a subtask | A report from a separate model context | Can the recipient verify the conclusion against its sources? |

These choices work together. A research subagent can return a short finding with source locations. The main agent can save the finding, summarize the discussion and reopen the original before making a decision.

## Find the first place the meaning changed

Suppose a search returns “Retry failed requests.” The next line says “Never retry access denials.” Ask whether an access denial should be retried. That question tests the exception directly.

Compare the source, raw search result, selected excerpt and actual model request. If search missed the second line, widen retrieval. If a filter removed it, return the surrounding paragraph. If a summary lost it, preserve the exact exception. If both lines reached the model, test whether it applies the exception correctly before changing retrieval.

## Further reading

- Anthropic’s [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) explores up-front and on-demand retrieval, compaction, notes and separate contexts.
- [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp) illustrates how code can filter tool output before it reaches the model.
- [Advanced tool use](https://www.anthropic.com/research/advanced-tool-use) shows how the tool definitions themselves can be retrieved on demand.
