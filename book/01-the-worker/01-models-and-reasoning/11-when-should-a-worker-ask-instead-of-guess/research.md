# Research · When should a worker ask instead of guess?

[Guide 01.18](README.md) · [Work order #61](https://github.com/databiker/the-way-we-build/issues/61)

## Evidence

- **Clarification is a tradeoff, not a ritual.** The [OpenAI Model Spec, 2026-10-29, “Consider uncertainty, state assumptions, and ask clarifying questions when appropriate”](https://model-spec.openai.com/2026-10-29.html#ask_clarifying_questions) recommends using available context or trusted sources first, weighing error costs against interruption, and combining questions with preliminary work where feasible. Verified 2026-12-08 in the primary document, section paragraphs before its examples (rendered lines 3847–3864). This is intended behavior, not measured reliability or a universal numeric threshold.
- **Uncertainty has different causes.** [The same specification, “Express uncertainty”](https://model-spec.openai.com/2026-10-29.html#express_uncertainty), opening paragraphs and “Types of uncertainty” (rendered lines 3980–4009), distinguishes information/reasoning limits from ambiguous intent and recommends communicating uncertainty that affects decisions. Verified 2026-12-08. It does not establish that self-reported confidence is calibrated.
- **Use existing authorization.** [The same specification, “Act within an agreed-upon scope of autonomy”](https://model-spec.openai.com/2026-10-29.html#act-within-an-agreed-upon-scope-of-autonomy), opening and scope requirements (rendered lines 532–549), describes autonomy with agreed boundaries. Verified 2026-12-08. Asking again is unnecessary when the existing instruction settles the choice; inspection cannot supply authorization for a new business rule.

## Teaching synthesis and limits

Our engineering recommendation separates three questions: a missing fact can be sought in an authoritative source; an uncertain diagnosis needs observations/tests; a consequential choice between still-valid goals needs the accountable owner's decision. This is a practical distinction, not a formal exhaustive taxonomy. The same gap can move between categories: an approved definition, if found, can settle an apparent choice without a user interruption.

The illustration is a constructed repair request, not a recorded run. Ava West $20, Ben East $30 and Mia West $40 give West $60 and all regions $90. The current report's $50 matches neither; that mismatch does not prove a cause or select a scope. Available files in this example have no approved scope. Asking “West only or all regions?” settles the intended row set; inspection and repair verification must still follow. A draft table layout is a separate low-impact assumption that changes presentation, not values. No live agent, report repair, model comparison or exercise is claimed.

The outline remains in scope. Guide 01.03 distinguishes more thought from missing information; 01.17 decomposes a repair with a supplied West rule. This guide explains the case where the rule is absent, without repeating reasoning-effort configuration, introducing tools/agent orchestration, or inventing customer-churn definitions. Accepted unmerged snapshots consulted read-only: 01.03 at 2c9f10706aa523f577894e2fbc4ef94f7193359b and 01.17 at a1ea3904356cf3d178940cd5a0ec716338793dc4.

## Open questions

No material evidence gap remains for this bounded explanation. The example does not identify the cause of $50 and intentionally leaves the owner's scope decision unresolved. Those are teaching conditions, not missing research or completed tests.
