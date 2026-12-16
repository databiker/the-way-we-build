# Chapter 4 · Reading the chapter

A fresh model reader saw the [illustrated candidate](https://github.com/databiker/the-way-we-build/tree/b0d513703df88a2317e761c7098f165d0511d723/book/chapters/04-the-workshop) on nine 390 px pages in order. The same pages were available as selectable text and the three diagrams could be enlarged. We withheld the original issue, goals, review notes and expectations. No other sources were permitted. Responses below are verbatim.

## First reading

*Having read these pages, what would you tell a colleague who missed them? What, if anything, is still unclear? Up to 190 words.*

> I’d tell a colleague to check where the agent started before switching models. The same command returned two perfectly accurate headings because the book and Chapter 3 each had a README. No model was involved.
>
> In Copilot, the model can ask to read a file. The harness assembles the input, offers tools, checks permission, runs the reader and sends back the result. That’s how words from a local file can reach a cloud model. And a correct quote doesn’t prove the model requested a read. Project instructions might already have supplied the text.
>
> I’d compare models in fresh, matched sessions and score finding the right file separately from quoting it accurately. For publication, I’d have software withhold a quote unless a successful read of the intended source supports it. Whether two passages contradict each other still takes judgment.
>
> One practical question stayed with me. If the agent reads several files containing the same line, how does the publisher know which read goes with the quotation? The diagram says to find the corresponding read, but I couldn’t see what links them.

## Applying the idea

*A team uses a writing assistant to quote the heading of the current policy. The answer is perfect. With the same model selected, they remove its only file reader. The heading still comes back perfectly. What would you tell the team, and how would you investigate? Use only what you’ve already read. Up to 140 words.*

> Removing the reader closed one route to the heading. The assistant may have received it with the question. A perfect answer alone can’t establish that it checked the current policy or bypassed a restriction.
>
> Check which copy and revision count as current. Look for file references in project instructions, attachments and earlier messages. In the activity log, match any read request to its path, outcome and returned text.
>
> Then test on a disposable copy. Put an unpredictable word in the heading and keep it out of the question. Run two fresh sessions with the same model, files, instructions and permissions, changing only whether the reader is available. Repeat with a new word for each pair. If the record still doesn’t show how the heading reached the model, leave that question open.

## Reconsidering the evidence

*New information. In the original run a read succeeded against yesterday’s copy. In the second, the current heading was attached to the request. A third run restores the reader, switches models in the same conversation and quotes the current heading. What changes in your explanation? What would you change for the next hundred requests, and what comparison would you trust? Use only what you have read. Up to 170 words.*

> The first run read yesterday’s copy, so it never verified the current heading. The attachment explains how the second run could answer without a reader. The third model may have inherited the heading from the conversation. We also restored the reader, so we can’t credit the model switch for the result.
>
> For the next hundred requests, I’d use `head` if the heading is always the first line. Identify the authoritative copy and revision, then have the publishing program withhold any quote unless it matches a successful read of that source. Even identical wording in yesterday’s copy would fail that check.
>
> I’d trust repeated comparisons in fresh sessions with the same current files, question, instructions, permissions and tools. Remove attachments and other clues that supply the answer. Check which tools each model actually gets. Score two things separately — how often the agent reads the intended source and, when it does, how often it quotes the heading exactly.

## Follow-up on attribution

The first account did not name the suppliers. We added one question without giving the names.

*One further question from memory. In the chapter’s Copilot example, who supplied the different parts, where did the work happen and what couldn’t you tell from the record? No rereading or other sources. Up to 110 words.*

> GitHub supplied Copilot CLI, the harness running on our computer. Microsoft trained MAI Code 2 and provided Azure AI Foundry, which served the model in GitHub’s cloud account. The model requested a read. The CLI checked permission and ran the file reader locally, then sent the text back to the cloud for a second prediction. The CLI displayed the answer.
>
> The timeline could show the tool request, path and result. It couldn’t reveal the exact order of every instruction the model received or which physical server answered. The hosting documentation didn’t identify the inference engine either.

## Revision and focused retest

We revised [page 8 and the replay](https://github.com/databiker/the-way-we-build/commit/ac37b4aa7f309834830ea4ae779cb44c726f3171) in response to the reader’s question about linking quotes. The same reader saw only the revised page.

*Does the new page answer your remaining question? If two sources support the wording of a quote but the agent cites a read of the wrong source, what happens? What can’t this establish? Up to 95 words.*

> Yes. The agent supplies a read number with the quote. The program uses that number to retrieve the path, outcome and returned text. Citing read 6, the temporary file, gets the quote withheld even though read 1, the book’s README, contains identical words.
>
> A passing check establishes that the cited source supports the quotation. It can’t tell us where the model actually got the words, which edition deserves our trust, or whether two passages genuinely disagree.

## Expectations reserved before drafting

1. Separates the model, its supplier and hosting service from the agent product, its coordinating software and the place tools run. Gives a concrete example and a limit on what can be observed.
2. Traces an operation from instructions and available tools through a permission decision, execution and evidence supplied on a later call. Recognizes that correct output alone cannot establish a successful read.
3. Attributes the effect of a changed tool offer narrowly. Describes a fairer comparison of models, including earlier context, actual tools and variation across trials.
4. Updates the diagnosis with the changed evidence. Proposes a check on the intended copy or version and actual result before accepting a quote, distinguishing enforced checks from a request in words.

## Independent grading

*Grade the ordered transcript against the four reserved expectations at its end. Check them against the reserved questions, the first reading text and the revised chapter. Cite the reader’s actual words per verdict. Distinguish unaided answers, follow-up and revision, prior knowledge, misses or weak tests. Return a pass count and ACCEPT, REVISE or BLOCKED in up to 190 words.*

> **ACCEPT · 4/4 across the whole exchange.** The four criteria match the reserved expectations.
>
> 1. **Pass, follow-up.** The unaided account omitted suppliers. From memory, “GitHub supplied Copilot CLI, the harness running on our computer.” The reader named Microsoft, MAI Code 2 and Azure AI Foundry, and knew the timeline couldn’t reveal “which physical server answered.”
> 2. **Pass.** Unaided, the harness “offers tools, checks permission, runs the reader and sends back the result.” “Project instructions might already have supplied the text.” Follow-up made the “second prediction” explicit. Denied permission went untested.
> 3. **Pass.** “Removing the reader closed one route.” The reader identified inherited context, proposed “repeated comparisons in fresh sessions” and would “Check which tools each model actually gets.”
> 4. **Pass.** The reader revised all three diagnoses and required the publisher to “withhold any quote unless it matches a successful read of that source.” Originally, “I couldn’t see what links them.” After revised page 8, “The agent supplies a read number with the quote.”
>
> The same reader’s focused retest closely mirrored the example. Prior knowledge was unmeasured.

One model reader and a separate model grader. These results establish neither human comprehension nor a gain over another writing process.
