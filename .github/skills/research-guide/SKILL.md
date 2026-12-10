---
name: research-guide
description: Discover and verify the technical foundations of a guide or topic of The Way We Build before drafting. Use for authoritative papers, documentation, standards, original engineering posts, talks, demonstrations, source notes and the limits of teaching analogies.
---

# Research a guide

Research builds a rich understanding of how the real system works, why its parts and alternatives matter, and what evidence supports an explanation or engineering practice. Explore before settling the teaching idea; the findings may change it.

## Inputs

A guide or topic, its intended learner outcome, existing content and any supplied questions. Start with the [book index](../../../README.md#read-the-book), topic scope and the target guide file. Inspect linked evidence and neighboring guides as needed. For a topic-wide request, keep findings connected to the stable guide IDs they support.

## Process

1. Explore the reader's question and actual system. Discover important parts, mechanisms, variations, relationships, trade-offs and limits; then identify the claims the reader must be able to trust. Do not limit discovery to verifying a prewritten brief or metaphor.
2. Find the best original evidence for each question. Prefer original research papers and technical reports for empirical or foundational claims; official documentation, specifications and versioned implementation sources for current product behavior; original engineering write-ups, conference talks and demonstrations for practices and design decisions. A credible secondary source can orient the search, but use the original source where possible. Do not require an arbitrary source count or use a paper merely because it is academic.
3. Establish currency. Match the freshness of evidence to the rate at which the claim can change; do not confuse historical authority with current validity or recency with quality.
   - **Foundational:** retain older research where the underlying principle still holds. Check for material changes to the mechanism or assumptions.
   - **Empirical:** actively search for recent primary research using representative current model generations, including replications, contrary results and superseding findings. Record the tested models, tasks and conditions. Use older results as historical evidence, not as proof of current performance.
   - **Operational:** verify product behavior against current official documentation, release notes, specifications or versioned implementation sources. Check applicability to the relevant product version, model, configuration and permissions.
   - Record the verification date and relevant versions for changeable claims. If contemporary evidence is unavailable, narrow the claim to its supported scope or leave it unresolved. Do not impose a fixed age cutoff or repeat research unnecessarily.
4. Open the actual source. Read the relevant passage, methods or results; for a talk, inspect the transcript or relevant segment. Record the title, author or organization, publication date or version when available, stable URL and relevant section, page or timestamp. Search snippets, generated summaries and inaccessible sources are not verified evidence. Respect supplied source boundaries and label additional research.
5. Synthesize the findings, including contrary evidence and important limitations. Distinguish documented behavior, measured findings, an author's experience, local observations and our proposed engineering design. Check that current product claims still apply to the relevant version, configuration and permissions. An empirical finding does not establish universal behavior. A proposed exercise is not a completed experiment.
6. Synthesize findings around the learner's question. Include connected ideas that illuminate the subject, distinguishing useful depth from unrelated detours. Give the creator the mechanism, important contrasts and limits, not a mandated visual treatment. Recommend scope changes separately when the evidence calls for them.

## Output and handoff

Return concise findings grouped by stable guide ID. Update the guide’s `research.md` using the [research note template](../../../docs/templates/research.md). Begin an outline’s note with its open question. As evidence arrives, capture the finding, source, locator, verification date and limits. Link to a shared finding once when several guides use it.

- **Guide NN.NN — claim or question.** Finding: the supported mechanism or result. Evidence: source title, author/organization, date/version, link and precise locator; verification date and applicable versions for changeable claims. Limit: relevant scope, uncertainty or conflicting evidence.
- **Open question — NN.NN.** What remains unverified, why it matters and the next source or experiment needed.

Use exact citations for what the source actually establishes; never fabricate a citation, page, timestamp or result. A link to a source already used by the guide is enough when the citation clearly supports the same claim. Reuse or update existing findings in the linked evidence note rather than create another inventory. Keep the notes short, with paraphrases and precise links rather than copied source material.

Apply the [alignment rule](../../copilot-instructions.md#maintain-alignment) when evidence changes. Record materially affected guide claims or guide scope by guide ID in the linked evidence note, distinguish superseded claims from evidence that has merely aged, and report any required drafting or review follow-up. If the new evidence does not change what we teach, say so. Research alone does not rewrite the guide or mark it reviewed. The [draft-guide skill](../draft-guide/SKILL.md) uses these findings to develop the narrative and place readable citations near its factual claims. Preserve useful evidence and open questions even after they are incorporated into the guide; update superseded findings and remove redundant entries. Research is a living authoring record, not reader-facing guide or slide copy.

Stop when the intended explanation has sufficient evidence or the remaining uncertainties have been explicitly identified. If source access is unavailable, say so and leave the affected claims unresolved. Do not create a global research directory, duplicated narrative, speculative bibliography or lengthy report.
