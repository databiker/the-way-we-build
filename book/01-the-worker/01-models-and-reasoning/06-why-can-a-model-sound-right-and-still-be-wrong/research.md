# Research · Why can a model sound right and still be wrong?

[Guide 01.16](README.md)

Verified 2026-12-08. Scope: plausible factual errors, missing project information and independent checking; no current model ranking or error-rate claim.

## Findings

- **Generation is not verification.** GPT-4 was pretrained to predict next tokens; post-training improved factuality. This establishes the training distinction, not a guarantee about a particular answer. Evidence: OpenAI, [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774v6), March 2023, revised March 2024, abstract. Reuse the inference explanation in [01.13](../03-what-happens-when-a-model-answers/README.md).
- **Fluent falsehoods can survive training.** Statistical learning can produce plausible errors even with idealized correct training data. Scoring an uncertain answer the same as a wrong one can reward guessing. Evidence: Kalai, Nachum, Vempala and Zhang, [Why Language Models Hallucinate](https://arxiv.org/html/2509.04664v1), 2025-09-04, §§1.1–1.2, 3.1 (“Hallucinations are inevitable only for base models”), and 5. Limit: a theoretical account under stated assumptions, not an inevitability theorem for every deployed system or a measured current error rate. Abstention and mitigation remain possible.
- **Missing facts are one cause, not the whole explanation.** Controlled closed-book tests found errors even when models separately answered relevant factual probes correctly. Evidence: Hu et al., [Understanding Why Language Models Hallucinate: Testing Reasoning Against Priors](https://aclanthology.org/2026.findings-emnlp.2092.pdf), EMNLP Findings, October 2026, pp. 44555–44557, introduction and Figure 1. This is behavioral evidence about constraint-sensitive tasks, not observation of an internal reasoning trace or a universal account. It supports keeping the guide's “information can also be misused” limit.

## Teaching example and recommendation

The refresh decision D-07, question and reply are authored synthetic teaching materials, not a captured model run or a real project decision. The approved current record states 04:00 UTC; the unsupported reply asserts 02:00 UTC and invents a rationale. The fact is deliberately absent from the supplied question. A likely time and plausible rationale cannot establish which time this project chose.

Our engineering recommendation: open the relevant authoritative record, confirm status and scope, and compare the exact claim. If unavailable, keep the answer unverified and request the missing record. A generated citation or repeated answer is not independent evidence. This record settles the planned time, not whether a refresh ran.

## Currency and boundaries

A 2026 primary-source search found Hu et al. above; it reinforces avoiding missing knowledge as the sole explanation. Search also surfaced a later Nature version of the Kalai work, but its full text was inaccessible; no claim depends on that version. No benchmark number, model selection recommendation or product-specific behavior is taught. No executable exercise or deployment is claimed. No material evidence gap remains for this bounded concept; independent review remains pending.
