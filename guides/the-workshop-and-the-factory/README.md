# The Workshop and the Factory

You’ve just finished the Orders shortcut. Tomorrow someone asks for a shortcut to Invoices. What will happen again without you having to explain it?

![The workshop gives one agent instructions, skills, tools and checks. In the factory, the same worker takes queued orders, builds and checks each change, and sends failures back for revision.](the-workshop-and-the-factory.png)

**The workshop is the environment where the agent works.** The noticeboard holds project rules. The manuals explain how to carry out a task. The tools let the agent inspect and change files. The brass press represents a check the agent can run.

**The factory is the repeatable process that uses that environment.** It defines what starts the work, which checks run, where failures go and what the next person receives. One agent can run the whole loop.

## Follow the inspection press

Suppose your team wants to prevent duplicate shortcuts in a lakehouse. You write a test that compares the proposed target with existing targets, even when their display names differ. You’ve added a capability to the workshop.

Now decide when to run it and what to do with the result. Here’s one way to build that part of the factory.

| When this happens | The process does this |
| --- | --- |
| A work order names a source and destination | Look for an existing shortcut before preparing a change. |
| The target already exists | Return the existing path for review. A new file may be unnecessary. |
| A pull request proposes a change | Run the duplicate test and record the result as a required check. |
| The check finds a duplicate | Block the merge, report the conflicting paths and rerun the check after revision. |
| The check passes | Hand the change and test results to a reviewer. |

The picture shows one route through the factory. If the agent lacks access to the source, repeating the same search won’t help. Pause the order and tell the owner which access is missing.

## Where should you make a fix?

If the test runs and misses a duplicate, improve the test in the **workshop**. If the test catches duplicates but some changes skip it, fix the **factory** by changing when the test runs and what it gates.

[Follow the Orders work order through the agent loop.](../what-happens-after-i-give-an-ai-agent-a-work-order/README.md)

## Further reading

Workshop and factory are the book’s metaphors. These sources describe the mechanisms behind them.

- [Anthropic on building effective agents](https://www.anthropic.com/research/building-effective-agents) explains how workflows can coordinate model calls and tools.
- [GitHub Actions workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) explains how events trigger jobs.
- [GitHub protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) describes how required status checks govern merging.
