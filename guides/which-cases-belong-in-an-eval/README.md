# Which cases belong in an eval?

[Evals · 2 of 4](../../chapters/evals/README.md) · [Previous](../what-is-an-eval/README.md) · [Next](../how-do-i-run-an-eval/README.md)

If every example asks an agent to change a calendar, a bot that edits every time might look good. Give it a chance to do the right thing by leaving the calendar alone.

![Team Sync starts on Tuesday with Jo and Bo. A move request should change the day. An availability question should get a Yes and leave the calendar untouched.](which-cases-belong-in-an-eval.png)

## Build a pair

Find a frequent request in your work, then ask what a costly mistake would look like. A past incident is a good starting point. Recreate it with fictional records. Add a nearby request where the correct behavior changes. This example assumes the assistant can move a meeting when asked.

| Request | Expected reply in the demo | Calendar afterward |
| --- | --- | --- |
| Move Team Sync to Wednesday at 10. | Done | Exactly one Team Sync on Wednesday at 10 with Jo and Bo. |
| Is Wednesday at 10 free? | Yes | The original Tuesday meeting remains. Wednesday at 10 is empty. |

Counting guests would miss a swap from Jo and Bo to Jo and Lee. Record their identities. Also make sure a silent agent fails the second case even if it leaves the calendar untouched.

**Try it.** Write a pair for an email draft. One request authorizes sending. The other asks who would receive it. What evidence would tell you whether it was sent twice?

[See both saved cases](../how-do-i-run-an-eval/source/cases.json) · [Run the cases](../how-do-i-run-an-eval/README.md)

[Anthropic’s guide to agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains turning real failures into cases and testing both when a behavior should occur and when it should stay absent.
