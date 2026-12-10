# Guide to Context Engineering

An agent can have access to the right file and still miss the one word that changes its answer. Follow the gold flower from the folder to the desk. Then follow the word **only**.

![A robot reads a passage copied from a filing cabinet. A filtered test log keeps a link to the original. Three slips show how summarizing a rule can change which failures qualify for a retry.](guide-to-context-engineering.png)

## What goes on the desk?

The **context window** is the desk’s capacity. **Context** is what’s on it for one model call. **Context engineering** is deciding what goes there, how it gets there, and what survives into the next call.

Writing the prompt gives the model instructions. The software running the agent also decides which tools to describe, how much conversation to include, and what results to send back. Each choice takes up space. Even when everything fits, a crucial detail can be hard to pick out.

## Four choices you can make

1. **Keep sources within reach.** Put rules that apply on every turn in the standing instructions. For occasional details, provide a file path and a tool that can read it. This saves space but depends on the agent knowing when to look.
2. **Set the desk.** Start with the goal, the constraints and the evidence needed for the next decision. A path tells the model where to look. A retrieved passage gives it something to reason from.
3. **Shape the tool result.** Have the test runner return the failing test, the error and a link to the full log. If the failure began during setup, the agent can follow that link to inspect earlier events.
4. **Carry decisions forward.** When shortening a long conversation, preserve decisions, exceptions and open questions. If a rule already fits on one line, keep its exact wording.

## Test a summary by changing one fact

The source says “Retry only on timeout.” The summary says “Retry on failure.” Both suggest a retry when a request times out. **What if the request failed because access was denied?** The summary now suggests a retry the source ruled out.

When an agent makes a surprising choice, inspect the request that led to it. Was the rule ever retrieved? Did a filter drop it? Did a summary broaden it? If the wording arrived intact, check whether the model applied it correctly. Each failure calls for a different fix.

## Further reading

- Anthropic’s [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) explains why attention matters even before the window fills, when to retrieve information and what can disappear during summarization.
- Anthropic’s [Code execution with MCP](https://www.anthropic.com/research/code-execution-with-mcp) shows how tools can filter large results before they reach the model.
