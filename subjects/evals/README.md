# What are AI evals?

An **eval**, short for *evaluation*, is a systematic test of how an AI system behaves under particular conditions. You give it tasks, observe what happens, and judge the results against criteria you’ve chosen. You can use evals to choose between models, check whether an update fixed a problem, or find out where a system breaks down.

If you’ve tried a chatbot a few times and thought, “That last answer seemed better,” you’ve already run into the reason evals exist. Was the new version better, was the question easier, or did you happen to get a good answer this time? An eval gives you a way to tell those explanations apart.

## What are you trying to learn?

A model can solve a problem, an app built around that model can help someone solve it, and the person can learn to solve it independently. Each claim calls for a different test.

In a [field experiment with nearly a thousand high school students](https://pubmed.ncbi.nlm.nih.gov/40560616/), students who practiced math with a basic GPT-4 chat interface scored 48% higher on practice problems than a comparison group without AI. On a subsequent exam without assistance, they scored 17% lower than the comparison group. Both figures are relative differences in grades. A second interface built around the same model and designed to guide students through problems largely avoided the drop. The study leaves open how much students retained over the long term.

The distinction matters whenever you’re choosing what to measure. To test a **model**, you might give it a fixed set of questions. To test an **application**, include its instructions, the documents it looks up, and the tools it can use. To find out **what changes for people**, compare outcomes with and without the application, ideally assigning access at random. If the goal is time saved, count time spent reviewing and correcting answers. If the goal is better service, check what happened to customers, including those who had to come back a second time.

## How do you grade an answer when several answers could be good?

Start with what would make an answer useful. A good summary could be worded a hundred ways. You might require it to capture the main decision, name the person responsible for carrying it out, and make no claims the original document doesn’t support.

Those criteria form a **rubric**. The person or program applying the rubric is the **grader**. The share of summaries meeting all three criteria is one possible **metric**, a number that summarizes the results. Keep the individual judgments too. A summary that omits a name and one that invents a decision might both fail, but they call for different fixes.

Use the most direct evidence available. A program can check a calculation. A subject expert can spot a misleading omission. If an AI assistant can take actions, check what actually changed. For a meeting request, inspect the calendar to see whether the event exists and the action history to see whether the assistant waited for permission. The right meeting can end up on the calendar even if the assistant skipped that step.

Another AI model can grade thousands of responses quickly. That gives you a second system to evaluate. In [one experiment comparing similar answers](https://arxiv.org/pdf/2306.05685#page=5), a GPT-4 judge using the default instructions gave consistent verdicts only 65% of the time when researchers reversed the answers’ order. That measures consistency. To check whether the verdicts were right, you’d need independent judgments you trust.

Human reviewers can disagree too. If they disagree over a fact, check the source. If one wants a concise answer and the other wants more detail, both may have good reasons. You could measure preference separately from factual accuracy and find out which readers favor each style. A single vote for “best answer” loses that distinction.

## What does a score of 90% mean?

Ask *90% of what?* A **benchmark** is a shared test that lets people compare systems on common ground. Its usefulness to you depends on how closely the tasks and scoring rules match what you care about.

Choose cases by asking when the right behavior should change. A calendar assistant should book a fully specified meeting when authorized, ask for a missing time, and leave the calendar alone if you only ask about availability. [Testing all three situations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) catches a system that plays it safe by always asking another question. Where several responses would work, try a few with the grader to make sure it accepts them.

To estimate everyday performance, sample requests in roughly the mix you expect to see. To uncover weaknesses, deliberately seek out difficult cases. This second approach, often called [red teaming](https://arxiv.org/abs/2202.03286) when people actively try to provoke harmful behavior, can establish that a failure is possible. How often it happens in ordinary use is a separate question. Report the two sets of results separately.

How many cases do you need? A handful of carefully chosen examples can reveal a bug. To plan a search for rare failures, ask how rare a mistake you want a good chance of catching. If a particular mistake happens on 1% of requests, there’s about a **37% chance of seeing no examples** in 100 independent requests at that rate. Each request has a 99% chance of avoiding the mistake, and 0.99 raised to the hundredth power is about 0.37. For a 95% chance of spotting at least one such mistake, you’d need 299 requests, enough to bring the chance of missing it below 5%. Even then, seeing a single failure tells you little about the exact rate.

**What failure rate is acceptable?** That’s a judgment for the people responsible for the service, informed by the people who bear the consequences. Compare with the current process and consider how often the system will be used, how serious a mistake would be, and whether someone can catch and reverse it. At 10,000 requests a day, even 0.1% means ten mistakes a day on average. A team might tolerate ten formatting corrections and stop automatic bookings after one unauthorized invitation. Set separate limits for different kinds of errors before seeing the results.

Then ask *how many tries?* Suppose a system fails on its first attempt and succeeds on the next two. It failed on the first try, succeeded at least once, and fell short of succeeding every time. [All three ways of counting](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) are useful. A programmer who can run tests to pick a working solution may value several attempts. Someone who gets one reply needs to know how often the first one works.

Repeating a question helps measure consistency. Asking new questions helps measure breadth. Ten runs apiece on ten questions still cover just ten questions.

## Is 82% really better than 80%?

On the test itself, yes. Whether you’d expect the lead to hold up on future requests depends partly on **which cases changed**.

Imagine testing both versions on the same 100 requests. The old version passes 80 and the new one passes 82. Maybe the new version fixed two mistakes and kept everything else working. Or maybe it fixed twelve and broke ten. In the second scenario, almost a quarter of the requests changed outcomes. A slightly different mix of requests could easily reverse the lead.

For the twelve fixes and ten losses, a [standard calculation for paired results](https://arxiv.org/html/2411.00640v1) gives a rough 95% confidence interval from **7 percentage points worse to 11 points better**, assuming independent, representative requests. In plain terms, these results are compatible with a meaningful decline as well as a useful improvement. They don’t establish that the versions are equal. If a decline of even a few points would change your decision, test more fresh requests before relying on the lead.

> **Optional math · Reproduce the interval**
>
> In a spreadsheet, fill A1 through A12 with 1 for the fixes, A13 through A22 with −1 for the losses, and A23 through A100 with 0 for the unchanged cases. The average is 0.02, a gain of two percentage points. The sample standard deviation, `=STDEV.S(A1:A100)`, is about 0.471.
>
> Divide 0.471 by the square root of 100 to get the standard error, 0.0471. For an approximate 95% interval, add and subtract 1.96 times that error from 0.02. The endpoints are −0.072 and 0.112. With similar variability, quadrupling the number of independent cases would roughly halve the margin of error.

That interval covers sampling uncertainty. It can’t account for a biased grader or missing kinds of requests. If many examples come from the same conversation, treat them as a group when estimating uncertainty, since one misunderstanding can spoil every later answer.

And look at who lost ground. Suppose eight of the ten new failures were in Spanish. First check how many Spanish requests you tested and how many improved. Have fluent reviewers examine the losses for a shared problem, including errors in the grading instructions. Then compare both versions on fresh Spanish requests. If the failures are serious, keep the previous version available for affected users or pause the rollout while you investigate. A small sample can leave the size of a problem uncertain even when you’ve seen enough to act on a specific harm.

## How do evals help improve a system?

A failed case gives you something concrete to investigate. If an assistant quotes an obsolete refund policy, look at the document it retrieved. Give it the current policy directly and try again. If the answer improves, change just the search component and rerun the full application to see whether that fixes the problem for users.

Check the test itself, too. In [an experiment on AI coding assistants](https://www.anthropic.com/research/infrastructure-noise), changing the computing resources available during the test moved success rates by six percentage points. Some runs crashed under tight limits. Extra resources also let assistants try more demanding approaches. Match conditions when comparing models, and distinguish a broken test setup from a timeout that real users would experience. The latter belongs in a measure of service reliability.

Keep past failures so you can catch an old problem coming back. Also reserve unfamiliar cases for a separate check. Once you’ve rewritten instructions after reading the test answers, those examples have helped shape the system, even if the model never saw them in training.

A lower score on fresh cases doesn’t by itself prove memorization. In [a study of image recognition](https://proceedings.mlr.press/v97/recht19a.html), accuracy fell on newly collected images, yet the gaps between stronger and weaker models grew. The original test gave useful evidence about which model was better while leaving researchers too optimistic about how often it would succeed. Comparing both versions on the same fresh cases helps separate those questions.

After release, people will find uses and encounter problems the test designers missed. Decide ahead of time who will review incidents and what would trigger action. For instance, one confirmed booking without permission might be enough to switch an assistant back to drafting requests for approval. Add the incident to the eval, test the fix on related cases, and check for repeat incidents if automatic booking resumes.

The most useful eval results tell you **what the system did, under which conditions, and how far you can trust the finding**. Sometimes that’s enough to choose a version. Sometimes it tells you exactly which uncertainty to resolve before putting it in someone’s hands.
