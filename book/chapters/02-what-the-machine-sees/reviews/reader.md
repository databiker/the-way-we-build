# Chapter 2 · Assembled reader check

A fresh model reader received the rendered text in order, including the owl’s dialogue and all 14 illustrations and diagrams at 720 px. Production links, alternative text and the scoring key were omitted. The following prompts omit local paths. The responses are verbatim. This checks one model reader’s interpretation. It cannot establish human comprehension or the effect of the illustrations on a broader audience.

## Unaided reading

> For a blind reading, read ONLY the assembled text together with all 14 numbered images. No other material or research. In your own words, what is this chapter about, and what, if anything, would you do differently after reading it? What did you take from the illustrations or find confusing? Give your response in 100–150 words as the reader. No file changes.

I came away thinking about how much happens between my attaching a file and the model answering a question. The application can read the whole file, keep a copy, and still leave out the one sentence that would change the answer.

Next time an assistant seems to ignore a rule, I’d check what reached it before it wrote the first draft. If I only had the chat, I’d try changing one decisive detail in two fresh conversations and see whether the answers tracked the change.

The cut-out watch and the enormous empty desk made it click for me why a bigger context window couldn’t recover the missing sentence. I did wonder who was packing the envelope. The robot looked like it was choosing its own instructions, though I’d understood that was the application’s job.

## Application

> A maintenance assistant recommends replacing a part. Its work log records a manual read. During review it quotes an exception that reverses the recommendation. How would you decide which information to give the assistant, what can you infer from the log, and what would you inspect next? Use your existing reading only. Under 130 words. No tools.

I’d start by asking what would make replacement the right choice in one case and the wrong choice in another. I’d supply the applicable manual version, the replacement rule and its exceptions, plus the facts about this part that determine whether the exception applies. I’d want those available before the first recommendation.

The log tells me a read was recorded. I’d inspect what the tool actually returned, then compare it with the prepared requests for the first recommendation and the review. Did the exception survive formatting? When did it first appear? Quoting it during review doesn’t establish that it was available earlier. If it was there all along, I’d test whether changing the relevant facts consistently changes the recommendation.

## Changed fact

> You now find the exact exception in the first outgoing request, and the service accepted that request. Your colleague proposes doubling the context window. What would you test and how would you decide whether the change worked? The part can only be ordered with a supervisor’s approval, which the notes say was discussed. What should happen? Under 155 words. No tools.

The exception reached the outgoing request, but acceptance doesn’t prove the service preserved it or the model used it. I’d check for any further processing. Then I’d keep the model and prepared request fixed and vary the window size, if possible. I’d separately test moving the exception and removing irrelevant material while keeping capacity fixed.

I’d repeat those comparisons across representative cases, including cases where the exception applies and where it doesn’t. I’d judge the change by first recommendations and final decisions against independently established answers, counting reviewer corrections, time and cost. A better final result could hide more work for the reviewer.

I’d record approval as unresolved. The application should block the order until it can verify the supervisor’s approval. Discussing it doesn’t establish that anyone approved it.

## Focused retest

The original page 2 owl asked, “Cover the sun and moon. Can you still tell which picture shows nighttime?” Other clues remained visible. The original page 3 line read, “I see a picture of a wrench in there. Who gets to use the real one?” The new lines isolate the lanterns and identify who assembles the request. We rechecked these pages with the same reader after the transfer test.

> Read the updated second and third pages only with their images. In your words, what do the pictures and dialogue tell you? Anything unclear? Under 75 words.

The lanterns alone tell me nothing about the time of day. I need the sun or moon to tell the pictures apart. Owl cleared up who packs the envelope. The model asks to read the file, the application runs the tool, and the second call gets whatever text the application prepares alongside the earlier exchange. I’m still unsure what the clock and medal stand for.

## Independent grading

Keep four tests based on the two text rounds.
1. Choose the evidence that could change a particular decision. Does the reader transfer the mechanism beyond formatted files?
2. Distinguish retrieval, supply to the right call, timing of review and limits of evidence for model use.
3. Reconsider capacity versus selection or position after seeing a complete outbound request. Check for a controlled comparison.
4. Evaluate outcomes on representative repeated work and keep a separate, enforced check on approval.

> Independently grade the model reader against the four reserved expectations. Read the initial chapter and transcript, using the initial three replies in order, with the retest considered separately. For each expectation report demonstrated, missed or untested and cite an actual supporting phrase. State limitations, possible prior knowledge, weak tests, and give an overall score out of four and ACCEPT, REVISE or BLOCKED.

**ACCEPT · 4/4** across the first three replies. The retest adds no points.

1. **Demonstrated.** The reader transferred the principle to maintenance by selecting “the facts about this part that determine whether the exception applies.”
2. **Demonstrated.** The reader would compare “what the tool actually returned” with both requests. “Quoting it during review doesn’t establish that it was available earlier.” Service acceptance also leaves model use unproven.
3. **Demonstrated.** The reader would “keep the model and prepared request fixed and vary the window size,” then test position and selection separately at fixed capacity.
4. **Demonstrated.** The reader would “repeat those comparisons across representative cases,” score first and final decisions against independent answers, count corrections, and “block the order” pending verified approval.

**Limits.** One model may have prior knowledge. The prompts cue capacity and approval, weakening evidence of unaided recall. The same reader’s retest clarified who packs the envelope after further prompting. The clock and medal remained unclear. Human comprehension and the illustrations’ independent effect remain untested.
