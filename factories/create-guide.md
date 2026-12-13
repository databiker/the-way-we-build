# Create a guide

Start with the exact request. Use the [blind trial protocol](blind-trial.md) for experiments. Keep the work on the assigned branch. Separate the reader’s artifact from evidence and review notes.

## Understand the subject

For an illustration request, [run the research hook](../docs/decisions/illustration.md#before-research) first. Run [subject exploration](../.github/skills/subject-exploration/SKILL.md) once. For teaching requests reserve independent questions using [assessment](../.github/skills/assessment/SKILL.md) before drafting. Never give the key to the writer. For research alone return the findings here.

## Research handoff

Use a research service that can read and cite sources. Record the route and limits. For a controlled trial use the same access in each arm. If a dedicated provider is unavailable, apply this adaptation of [Anthropic’s research method](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/managed-agents-quickstarts/deep-researcher.md) with available search and page retrieval.

Investigate the assigned question. Read original evidence beyond snippets. Trace a significant claim to the actual experiment, documentation or implementation. Return concise findings with direct links, limits and uncertainty. Surface conflicts with reasons. Audit citations before handoff, and distinguish observed behavior from proposals. Identify anything important the evidence leaves open.

Before drafting a broad introduction, compare the incoming evidence. What different questions did the investigations actually answer? If both only deepen one application, request missing evidence. Keep the map and evidence in the run record, including how they changed scope. In blind trials exclude prior outputs, their outlines, source lists and examples from every production packet.

## Write and test the explanation

Use [teaching](../.github/skills/teaching/SKILL.md) to write the full answer in `subjects/<slug>/README.md`. Freeze the first draft. Use separate source and curious-reader sessions from [assessment](../.github/skills/assessment/SKILL.md). Investigate blockers, revise, and retry. Test the frozen result independently. Record exact inputs, sources, findings, revisions and unresolved questions in the PR.

**Stop here for a teaching request** unless the user explicitly asks for visual production. A text review request always stops here. Deliver the text without creating image prompts or requiring image files.

## Visual production

When requested, follow the [illustration decision](../docs/decisions/illustration.md) and [illustration procedure](../.github/skills/illustration/SKILL.md). Keep sequencing and assessment private. For a direct visual request, the complete reviewed research can serve as the explanation. Run the [export and reading checks](../README.md#create-a-guide), send the exported page and earlier examples to a separate evaluator and record original and export hashes. A trial may end with a rejected candidate.

## Deliver or resume

Run the [illustration checks](../docs/decisions/illustration.md#before-pr-and-merge) for visual delivery. Use the [delivery procedure](../README.md#deliver-the-guide). Keep the work on the requested branch and reuse the associated PR where available. Never publish or merge without explicit permission. Permit two corrective attempts per failed check. Keep evidence of each change and retest. Resume at the earliest affected step. When blocked, return the last verified draft and name the unresolved check.
