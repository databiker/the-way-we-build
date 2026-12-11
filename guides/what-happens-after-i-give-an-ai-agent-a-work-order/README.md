# What Happens After I Give an AI Agent a Work Order?

> Create a Bronze shortcut to the Orders table. Open a pull request.

The first useful action might be a search. If the project already has a shortcut pointing to the right table, the agent could save you a duplicate and a code review.

![GitHub Copilot cloud agent works through a Bronze shortcut request. Repository and path instructions, skills and retrieved files surround the model and tool loop. A required check can block a duplicate at merge time.](what-happens-after-i-give-an-ai-agent-a-work-order-copilot.png)

[Compare the original agent loop illustration](what-happens-after-i-give-an-ai-agent-a-work-order.png)

## Where does “check for duplicates” belong?

Put guidance that applies across the repository in `.github/copilot-instructions.md`. For a rule specific to lakehouse files, use an instruction file under `.github/instructions/` with an `applyTo` pattern matching those files. A skill can describe how to compare targets. The agent can then use tools to read the definitions it needs.

The diagram shows how these resources contribute to the work. The numbered loop illustrates a tool request. It does not specify when Copilot rereads files or how it constructs every internal model call.

If duplicates must block a merge, have a test compare the shortcut targets and configure its status check as required on the target branch. An instruction alone cannot enforce that rule.

## Follow the result back to the desk

The **model** can ask to search the project. The **harness** is the software that checks whether the action is allowed, calls the search tool and puts the result into the next request. The **tool** inspects the actual files. A new turn starts with evidence the model didn’t have when it first read the work order.

In this example, Bronze is the team’s lakehouse for source data. A shortcut points to data stored elsewhere. The team tracks shortcut definitions in Git and reviews changes through pull requests.

| What the tool reports | What the agent should do next |
| --- | --- |
| The same target already exists under another name. | Show the existing definition and check whether it meets the request. |
| The name Orders already points somewhere else. | Flag the conflict before changing an existing dependency. |
| No match in the project files. | Confirm the intended source and destination, then propose the edit. |
| Access denied. | Identify what could not be checked and request access. An unsuccessful search leaves the question open. |

## What does the pull request prove?

For a Fabric lakehouse with shortcut tracking enabled, the reviewer can inspect the proposed change to `shortcuts.metadata.json`. The agent can show the target it selected, the checks it ran and anything it could not verify. A clean file check still leaves a separate question for the deployed environment. Can the intended identity actually read Orders through the shortcut?

## Open up the loop

- [Anatomy of Context Engineering](../anatomy-of-context-engineering/README.md) follows the evidence into the next request.
- [How Does an AI Agent Read a File?](../how-does-an-ai-agent-read-a-file/README.md) shows how a tool gets a passage onto the desk.

## Sources

- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) describes one implementation of the agent loop, tools and permissions.
- [Microsoft Fabric lakehouse Git integration and deployment pipelines](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-git-deployment-pipelines) explains how lakehouse shortcuts are tracked and edited.

- [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions) explains repository and file scope.
- [Agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) describes how Copilot loads relevant procedures.
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) explains required status checks.
