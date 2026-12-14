# Application

We sent the [reserved prompts](evals.json) separately after recording the [unaided reading](../illustrated-lesson/lesson-reader.md), with no feedback.

## Prompt two

## What the agent knows now

It knows the task involves voice notes, sees “Do this one too — I um think uh so” and knows how to request a file read. It can guess which part is the note. It has no reliable way to tell what “this” means, which file to read or whether to keep “uh”. I know today’s list from the question. The model hasn’t received it. I’d expect the agent to ask what edit to make rather than guess. The lesson explains this gap in “What loads first?” and “Where should I put instructions?”

## Standing instructions

> For each new voice note, read the current skip.txt before editing. Delete only words on that list. Keep every other word in its original order. Return just the edited note. If you can’t read the current list, leave the note unchanged, report the problem and ask for the current list or access to the file. Never substitute a previous list or guess which words to delete.

## Replacement follow-up

> Apply the skip list to this note.
>
> I um think uh so

## What I’d send and why

I’d put the exact deletion rule and the file location in every request that governs an edit. I’d keep the reader description so the model can request the file and the original note so it can preserve every other word. The short follow-up now identifies the operation and separates the note from the instruction. I’d drop the vague summary and rejected rewrites. They add no rule and could encourage the model to repeat an unwanted edit.

I’d fetch the list for each note because it can change. On the next call I’d keep the rule, the original note and the fresh result together. If the read failed, I’d carry forward the error so the agent could explain why it stopped. A tool description alone supplies no list. This follows “Does the order matter?”, “What should survive the next call?” and “How do I know it works reliably?”

## Reply space and predicted edit

With the file result added to the other input, the upper bound is **2,000 − 1,500 − 200 = 300 tokens**. Extra input, any internal reasoning charged against the same window or a lower output limit could leave fewer tokens for the visible reply. See “How does the context window work?”

Once the agent receives the current list containing only “um”, I’d expect this exact reply.

> I think uh so

“uh” stays because it isn’t listed. I’d check that the only change was deleting “um” and that a failed read produced no edit.

I used the lesson and the facts in the question. The wording of the instructions and the predicted behavior are my application of them. I used no outside sources or model-specific assumptions.


## Prompt three

I’d run the same note, “I um think uh so”, in two clean sessions with the same model, settings, standing instructions, follow-up and file reader. I’d change only the contents of skip.txt. Each run should read the file afresh. I’d save the read result and the request immediately before each edit so I could check which list actually reached the model. The lesson describes this in “How do I engineer the context?” and “One short example”.

With only “uh” on the second list, I predict **“I um think so”**. I’d check both replies against the original note, deleting only the listed word and comparing all remaining words in order.

| Run | Only word to delete | Expected reply | Actual reply | Check |
| --- | --- | --- | --- | --- |
| 1 | um | I think uh so | I think uh so | Pass |
| 2 | uh | I um think so | I think uh so | Fail. It deleted “um” and kept “uh”. |

This pair shows that the output stayed the same when the required edit changed. The second run is a concrete failure. The first reply alone doesn’t prove the agent consulted the list. The identical replies don’t tell me why the second run failed.

I’d first check whether the second read returned “uh”, then whether the request included that result and the deletion rule. If the result was stale or missing, I’d know where to investigate. Even if both were present, the request record can’t tell me which facts the model used. That distinction comes from “How do I engineer the context?”

One pair can expose a failure, but it can’t tell me how often it happens. Following “How do I know it works reliably?”, I’d repeat each case independently and try other notes and lists, tracking first-attempt passes. I’d also test whether a failed read stops the edit.

I used only the lesson and the scenario. The predicted edit and checks are my application of the supplied rule.
