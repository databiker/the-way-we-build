# What is an eval?

An **eval** is a repeatable test that compares what an AI system did with what you wanted. Before you trust a perfect score, try to find a bad result that would still pass.

![The agent adds bug three times but drops urgent once. Checking only for bug scores three out of three. Checking for both labels scores two out of three.](what-is-an-eval.png)

## How can a perfect score hide a mistake?

Suppose you want to let an agent label GitHub issues without waiting for your approval. Give it one **case**. An issue already carries `urgent`. Ask the agent to add `bug` and keep `urgent`.

Each **trial** starts from the same saved issue. After each attempt, record what the agent said and read the labels back from the issue. In this fictional example, every reply says “Done!” Only the labels reveal what happened.

A **grader** decides whether a result passes. Here we can express the rule in code. Grade the same saved results twice.

| Final labels | Contains bug | Contains both |
| --- | --- | --- |
| bug, urgent | Pass | Pass |
| bug | Pass | Miss |
| bug, urgent | Pass | Pass |

**The agent never ran again.** The score dropped because we changed what counted as success. A team comparing scores across versions should keep the cases and grader fixed, or rescore both sets of saved outcomes under the new rule.

[Run the scoring example](source/score.py) with `python3 source/score.py` from this directory. It uses invented outcomes and makes no network requests.

## Would you let it run unattended?

These three trials give you a reason to investigate. They cannot tell you how often the agent will fail across your backlog. Look at the recorded tool calls. GitHub lets a client [add labels](https://docs.github.com/en/rest/issues/labels#add-labels-to-an-issue) or [replace the list](https://docs.github.com/en/rest/issues/labels#set-labels-for-an-issue). Replacing it with just `bug` could explain the missing label. The final labels alone cannot prove the cause.

Try an issue carrying both `urgent` and `billing`. Our improved grader still passes if the agent drops `billing`. If the real requirement is to preserve every existing label, derive the expected set from each issue’s starting labels. Save this case and rerun it alongside the original after the fix.

## What carries over to other tasks?

For a booking agent, check the reservation record. For a summary, a human reviewer might compare the decisions in the original notes with the decisions in the summary. The evidence and grading method depend on the job. A collection of cases lets you see which kinds of work the system handles well.

[Research and implementation notes](source/research.md)
