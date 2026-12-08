# When should a worker ask instead of guess?

**Guide ID:** 01.18

**Status:** Illustrated draft

![An ambiguous request to fix a $50 report branches into two possible scopes: West only, Ava $20 plus Mia $40, gives $60; all regions also includes Ben's East $30 and gives $90. Checked files contain no approved scope, so the worker asks the owner which result is intended. Separate notes say to inspect an uncertain calculation and state a small reversible assumption about draft layout.](01.18-ask-instead-of-guess.png)

A worker should ask when an unresolved choice would materially change the intended result or action. First check the information already available. If a small choice is cheap to correct and within the request, state the assumption and keep moving. Asking has a cost too: it interrupts the person who could otherwise be doing something else. OpenAI's Model Spec recommends weighing these costs rather than asking about every missing detail. This is guidance for behavior, not a guarantee that a model will notice every ambiguity. [Clarification guidance](https://model-spec.openai.com/2026-10-29.html#ask_clarifying_questions)

The picture begins with “Fix the total.” Ava's West sale is $20, Ben's East sale is $30 and Mia's West sale is $40. The report currently shows $50. That is enough to calculate two reference answers: West sales total $60; all regions total $90. It is not enough to decide which total the report should show. Both are plausible interpretations of the request. These are constructed facts, not a recorded repair.

Look at the folder marked “Files checked.” In this example, the available files contain no approved scope. In a real job, the worker should first look for the report definition, relevant instructions and an existing acceptance example. If an authoritative definition already says “West only,” use it; the person need not answer the same question again. If the definition cannot be accessed, name that missing fact and ask for the definition or access to it. Do not silently turn an inaccessible rule into a new rule.

Three gaps need different responses:

- **A missing fact:** Which report definition applies? Seek it in the available authoritative material. Cite what you find, or identify what remains unavailable.
- **An uncertain diagnosis:** Why does the report show $50? Inspect the calculation and its inputs, then test the explanation. The mismatch alone does not prove a filter error. Asking a person to choose $60 or $90 cannot establish the cause.
- **A decision for the owner:** With no approved scope found, should the report cover West or all regions? The owner is the person accountable for that definition. The worker can explain the alternatives and recommend one, but arithmetic cannot establish the owner's intended goal. [Uncertainty and its causes](https://model-spec.openai.com/2026-10-29.html#express_uncertainty)

The question on the right is useful because it says exactly what is missing: **“West only or all regions?”** Include the consequence: West gives $60; all regions gives $90. That lets the owner settle one material decision without reconstructing the whole investigation. “Can you clarify?” would leave them to discover the ambiguity themselves.

While awaiting that answer, the worker can continue authorized work that is useful under either interpretation, such as inspecting the calculation and preparing both expected row sets. Hold the scope-dependent change. Once the owner answers, record the definition, make the appropriate repair and check the report against the chosen rows and independently calculated total. Neither an answer from the owner nor a plausible diagnosis proves that the repair works.

Now compare the little draft table at the lower right. “I'll use a table for the draft” is an acceptable stated assumption here: it is a presentation choice, easy to change, and it preserves both alternatives. Choosing a business scope, changing source records or publishing a result has different consequences. Merely announcing an assumption does not make those actions authorized. Use the authority already granted, and ask when a consequential choice remains outside it. [Agreed scope of autonomy](https://model-spec.openai.com/2026-10-29.html#act-within-an-agreed-upon-scope-of-autonomy)

For your next ambiguous repair, identify what you can find out, what you still need to test, and what only the accountable person can decide. Ask the smallest question that changes the next action. Keep safe, useful work moving within the agreed scope.

**Find facts. Ask about consequential choices. State small assumptions.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next: What is a context window?](../../02-context-and-memory/01-the-size-of-the-desk/README.md)
