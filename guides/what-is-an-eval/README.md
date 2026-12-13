# What is an eval?

[Evals · 1 of 4](../../chapters/evals/README.md) · [Next](../which-cases-belong-in-an-eval/README.md)

An **eval** is a repeatable test that compares what an AI system actually did with what you needed it to do.

Imagine you’ve rewritten the instructions for a calendar assistant. It finally knows how to rename a meeting and extend it. Would you give everyone the update?

![An eval uses saved calendar cases and a runner to compare two versions. The new version passes two of three cases, but it leaves a duplicate on Tuesday when moving a meeting to Wednesday. The team holds the change.](what-is-an-eval.png)

## When is one worth building?

Start when you expect to make the same judgment again. A mistake you’ve corrected twice, a task you want to delegate or a costly failure you can reproduce gives you a first case. For a one-off draft you can check immediately, reading it yourself may be enough.

Save a failure while you still remember what a correct result would look like. Run the check before adopting new instructions, tools or models. If a change breaks something that used to work, you’ve caught a **regression**.

## What would I put in my repository?

This example takes two files. You can choose different formats. A Markdown rubric can explain how to judge a summary. A calendar change lends itself to a check in code.

| File | What it does |
| --- | --- |
| [cases.json](source/cases.json) | Stores each request, the starting calendar, the expected calendar and whether the task is critical. |
| [run.py](source/run.py) | Gives each version a fresh copy of each case, grades the results and prints a comparison. |

Save both files together and run `python3 run.py` in that directory. The demo uses only the Python standard library. Two small functions simulate the versions offline. No AI service or real calendar is involved.

## Follow one case

**Request** — Move Tuesday’s Team Sync to Wednesday and keep the guests.

A **case** describes the job. A **trial** is one attempt at it. A **grader** checks the evidence. Here it compares the entire resulting calendar with the expected calendar, ignoring entry order.

- **What should change?** Team Sync moves to Wednesday at 10.
- **What should stay?** The guests, meeting length and unrelated Friday lunch.
- **What must disappear?** The Tuesday copy of Team Sync.

Checking only Wednesday would let a duplicate through. Checking every event in a real shared calendar could also flag unrelated edits by other people. This demo uses isolated copies so you know who changed what.

## How do you use the result?

The old version passes one case out of three. The new version passes two, but breaks the one task we designated critical. **Hold the change.** Fix the duplicate and run all three cases again.

Try it yourself. In a local copy of `run.py`, replace `calendar.append(dict(calendar[0], day="Wednesday"))` with `calendar[0]["day"] = "Wednesday"`. Predict which row will change. The new version should now pass all three cases.

For an actual agent, replace the two example functions with calls to the versions under test. Give each an isolated calendar, then read its state back. Keep cases and grading rules fixed. Repeat trials when results vary. A single miss warrants investigation and cannot establish a reliable failure rate.

[Research and design notes](source/research.md) · [Follow-up example on how a grader can miss a mistake](source/score.py)


The next three lessons use a separate experiment. [Choose two cases to test](../which-cases-belong-in-an-eval/README.md).
