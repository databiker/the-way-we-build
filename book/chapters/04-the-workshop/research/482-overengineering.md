# [How do we know if we are overengineering an agentic system?](https://github.com/databiker/the-way-we-build/issues/482)

A step is excessive when removing it saves work while preserving the outcomes and protections that matter. Loading a skill adds context that can prompt an agent to reread files. A handoff to another agent can lose a constraint. An extra review or validation step can delay delivery, reject a correct change and leave another rule to maintain.

On 300 SWE-bench Lite tasks, [Gloaguen and colleagues](https://arxiv.org/html/2602.11988v3#S4.SS2) found that adding model-generated repository instructions raised average inference cost by 20% over runs without an instruction file. Agents ran more tests, yet the researchers found no statistically significant change in the share of issues resolved. They tried each configuration once per task, leaving repeatability open.

**Try removing one step.** Decide in advance how much loss in routine task success you can tolerate and which failures are unacceptable. Use the full system as a baseline. Disable one optional step at a time, keeping the model, tools, budget and grading rules fixed. Run [repeated trials](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) on the same representative tasks from clean starting states. Compare final results by task, elapsed time and total spend per accepted result, including failed attempts.

Suppose removing a second automated reviewer saves time. You can tolerate losing one percentage point of routine task success. If the 95% confidence interval for that loss spans zero to three points, keep testing. Remove the reviewer only when the upper bound falls within tolerance and all safeguards hold.

Keep the [GitHub required status check](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging) in both versions. In a test repository, deliberately fail it. For a user without bypass rights, both versions should block the merge. Routine successes alone would never test that protection.
