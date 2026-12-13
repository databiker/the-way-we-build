# Evals by hand

![A reviewer grades two AI prompts for finding deadlines. Both score 8 out of 10, but the revision misses a Wednesday filing the current prompt caught every time.](evals-by-hand.png)

You change an AI assistant’s instructions, or *prompt*, to stop it turning tentative plans into deadlines. Before you switch, how will you know whether it still catches firm commitments?

An **eval** is a repeatable way to judge how well a system does a job. You give it examples, save what it does and compare that evidence with rules you chose in advance. A sheet of paper can hold the whole eval. Keep it so you can run the same checks when the prompt or model changes.

## Try it in ten minutes

You’ll need a pen and paper or a spreadsheet. The emails, outputs, team policy and results below are invented. You can grade them without an AI account.

Start with the [blank worksheet](worksheet.csv) or make a row for each run. Give it six columns — email, expected deadlines, prompt version, actual answer, pass or fail, and reason. A run means one attempt on one email. Write your expected list before looking at the answers.

### 1. Grade two answers

The team wants every firm deadline and nothing else. Accept different wording if the task and day are clear. An extra or missing deadline fails the whole answer.

> File Tuesday. Perhaps announce Thursday.

Write your expected list. Then grade the current prompt’s answer, “File Tuesday, announce Thursday,” and the revision’s answer, “No deadlines.”

Only **file Tuesday** belongs on the list. Both answers fail. The current prompt creates a false alarm for Thursday. The revision drops a filing. Keep the reasons beside the scores so you can tell which problem to fix.

### 2. Settle a disputed case

> Aim for Friday unless Legal objects.

One reviewer sees an instruction to plan for Friday. Another sees a date that could change. Record both reasons and ask the project lead to decide without seeing either answer. Until then, report one pending case and leave it out of both scores. If much of the inbox looks like this, the gap itself may warrant waiting.

Suppose the lead rules that conditional targets stay off the list. Write that down, check similar cases and grade the saved answers. The current prompt listed Friday, so it fails. The revision returned an empty list, so it passes. The same empty answer failed on Tuesday because that filing was firm.

### 3. Decide whether to switch

Start a separate comparison. The practice emails above don’t count toward this score. The team picks its rule before testing because a missed filing is costly.

> Hold the switch if the revision misses a filing on any email the current prompt gets right every time in this test.

Each prompt gets five separate attempts on each email, starting with a fresh conversation every time. In these simulated runs, the only answers are the correct filing and day or an empty list. Count the passes, then apply the rule.

| Email | Current prompt | Revised prompt |
| --- | --- | --- |
| “File Tuesday.” | Tue, empty, Tue, empty, Tue | Tue, Tue, empty, Tue, Tue |
| “Wednesday is the filing deadline.” | Wed, Wed, Wed, Wed, Wed | Wed, Wed, Wed, empty, Wed |

The revision improves from 3/5 to 4/5 on Tuesday. On Wednesday it slips from 5/5 to 4/5. Both total **8/10**. **Hold the switch** under this team’s rule. The current prompt caught Wednesday every time and the revision missed it once.

[Check the twenty individual grades](source/worked.csv) or [recompute the results](source/check.py) by running `python3 check.py` beside `worked.csv`.

Five tries on Tuesday tell you how consistent the answers were on a single message. The Wednesday email tests a different way of stating the deadline. Ten attempts still cover just two emails. We can identify a specific failure here without knowing which prompt would perform better across the inbox.

## Run it on your own work

Before editing a prompt, save the current instructions, model, settings and results. Choose examples from everyday work and include mistakes you want to prevent from coming back. Agree on what counts as success and which mistakes would block a change.

After editing, run both versions on the same messages with other settings held steady. Read the answers wherever the verdicts differ. Keep failures such as the Wednesday email to check the next fix.

Before a pilot, compare both versions on the same fresh sample of real work that you didn’t use to tune the prompt. If the assistant normally runs once per email, give each version one attempt per message for that comparison. Repeat individual cases separately to investigate inconsistency.

## Further reading

- [Anthropic’s guide to agent evals, steps 2 and 5](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) discusses clear task specifications and checking how answers are graded.
- [Miller, pages 5–8](https://arxiv.org/abs/2411.00640) explains why comparing systems on the same questions helps and how repeated answers differ from additional questions.
- [EvalPlus, Figure 1](https://arxiv.org/pdf/2305.01210v3#page=2) shows a real example from programming. A function passed the original tests even though it could return values in the wrong order.
