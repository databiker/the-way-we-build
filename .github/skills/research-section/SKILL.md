---
name: research-section
description: Discover and verify the technical foundations of a section or chapter of The Way We Build before drafting. Use for authoritative papers, documentation, standards, original engineering posts, talks, demonstrations, source notes and the limits of teaching analogies.
---

# Research a section

The story is a mental model for the reader, not evidence that a technical claim is true. Research discovers how the real system works, what evidence supports an engineering practice and where the analogy stops working. It may change the proposed explanation.

## Inputs

A chapter or section, its intended learner outcome, the existing narrative outline and any supplied sources or questions. Start with the [book index](../../../README.md#read-the-book), the chapter overview, target section brief and its `manuscript.md`. Inspect the sibling `research.md` if it exists. Read the [editorial guide](../../../docs/editorial-guide.md) and nearby lessons only as needed. For a chapter-wide request, research its sections in reading order or as independent investigations, keeping each finding in the relevant section's `research.md`.

## Process

1. Identify the technical questions and substantive claims that the reader must be able to trust. Separate the scene or analogy from the mechanism it represents. For the desk, for example, investigate context windows, context assembly, retrieval and the treatment of long conversations; do not infer how an agent works from the furniture.
2. Find the best original evidence for each question. Prefer original research papers and technical reports for empirical or foundational claims; official documentation, specifications and versioned implementation sources for current product behavior; original engineering write-ups, conference talks and demonstrations for practices and design decisions. A credible secondary source can orient the search, but use the original source where possible. Do not require an arbitrary source count or use a paper merely because it is academic.
3. Establish currency. Match the freshness of evidence to the rate at which the claim can change; do not confuse historical authority with current validity or recency with quality.
   - **Foundational:** retain older research where the underlying principle still holds. Check for material changes to the mechanism or assumptions.
   - **Empirical:** actively search for recent primary research using representative current model generations, including replications, contrary results and superseding findings. Record the tested models, tasks and conditions. Use older results as historical evidence, not as proof of current performance.
   - **Operational:** verify product behavior against current official documentation, release notes, specifications or versioned implementation sources. Check applicability to the relevant product version, model, configuration and permissions.
   - Record the verification date and relevant versions for changeable claims. If contemporary evidence is unavailable, narrow the claim to its supported scope or leave it unresolved. Do not impose a fixed age cutoff or repeat research unnecessarily.
4. Open the actual source. Read the relevant passage, methods or results; for a talk, inspect the transcript or relevant segment. Record the title, author or organization, publication date or version when available, stable URL and relevant section, page or timestamp. Search snippets, generated summaries and inaccessible sources are not verified evidence. Respect supplied source boundaries and label additional research.
5. Synthesize the findings, including contrary evidence and important limitations. Distinguish documented behavior, measured findings, an author's experience, local observations and our proposed engineering design. Check that current product claims still apply to the relevant version, configuration and permissions. An empirical finding does not establish universal behavior. A proposed exercise is not a completed experiment.
6. Map the verified findings back to the learner's question. State what the analogy explains, where it breaks down and what must be explained literally. Recommend changes to the outline, examples or exercises when the evidence requires them. Do not expand the scope just because a source raises an interesting adjacent topic.

## Output and handoff

Return a concise set of findings grouped by the stable lesson IDs. Create or update the sibling `research.md` within the section folder, headed `# Research · Section title`. Do not create an empty research file. Record the verification date and keep the findings grouped by the manuscript's stable lesson IDs. Use one entry per source-backed claim or closely related group, for example:

- **Lesson NN.NN — claim or question.** Finding: the supported mechanism or result. Evidence: source title, author/organization, date/version, link and precise locator; verification date and applicable versions for changeable claims. Limit: relevant scope, uncertainty or conflicting evidence.
- **Open question — NN.NN.** What remains unverified, why it matters and the next source or experiment needed.

Use exact citations for what the source actually establishes; never fabricate a citation, page, timestamp or result. A link to a source already used by the manuscript is enough when the citation clearly supports the same claim. Reuse or update existing findings in `research.md` rather than create another inventory. Keep the notes short, with paraphrases and precise links rather than copied source material.

Apply the [alignment rule](../../../README.md#maintain-alignment) when evidence changes. Record materially affected manuscript claims or section scope by lesson ID in `research.md`, distinguish superseded claims from evidence that has merely aged, and report any required drafting or review follow-up. If the new evidence does not change what we teach, say so. Research alone does not rewrite the manuscript or mark it reviewed. The [draft-section skill](../draft-section/SKILL.md) uses these findings to develop the narrative and place readable citations near its factual claims. Preserve useful evidence and open questions even after they are incorporated into the manuscript; update superseded findings and remove redundant entries. Research is a living authoring record, not reader-facing manuscript or slide copy.

Stop when the intended explanation has sufficient evidence or the remaining uncertainties have been explicitly identified. If source access is unavailable, say so and leave the affected claims unresolved. Do not create a central research directory, duplicated narrative, speculative bibliography or mandatory research report.

## Example

For [From the file drawer to the desk](../../../chapters/01-the-agent/02-from-the-file-drawer-to-the-desk/manuscript.md), investigate what a model's context contains, how the agent can retrieve project records and how working context changes over a conversation. Find current product documentation and relevant original research where it adds explanatory value. The desk represents limited active context, not model training or the entire repository; the drawer represents discoverable information, not automatic model knowledge. If a source contradicts a part of the story, recommend fixing the story.
