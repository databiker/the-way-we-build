# What makes an outcome clear?

**Guide ID:** 01.33

**Status:** Illustrated draft

“Fix the names” could mean correcting spelling, changing the order of a list or showing more of a person's name. An agent can carry out a plausible interpretation and still solve the wrong problem.

A clear **outcome** describes what should be true when the work is finished. It identifies the target, the reason for the change, observable success and important constraints. GitHub's guidance for coding-agent tasks recommends a clear problem description and acceptance criteria: the conditions a good solution must meet. [Scoping a task](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results#making-sure-your-issues-are-well-scoped)

![A vague “Fix the names” request leaves three questions unanswered. A clear outcome names the greeting, shows expected greetings for Maya Chen and Maya, and keeps stored names unchanged. A tag asks for check results, and the scroll says to define success while leaving room to choose the steps.](01.33-clear-outcome.png)

Look at the three hanging questions below the vague request. The larger sheet answers them. **Which display?** The greeting. **What should appear?** The full saved name, so people see the name they entered. **What must stay?** The stored names. This is a small display correction, with a boundary around the information it reads.

The paired slips make the desired behavior observable. If the saved name is `Maya Chen`, the expected greeting is `Hello, Maya Chen!`; a result showing only `Hello, Maya!` would fail that case. If the saved name is `Maya`, the greeting should be `Hello, Maya!`. The tied bundle below represents stored names that the change must preserve. These are **expected results in a constructed example**, not outputs from a completed agent run.

You could express the outcome in ordinary language:

> In the greeting, show the full saved name so people see the name they entered. Preserve the name's spelling and order, including one-word names. Keep stored names unchanged. Show the resulting greetings and the checks you used to confirm both the display and the unchanged stored names.

This gives the worker a destination and a way to report evidence. It leaves room to inspect the existing program and choose the appropriate edit. You do not need to guess a function name, demand a particular search command or list every keystroke. If you already know a required implementation constraint, include it; leaving choices open does not mean hiding requirements. The following guide adds relevant context to make the request usable.

The tag “Ask for check results” matters. A statement such as “fixed the greeting” does not show that either condition was met. You can compare actual greetings with the expected text and inspect whether the stored names changed. Later guides show how to inspect edits and check a running result. Clear instructions still need validation; the agent can misunderstand them or make a faulty change. [Reviewing Copilot's output](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#review-copilots-output)

Keep uncertainty visible. If the program allows an empty saved name, neither pictured example tells the worker what to display then. Agree on that behavior before changing it, or leave it outside this assignment. Two examples help explain the rule; they do not cover every possible case. Likewise, “keep stored names unchanged” states a constraint for this task; it does not itself enforce access controls. [Instructions and enforcement](https://code.claude.com/docs/en/best-practices#deterministic-and-non-deterministic-instructions)

Try judging this proposed result: both greetings match the slips, but the stored name `Maya Chen` was rewritten as `Maya`. Is the outcome met? No. The visible greeting passes, but the preservation condition fails. A clear outcome makes that decision possible before anyone starts editing.

**Define success and its boundaries. Leave room to choose the steps, then ask for evidence.**

Next, [what makes a useful prompt?](../02-what-makes-a-useful-prompt/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
