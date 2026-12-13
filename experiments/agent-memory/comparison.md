# Why the first comparison diverged

**Question** — “Teach me about agent memory.”  
**Audience** — A curious operator learning to build AI systems, no computer science degree assumed.

## Where the difference first appeared

The original [four-skill map](evidence/A-map.md) assigned a recurring situation before anyone had gathered evidence. Both research briefs followed it. One traced the mechanics of saving a preference and the other examined when to trust it. The [first draft](https://github.com/databiker/the-way-we-build/blob/588e157e70a31210339ccac24d12662e7c8af969/experiments/agent-memory/A.md) and [revised A](A.md) stayed close to that decision. That made the mechanics unusually concrete but left other purposes peripheral.

The [twelve-skill map](evidence/B-map.md) distinguished continuing work from reusing past experience. One researcher investigated mechanically different systems and the other investigated outcomes. The [first draft](https://github.com/databiker/the-way-we-build/blob/588e157e70a31210339ccac24d12662e7c8af969/experiments/agent-memory/B.md) already covered progress, events and generalizations, and reusable procedures. [Revised B](B.md) clarified how to verify memory and how to retry an action. Review sharpened an existing distinction.

The older [discovery instructions](https://github.com/databiker/the-way-we-build/blob/b4395d3b136d16ab827fb745b86710d36eef62a0/.github/skills/discovery/SKILL.md) asked for alternative interpretations and left the story undecided. [Synthesis](https://github.com/databiker/the-way-we-build/blob/b4395d3b136d16ab827fb745b86710d36eef62a0/.github/skills/synthesis/SKILL.md) tested the explanation outside its first example. [The original four-skill workflow](https://github.com/databiker/the-way-we-build/blob/e014ad6b3f75c3a82b05154658e0eb6ec02be7af/factories/create-guide.md) asked for complementary research but allowed a map to choose the narrative. Its general instruction to use brief examples did not undo that early choice.

This is a trace of where scope diverged. The drafts also differed in researchers, sources and writers. The comparison does not isolate the effect of any one sentence or of skill count.

## Experiment C

[Updated instructions](https://github.com/databiker/the-way-we-build/blob/33b63f551c7649a1744ffe59e0086c5807254b3b/factories/create-guide.md) keep four skills. Exploration now considers different readings of a broad question and separates purpose from mechanism. Research assignments precede storytelling. The writer checks whether the explanation holds outside the main example. Assessment now asks a separate question spanning uses. The illustration skill did not change.

The coordinator reviewed A and B. New sessions received no inherited chat. The mapper saw the question, audience and generic instructions only. Each of two researchers received the new map and the research handoff, independently searched the public web, and wrote a separate report. The writer received the question, audience, revised generic writing rules, new map and two reports. No old drafts, source lists, example choices, outlines or private questions were provided to production. Sessions shared a filesystem and were instructed which files to read. This is context isolation, not a filesystem sandbox.

The assessor set the test independently in advance. A blind grader accepted the strong control and rejected the incomplete control. Key SHA-256 `7f650b1099faf6108eb7531df2f8de506ed11c6ad22175b8d8e7b7ba59223184`. Future comparisons should reserve a new question.

## What C produced

The [new map](evidence/C-map.md) identified two independent questions. [Task continuity](evidence/C-continuity.md) investigated what survives compression and restart. [Learning across tasks](evidence/C-transfer.md) investigated what transfers and when it hurts. These findings used different mechanisms and evidence. The [first draft](https://github.com/databiker/the-way-we-build/blob/e90e66ac272d236c88cf9c9f073c38278680f8d6/experiments/agent-memory/C.md) already distinguished both. The source reviewer asked for clarity about comparison conditions and verification of a changed priority scale. The curious learner wanted to know what could be tested from a chat and who decides what stays. The revised reader could explain both, with uncertainty about troubleshooting inconsistent results. The author independently used a short-report example similar to B during revision.

## Fresh comparison

A separate reviewer saw only the frozen texts under neutral names, with B first, C second and A third. They preferred [C](C.md) for the broad request, citing the links between what the model sees, what survives, and how a system might use experience elsewhere. They found the transfer statistics dense. They preferred B for practical design choices and A for its continuous walkthrough.

New AI readers gave unaided accounts before receiving this question.

> A travel assistant learns that Sam prefers trains. It also needs to resume a half-finished booking after a restart. What should it remember for each purpose, when should it use that information, and when should it stop using it? Later, Sam says, ‘Fly this time.’ What should the assistant do for this trip and the next one, and why?

All three readers met all four criteria. Each identified a reusable preference, specific progress to resume, when to retire that progress, and the limits of a one-time exception. A’s reader described both restart and retirement as inferences. B and C readers pointed to explicit coverage of progress and identified extrapolations about ending work. No claim that an AI reader lacked prior knowledge is independently verifiable. The test checks one contrast, not the full breadth of the field.

### Reader of A

**My answer**

I'd save “prefers trains” in Sam's profile and use it when suggesting travel for Sam, even in a new chat. I'd keep using it until Sam changes it or asks me to forget it.

I'd separately save where Sam left off in this booking, including the trip details already chosen and what still needs doing. After a restart, I'd use that information when Sam resumes this particular booking. Once Sam finishes or cancels it, I'd stop treating it as unfinished and keep its choices out of future bookings.

“Fly this time” means I'd look for flights for this trip and save that choice with the booking so it survives another restart. I'd suggest trains again next trip because “this time” limits the change to one trip.

**What the reading taught me**

The scheduler saves a default that survives a restart and looks it up for the right account when scheduling. It attaches “tomorrow afternoon only” to one meeting while keeping mornings as the default. The deletion test checks that old conversations don't bring a forgotten preference back.

**What I inferred**

The reading didn't cover restarting bookings. I applied the idea of keeping a meeting exception separate from a default to saving an unfinished trip, including which details to keep and when to stop using them. I used no outside sources.


### Reader of B

I’d save “Sam generally prefers trains” with Sam’s travel preferences. Use it when comparing routes for Sam if the trip instructions leave the choice open. Skip it for an exception and replace or remove it if Sam changes or withdraws the preference.

For the unfinished booking, save a checkpoint somewhere that survives a restart. It should identify the trip, the steps already completed and the next step. On restart, check the current booking record before continuing. If a purchase might already have gone through, verify it before trying again. Stop using the checkpoint to resume work once the trip is booked or the job is canceled.

“Fly this time” means choose a flight for this trip and update the unfinished plan so a restart won’t bring back the train choice. If a ticket was already issued, check with Sam before replacing it. Next trip, go back to favoring trains. “This time” limits the change to one trip.

**What the reading taught me**

The weekly report example treats a request for a longer report this week as a one-time exception. The checkpoint example saves progress and the next step, and the duplicate invoice shows why restarting can repeat a real action. The shipping example checks the current order before acting.

**What I inferred**

I applied those examples to travel. Updating the trip plan, retiring a canceled job’s checkpoint and asking Sam before replacing an issued ticket are my judgments. I used no outside sources.


### Reader of C

I’d keep “Sam usually prefers trains” with Sam’s profile and bring it up when choosing transport for Sam. Keep using it across trips until Sam changes or withdraws it. “Fly this time” means choose a flight for this trip and go back to suggesting trains next trip. It changes one decision, so there’s no reason to rewrite the default.

For the unfinished booking, save the trip details, decisions still in force, steps already completed and what’s left to do somewhere that survives a restart. Include the flight exception if this is the trip Sam meant. When resuming that booking, check what’s actually booked before continuing. Stop using the record as unfinished work once the booking is complete or abandoned. Don’t carry its flight choice into another trip.

**Support from the reading**

The report example distinguishes “this time” from “from now on.” The Pi example shows how a restart can bring back a summary that lost an exception, and how an old test result can be out of date. The section on unfinished work says to keep the decisions that still stand and what remains to be done.

**Extrapolation**

I applied those examples to a booking, including checking its current status and treating completion or abandonment as the end of the task. I used no outside sources.


## Decision

Keep the four-skill revision on the experiment branch. The evidence supports checking scope before the writer chooses a story. This is one subject, one run per workflow, one reviewer comparison and AI readers. C is longer and the updates were bundled. No demonstrated general advantage, human learning benefit, or cost saving. Repeat on an unfamiliar subject with a fresh test and a length-matched comparison before promotion. If removing the longest example leaves only a tutorial, the proposed fix has failed.
