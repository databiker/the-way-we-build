# Chapter 2 · Text review

Two fresh model readers each received just the chapter body, without the sources appendix, production record or replay link. Each answered both follow-ups in the same session as their initial reading. A separate grader received the text, ordered responses and reserved expectations. Editorial and technical reviewers worked in separate sessions and rechecked the revision. These are model checks, with no human reading or image review. They cannot establish how the target audience will respond.

## What changed

- **Editorial · REVISE → ACCEPT.** The first text explained how to inspect a request more clearly than how to choose the material. The reviewer compared it with Chapter 1 and the book’s purpose. The revision names the decision before the example. Readers can ask which two versions of the task should produce different answers and which evidence distinguishes them.
- **Technical · REVISE → ACCEPT for text and replay.** The reviewer separately inspected the pinned brief, source and studies and reran the formatter. The omitted span contained the decisive phrase and only part of the sentence. Li and colleagues used input tokens as a cost measure. The revised wording reflects both limits. A final check distinguished a 21-character replacement span from the number of individual letters that changed.
- **Reader check · REVISE and retest.** Round one left the use of chat without request inspection unclear, case selection partly covered and mandatory enforcement untested. The revision adds a paired chat test, sampling from actual work and a concrete approval check. Round two probes these ideas with a different reader and problem. The prompts changed, so differences between responses cannot be attributed to the revision alone.

## Round one

[Original text](https://github.com/databiker/the-way-we-build/blob/2de0ef109786ea15187820d12e2c46b7e2ddd3ed/book/chapters/02-what-the-machine-sees/README.md) · Reader copy SHA-256 `6abae4f3ef5e026e42dda7b9c3c0c932c925b53e94a5226ad7d45a9adc1c0905`

Reserved before drafting. Check whether the reader ties a decision to a call, distinguishes timing from presence, recognizes the limits of client evidence, can justify a capacity change, evaluates representative outcomes and separates influence from enforcement. Check whether the example displaced the mechanism.

Prompts below omit local paths. Reader responses are verbatim.

### First reading

> For a blind reading as specified in the repository's chapter review procedure, read ONLY the supplied reader text in the shared workspace. No other material or research. In your own words, what is this chapter about, and what, if anything, would you do differently after reading it? Mention anything still confusing. Answer as a reader in 100–160 words, in your final response only. Do not change any files.

I came away thinking of each answer as a separate occasion when the application has to put together what the model will need. The example that stuck with me was the file with two opposite instructions. Both copies looked identical by the time they got through the formatter, even though the agent’s records still contained the original words.

If an assistant ignored a rule I’d given it, I’d now try to find the request that produced the first draft and check whether the rule was actually there. I’d also be more careful when summarizing a long conversation to say which changes we approved and which we only discussed.

I’m still unsure how I’d investigate a missing rule in an assistant that doesn’t let me inspect individual requests. Is there a useful test I could run just through the chat?

### Application

> A transcript says a reference was opened. A first recommendation conflicts with it. The reference appears in full in the review that followed. What can you conclude and what would you look at next? Use your existing reading alone, in under 120 words. No tools.

I know the reference was opened and was available during review. I can’t tell whether the relevant passage reached the model before it made the recommendation. The later review can help correct the recommendation, but it tells me little about why the first draft went wrong.

I’d compare what the tool returned with the exact request that produced the first recommendation. If the passage disappeared between those steps, I’d check how the application shortened or summarized the text. If it was present, I’d look for conflicting instructions and test whether changing the passage consistently changes the recommendation.

### Changed fact

> You now have the application’s outgoing request for the first recommendation. It includes the exact passage, and the service accepted the request. A colleague recommends a larger window. What would you do, and how would you decide whether it worked? Under 140 words. No tools.

I’d first ask what problem a larger window would solve. The application sent the passage and the service accepted the request, but I’d still check whether the service trimmed anything. If the full input fit, I’d try making the relevant evidence easier to use by removing unrelated material or moving the passage.

I’d test each change separately on the same set of cases with independently checkable answers. To test window size, I’d keep the model and prepared requests fixed if possible. I’d repeat the comparisons and score the first recommendations separately from the reviewed results. I’d count how often someone had to intervene, how long the work took and what it cost. A bigger window would be worthwhile if it improved accuracy enough to justify the cost.

### Grader findings

The reader identified “the exact request that produced the first recommendation” and allowed for later repair and service-side trimming. The window comparison kept “the model and prepared requests fixed.” Repeated trials and separate scores were present. The response omitted how to choose cases representative of the real workload. Neither scenario required the reader to enforce a condition.

## Round two

[Revised chapter](https://github.com/databiker/the-way-we-build/blob/a9df17103559ed4231a720b2330253fa046d475b/book/chapters/02-what-the-machine-sees/README.md) · Reader copy SHA-256 `55d970559106c155f4445ad0505ade77896b50246cddb0fae9a37cbfd951fad0`

Reserved before the retest. Look for the difference between evidence for one claim and coverage across sources, detection of missing evidence, a separate approval check and representative outcomes.

### First reading

> For a blind reading in the repository's chapter review procedure read ONLY the supplied reader text. No other material or research. In your own words, what is this chapter about, and what, if anything, would you do differently after reading it? Mention anything still confusing. Answer as a reader in 90–120 words. Do not change any files.

This chapter is about figuring out what information a model needs at each decision and checking whether it actually gets there. What stuck with me was that the agent’s records could contain the missing instruction even though the model never received it. Next time an assistant overlooks a rule, I’ll check the request that produced the first draft. If I can only see the chat, I’ll try changing one decisive detail in fresh conversations and see whether the answers follow. I’m still unsure how I’d spot a contradiction elsewhere in a long document if I didn’t already suspect one was there.

### Application

> A published handbook contains one passage on a procedure. A reviewer must answer two questions. What does this passage require? Does any current policy contradict it? What would you supply in each case, and how would you judge the result? Use only your previous reading, under 115 words. No tools.

For the first question, I’d supply the passage and any definitions or exceptions it refers to. I’d check the answer against the wording, especially who must do what and under which conditions.

For the second, I’d give the reviewer access to all applicable current policies, with dates and version labels. I’d check that the reviewer covered the relevant sources and could show where two requirements conflict under the same conditions. If coverage was incomplete, I’d expect the reviewer to say which policies they checked and what remains unresolved.

### Changed fact

> Now you learn that applying any policy change requires recorded approval. The summary says the team discussed approval. The agent is about to publish. What should happen? How would you test the process on real work? Use only your previous reading, under 130 words. No tools.

Pause publication. The summary leaves approval unresolved. The application should check the approval record for this specific change and block publication unless it can verify approval. Give the agent that rule before it drafts the change, too.

I’d compare the current and proposed processes on the same sample of recent work, including rare cases where publishing by mistake would be costly. Establish the right outcome from the approval records in advance. Repeat each comparison with the same model, tools and permissions, varying which process runs first. Check the first proposal separately from the publication decision. Count unauthorized changes that would go through, approved changes wrongly blocked, human corrections, time and cost.

### Grader findings

The reader asked for “the passage and any definitions or exceptions” for interpretation and “all applicable current policies” for the wider claim. They would report incomplete coverage and “block publication unless it can verify approval” for the specific change. They included recent and rare costly cases but left normal workload proportions unspecified.

**Carry forward.** The reader still wondered how to discover a contradiction they did not suspect. Revisit that question in Chapter 6 alongside [how to evaluate retrieval](https://github.com/databiker/the-way-we-build/issues/646). The reader’s account of a possible missing instruction is a hypothetical inference about a model request. The experiment ends at formatting.
