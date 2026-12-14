# What is an eval?

An **eval**, short for evaluation, is a repeatable way to measure how well an AI system performs a particular task. You decide what good performance means, give the system work to do, and check the results against that standard.

Why go to the trouble? The same AI can give different answers to the same request. A change can improve some answers and make others worse. One good response tells you what the system *can* do. An eval helps you understand how reliably it does it, where it fails, and whether a change is worth keeping.

![An eval combines test cases, criteria and a grading method. Run both versions on the same cases and inspect which failures changed.](understanding-evals.png)

## Is it a file? Is it code?

People use “eval” for both the **test you define** and the **process of running it**. You can describe the test in Markdown, keep inputs and expected results in a spreadsheet, and grade the outputs yourself. Software can automate any of those steps. The file format is up to you.

The distinction matters. Saving a checklist tells you what you intend to check. Running it produces evidence about a particular version of your system.

## What actually gets evaluated?

You choose the boundary. You can test a model, a prompt, a single step, or an entire agent with its tools and instructions. A model can produce a convincing answer while an agent fails to complete the work. If the job requires changing something, check the resulting state directly whenever possible.

## How do you build one?

1. **Name the decision.** What evidence would make you keep a change, revise it, or stop a release? Set that standard before seeing the results.
2. **Choose cases.** Start with a sample of ordinary requests from the intended audience. Add known failures, uncommon but costly mistakes, and cases near the boundary where the right answer changes. Report those groups separately so a deliberately difficult test set doesn’t look like a real-world failure rate.
3. **Define success.** Write down what must happen, what must never happen and where several answers could be valid. Treat a failure as release-blocking when its consequences are unacceptable even if the average improves. Consider severity, reversibility and whether anyone will catch it in time.
4. **Choose how to grade.** Use code for exact checks. Use people for judgment. If another model scores the work, compare its decisions with human judgments on both good and bad outputs before relying on it.
5. **Run and compare.** Keep the cases, grading rules and conditions consistent. Repeat trials where outputs vary. Save individual results so you can identify new failures, fixes and persistent problems. Check the grader too.
6. **Test beyond the fixes.** Keep some cases out of development. Otherwise you may learn how well you tuned the system to familiar questions while learning little about new ones.

## When should you build it into a system?

For one output you can inspect cheaply and confidently, direct review may be enough. Save a repeatable test when the task recurs, a failure matters, or you need to compare versions. Automate the checks you trust when manual repetition becomes expensive.

An eval can run **outside** the live product. Run it before changing a prompt, model, tool or workflow. After release, inspect real failures and add important ones to future tests. If a particular action must be checked every time, build that check into the live workflow as well. A passing eval cannot guarantee the next action will be correct.

**The most useful question after a run is “Which failures changed, and do they change our decision?”**

## Further reading

[Anthropic on evaluating agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) covers outcomes, graders and repeated trials. [HumanEval](https://arxiv.org/abs/2107.03374) distinguishes success in a single attempt from success across multiple attempts. [EvalPlus](https://arxiv.org/abs/2305.01210) demonstrates how additional test cases uncover errors missed by a smaller suite.
