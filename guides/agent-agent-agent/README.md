# Agent? Agent? Agent?

“I built an agent.” “I use an agent.” “I asked another agent to review.”

Your teammate might be pointing to a file, the software running in VS Code, or a second worker. The quickest way to clear up the last claim is to ask **where the review happened**.

![A Reviewer card and the Copilot tool loop above two alternatives. On the left, one worker changes roles at the same desk. On the right, a main agent passes a task to a reviewer at another desk and receives findings.](agent-agent-agent.png)

## Follow the Reviewer card

Save a [custom agent](https://code.visualstudio.com/docs/copilot/customization/custom-agents) in `.github/agents/reviewer.agent.md`. Its Markdown describes the review criteria. Its header can select tools and a model. The card in the drawing paraphrases those settings. Saving it starts zero reviews.

Now imagine your team agreed in chat that an empty export should still include column headers. The code changed. Does the reviewer know about that agreement?

- **Switch roles in the same chat.** Select Reviewer and ask it to check the change. The earlier agreement can still be available in that conversation. A new role name alone gives you no evidence of a second review.
- **Delegate a review.** The main agent gives a [subagent](https://code.visualstudio.com/docs/copilot/agents/subagents) a task and context. The reviewer can search the tests, inspect the implementation and return findings. It may never see the agreement unless you pass it along.

Try making the requirement explicit in the request.

> Use the Reviewer subagent to check whether an empty export still includes column headers. Find the test that proves it, or identify the missing assertion. Return the file and test name. Leave the code unchanged.

In VS Code, look for the subagent activity in the main chat. Open it where available and compare the task it received with the evidence it returned. A second context can keep a long investigation out of your chat. It also costs extra model calls, and both workers may still be reading or editing the same files.

## Who chose the next step?

That’s a different question from how many workers ran. A developer can prescribe the sequence “build, then review” while the reviewer decides which tests to inspect. Inside that review, the model proposes a tool call, the surrounding software checks access and returns the result, and the model uses that evidence to choose the next move. One worker can do this many times.

[Anthropic’s architecture guide](https://www.anthropic.com/research/building-effective-agents) draws the distinction between predefined paths and model-directed decisions. [Simon Willison’s definition](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/) emphasizes the tool loop. [Anthropic’s multi-agent research report](https://www.anthropic.com/engineering/multi-agent-research-system) describes what delegation adds, including the cost of coordinating work and combining results.

For a reusable review standard, write the profile. For a separate investigation, delegate a clear question. For a requirement that must survive either path, put it in a test both workers can find.
