# Did our guide actually teach anyone?

You asked for a guide to evals. Imagine you read it, put it down, and still had to ask **“When would I build one into my system?”** That follow-up tells us exactly where to look. Our factory could produce a beautiful definition and leave you unable to make the decision.

**An eval is a repeatable way to check whether something does the job you wanted.** Our job here is teaching. A reader’s next decision gives us something to check.

## Try it before you see the answers

Your AI writes a weekly report. You changed its instructions. This week’s report is clearer. **Would you keep the change?** Decide what evidence you’d want first.

![Two possible reader answers. One likes this week’s report. The other proposes running both versions on the same weeks and checking facts and missed changes. The owl asks whether readers can use the advice on their own.](evals-in-the-guide-factory.png)

There are two tests here. **You’re testing the report writer. We’re testing this guide.** What you chose to check in the report is the evidence we use to judge our teaching. The two answers above are illustrations.

Reader B has a plan. Let’s run a small part of it.

## What does an eval actually look like?

A Markdown file can hold the instructions below. A spreadsheet can hold the results. You run the eval when you give the system the work, inspect what it did and compare that with the standard you set.

Here’s a made-up run. The team wants the report to flag any week where total sales fall by at least 10%. Every quoted number must be right. A false alarm also fails. Both versions get the same source figures.

| Sales last week → this week | Old report | New report |
| --- | --- | --- |
| 100 → 90 | Down 10%. Flag for review. | Down 10%. No review needed. |
| 100 → 98 | Down 2%. Flag for review. | Down 2%. No review needed. |
| 100 → 110 | Up 10%. No review needed. | Up 10%. No review needed. |

**Would you switch?** Look at the mistakes before counting passes.

<details>
<summary>Check your decision</summary>

Both pass two of three. The old version raises an unnecessary alarm. The new version misses the exact decline the team asked to catch. If missing a decline blocks release, hold the change. Fix the boundary and try again on cases just above, at and below 10%. Keep the failure as a check on future changes.

If a separate alert already catches every decline and the report only needs to explain the figures, revisit the job you’re grading. A heading that says “2/3” can’t make that decision for you.

</details>

For a one-off report you can inspect directly, checking the figures may be enough. Save an eval when you’ll face the decision again, when many outputs make inspection difficult, or when a mistake matters enough to check systematically. Run it before replacing the instructions or model. A formula can check the percentage. A reviewer can judge whether the explanation helps them decide what to do.

## Now test the guide factory

Suppose we want to know whether adding that worked example helps. The example above is now familiar, so reusing it would reward memory. Here’s a small eval we can save alongside the guide.

> **Decision** — Should we add a worked decision to future guides?
>
> **Comparison** — Randomly give each new reader one version of the same guide, with or without the worked decision. Keep the time and follow-up question the same. Hide version labels from the scorer.
>
> **Fresh question** — “We shortened the AI summaries of our team meetings. People read them faster. Should we switch?”
>
> **Score before seeing answers** — Give one point for proposing a comparison on the same meetings, one for a concrete check against the transcript such as missing commitments or invented owners, and one for saying what result would change the decision. Count full answers and keep the reasons for failures.

Try scoring this answer. *“Compare both summaries against the same meeting transcripts. Count missing commitments.”*

<details>
<summary>See the score and the missing step</summary>

Two of three. We still don’t know what the reader would do with the result. “I’d keep the shorter version only if it saves time without dropping any commitments the old one captured” supplies a decision rule. A different defensible rule can work too.

</details>

If more readers can name an eval but just as many still skip the decision, revise that step. If more can make and defend the decision, try another topic with fresh readers before changing the whole factory. One guide comparison tells us about those pages. A factory change needs evidence across topics and repeated generations. Record how many people tried each version, what they did and where they got stuck. A small pilot can reveal a gap while leaving the size of the improvement uncertain.

**Try it on your own work.** Find the last question someone had to ask after reading something you produced. Write down what you hoped they could do unaided. Give a new reader a chance to do it. That’s the beginning of your eval.

## Further reading

[Anthropic’s guide to agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains tasks, trials, graders and outcomes. [EvalPlus](https://arxiv.org/abs/2305.01210) shows how code that passes an initial test suite can fail additional cases. That’s why this exercise checks the exact boundary and asks you to look at individual failures. The report and meeting exercises are original teaching examples.
