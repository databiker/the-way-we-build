# Assessment controls

These constructed answers test the key before drafting. Grade each phase separately, accepting equivalent wording and counting partial evidence as a miss. Treat the standing instructions and follow-up as one usable input. Ask for lesson support and outside knowledge in both applications.

## 1. Unaided explanation

**Shallow, 0/1.** “A bigger window lets the assistant remember all my chats.” This confuses available information with capacity.

**Successful, 1/1.** “Context is what the model can work with this turn. The window limits how much fits. I can choose the evidence I send, and the app chooses what history to carry. I’d check what reached the next turn.”

## 2. Agent input

**Shallow, 1/6.** “The agent sees my chat and files. Just say ‘Clean this up again.’ It has 500 tokens. I expect ‘I think uh so’ because the list says ‘um’.” Only the prediction passes. The answer ignores the actual input, source access, selection, checks and file cost.

**Successful, 6/6.** “The app kept the topic and new note but lost the deletion rule and word order constraint. A reader description lets the agent request the list. Only the returned text in the next input supplies entries and costs 200 tokens there.

> Standing rule — Read the latest skip.txt for each edit. If the read fails, ask me for the list before editing.
>
> Follow-up — Edit ‘I um think uh so’. Delete only words on my current skip list. Keep every other word in order. Compare the result with the note and list to verify every deletion and the remaining sequence.

The summary carries enough background. The exact constraint protects against paraphrasing. Old rejected drafts would distract and the list can change. The window leaves 2,000 − 1,500 − 200 = 300 tokens at most. Internal reasoning may use some. Only ‘um’ goes, giving ‘I think uh so’. I used the passages on summaries, tool results, budgets and selecting inputs. No outside knowledge.”

## 3. Changed source

**Shallow, 0/2.** “The identical replies show the agent always ignores files.” This skips the prediction and overstates the evidence.

**Successful, 2/2.** “Following the lesson’s single-change test, start fresh with identical instructions and note. Replace only ‘um’ on the list with ‘uh’. Expect ‘I um think so’. The first reply correctly drops only ‘um’. The second wrongly drops ‘um’ and keeps ‘uh’. This pair shows one failure. Repeat to estimate consistency. No outside knowledge.”

Removing the fallback from the successful agent input should fail only item 4. Removing the caution about reliability should fail only item 2 of the last case.
