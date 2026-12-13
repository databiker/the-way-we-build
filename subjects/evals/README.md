An **eval** is a repeatable way to find out how well an AI system does a job. You give it examples of the work, decide what counts as success, and check what actually happens.

You’ve probably done a rough version of this already. You change a prompt, try the example that was giving you trouble, and the answer looks better. Then you wonder, *what happened to all the examples that used to work?* Save those examples and the rules you used to judge them, and you can answer that question every time you make a change.

## Build one from a mistake

Suppose you’re building an assistant that turns meeting transcripts into a list of commitments. Here’s part of a meeting.

> **Maya** — I can send the draft Friday if Legal signs off.  
> **Leo** — Let’s leave the date open until we hear back. I’ll call Legal tomorrow.

The assistant writes “Maya will send the draft Friday. Leo will call Legal tomorrow.”

Every name, action, and date appears in the transcript. Yet someone reading the summary might plan their week around a deadline nobody agreed to.

What should the assistant have written? “Leo will call Legal tomorrow” is fine. So is “Leo will call Legal tomorrow. Maya’s Friday delivery depends on approval and remains unconfirmed.” Suppose your product allows tentative plans as long as they’re clearly marked.

That gives you two questions you can use to grade an answer.

1. Did it capture Leo’s commitment, including who will do what and when?
2. Did it avoid presenting Friday as a firm deadline for Maya?

The original answer passes the first check and fails the second. An empty answer does the reverse. **You need both checks because the easiest way to stop inventing commitments is to stop reporting any.**

You’ve just made one **test case**. The transcript is the input. The two questions form a **rubric**, a set of criteria for judging the result. A **grader** is whoever or whatever applies those criteria. You can be the first grader.

## Find out whether the fix works

Say you add an instruction to the prompt asking the assistant to include only definite commitments. Before trying it, make a second case by changing just the end of the meeting.

> **Leo** — Legal just signed off.  
> **Maya** — Great, I’ll send the draft Friday.

Now leaving Maya’s deadline out is a mistake. This pair tests whether the assistant can follow a change of plan. A system that simply skips anything near the word “if” will struggle.

Build a small collection like this. Include ordinary meetings, meetings with no commitments, decisions reversed late in a discussion, and examples of mistakes users have reported. A handful of carefully chosen cases can reveal a bug. To estimate how often users encounter it, you’ll also need a sample that reflects their actual mix of meetings. Keep those results separate so adding difficult tests doesn’t make it look as though the product got worse.

Run the current version, your **baseline**, and the proposed version on the same inputs. Keep the grading rules fixed. Here’s a hypothetical result from 20 meetings, with one run per meeting.

| Result | Meetings |
|---|---:|
| Both versions passed | 13 |
| Only the new version passed | 4 |
| Only the old version passed | 2 |
| Both failed | 1 |

The pass rate rose from 15/20 to 17/20. Would you ship the change?

I’d read the two newly broken cases first. Suppose both dropped firm deadlines after someone resolved a condition. Now you have a specific idea to test. Ask the assistant to use the **last agreed status** of each action. Keep those two cases so you’ll catch the problem if it comes back. That’s called a **regression test**.

Two more checks help you interpret the improvement.

- **Try the same meetings again.** AI systems can give different answers on repeated runs. If the old and new versions keep trading places, the two extra passes are weak evidence for a change. Repeat both versions under comparable conditions and report how often each succeeds.
- **Try fresh meetings.** After several rounds of editing the prompt around these examples, you’ve effectively taught it the test. Set aside some meetings you won’t consult while making changes. This *held-out set* helps you see whether the improvement carries over. Repeating one meeting a hundred times tells you about consistency on that meeting. It can’t tell you how the system handles a hundred different meetings.

## How do you grade hundreds of answers?

Automate the parts you can define precisely. Code can check that every task has an owner field. It takes more judgment to decide whether the person named actually volunteered.

For that, you could give another AI model the transcript, the proposed summary, and your rubric. Ask it to quote the evidence for each commitment and flag any unsupported ones. This is often called an **LLM judge**. It can make the same mistake as the assistant, so test it too.

Take a sample you’ve graded yourself. Include a fluent answer that invents a deadline and an unusually worded answer that gets everything right. Compare the judge’s decisions with yours case by case. Look separately at bad answers it accepts and good answers it rejects. If two human reviewers disagree about whether tentative plans belong in the summary, settle that product question before trying to make the judge more consistent.

For qualities like readability, it can be easier to show reviewers two anonymous summaries and ask which makes the next steps easier to find. Let them choose a tie. Keep factual accuracy separate so a polished sentence can’t compensate for an invented promise.

## What changes when the assistant can take actions?

Imagine the assistant also creates tasks in a shared tracker. It says “I created Leo’s task.” Where would you look to grade that claim?

Check the tracker. In a test workspace, verify that the right task exists exactly once, with the right owner and due date. If the assistant needs permission before creating tasks, check the sequence of messages and actions too. A correct task created without permission would look identical in the tracker.

There’s a memorable example in [the τ-bench research paper, Appendix C.2.1](https://arxiv.org/html/2406.12045v1#A3.SS2.SSS1). In a simulated store, an assistant successfully exchanged a keyboard. That operation changed the order’s status, blocking an exchange for a thermostat on the same order. The final operation, a transfer to a human, also succeeded. The customer still didn’t get both exchanges. Reading the sequence reveals where to intervene. The assistant needed to collect all the items before submitting the exchange.

## Your first eval can fit in a spreadsheet

Put one case per row. Save the input, what a good result must do, what it must avoid, the actual output from each version, and a short reason for each failure. Record which prompt and model you ran so you can reproduce the comparison.

Start with a mistake you care about and a nearby case where the opposite behavior is correct. Run both, read the answers, and change one thing. As you see new failures in real use, add them to the collection. Over time, that gives you a record of what “good” means for your users and a way to check whether you’re getting closer.

For a practical next step, [OpenAI’s evaluation guide](https://developers.openai.com/api/docs/guides/evaluation-best-practices/) covers choosing examples and metrics. [Anthropic’s guide to agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) goes deeper into grading actions, reviewing failures, and measuring reliability across attempts.
