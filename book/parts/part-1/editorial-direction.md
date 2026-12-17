# Part I · Understanding the machine

Working direction for the next manuscript. The [five voice references](../../../design/voice/) preserve the first rewrite. The [reader](../../reader.md) and [review findings](review-findings.md) inform the next one.

## What we want the reader to be able to do

Examine an unfamiliar AI system, account for its behavior, identify a useful change and design a comparison that tells us whether the change was worthwhile.

We can make work more dependable by understanding how each component behaves, deciding where a model's judgment is useful, and checking the work independently. Develop this argument through what the reader can observe. Coding assistants are a useful way into a subject that extends well beyond software development.

## The progression

1. **A machine that predicts.** What does the model contribute? Show generation early. Explain how the machine acquired that capability, then distinguish likelihood, repeatability and correctness. End with the change in responsibility when one successful migration leaves another three hundred.
2. **Understanding context.** Which information reached the model for this decision? Separate availability, access, discovery, selection, delivery, timing and use. Let the missing passage establish why this matters. Close on the question of how tokens become actions.
3. **A machine that can act.** Follow one request through an agent loop. Make feedback and the differences between stopping, submitting and succeeding visible. Introduce the harness through the decisions the application makes.
4. **The workshop.** How much behavior have we shaped before typing anything? Show what the environment controls, how a recurring decision becomes a shared resource and where a simple function can remove a decision entirely. End by asking which change helped and what it cost.
5. **How do we know what works?** Start with the apparent improvement on a retry. Treat settings as possible explanations. Define acceptance, reset the starting conditions, compare configurations and work through a decision with real tradeoffs. Distinguish picking a configuration from identifying which component caused a gain.

## Examples and evidence

A short example explains a mechanism. An experiment isolates an observable difference. An application gives the reader a decision to make. Use whichever the idea needs.

A notebook is a document containing code that can run in sections, alongside explanations and results. A migration might change how the code reads orders and publishes customer balances while preserving the balances themselves. Give the reader enough to understand the stakes. Reserve the scale reveal for the end of Chapter 1. Each return to migration should do new work. Chapter 2 can stand entirely on its own.

Preserve the calm, direct explanations. Let paragraphs vary in length. Use tables for comparisons and illustrations for relationships. Cut habitual intensifiers and sentences announcing the importance of the next sentence. Give each chapter its own shape.

Distinguish observations from explanations, local demonstrations from model trials, and hypothetical costs from measured results. Keep source and reproduction details available without interrupting the prose. Technical review, illustrations and publication follow manuscript review.
