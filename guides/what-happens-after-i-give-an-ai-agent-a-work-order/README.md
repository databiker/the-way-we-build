# What Happens After I Give an AI Agent a Work Order?

> Create a Bronze shortcut to the Orders table. Open a pull request.

The first useful action might be a search. If the project already has a shortcut pointing to the right table, the agent could save you a duplicate and a code review.

![A work order enters a project. The harness builds context, the model requests a search, a tool runs, and the result returns to the next model call. Later turns edit the lakehouse definition, verify the change and open a pull request.](what-happens-after-i-give-an-ai-agent-a-work-order.png)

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
