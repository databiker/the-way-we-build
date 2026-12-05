---
name: draft-chapter
description: Plan, reorganize or develop a whole chapter of The Way We Build. Use for chapter scope, navigation, sequencing, scaffolding and reviewed chapter manuscripts; use draft-section for individual section prose.
---

# Draft a chapter

1. Start at the [book index](../../../README.md#read-the-book). Open the target chapter's README if it exists, and inspect its section links and the neighboring chapter outcomes. Find existing lessons before proposing new ones.
2. Read the [editorial guide](../../../docs/editorial-guide.md) and [chapter overview template](../../../docs/templates/chapter-overview.md). Establish the learner's starting point, central question and observable outcome. Decide which concepts belong here and what must wait. Use the [research-section skill](../research-section/SKILL.md) for unresolved foundational questions that could change the chapter plan; delegate detailed research to the relevant sections.
3. Group lessons into coherent sections, each with a distinct learner question or action. A section is not necessarily a single lesson or slide. Give each section a short, scannable title and a brief using the chapter template's Purpose, Outcome, and Scope and handoff fields. Describe local teaching intent, not global authoring rules. Use Chapter 1's [overview](../../../chapters/01-the-agent/README.md) as the structural reference.
4. Create or update `chapters/NN-slug/README.md` as the chapter landing page. Link each section heading to its `NN-section-slug/manuscript.md` in reading order. Use the [section template](../../../docs/templates/section.md) and the [draft-section skill](../draft-section/SKILL.md) to scaffold and develop the manuscript. Keep the detailed teaching content and optional research in the section folder, not in the overview. For a chapter manuscript assignment, complete the chapter loop below.
5. Apply the [alignment rule](../../../README.md#maintain-alignment): compare the revised intent with existing section briefs, manuscripts, research, adjacent chapter transitions and session references. Preserve existing lesson IDs and move content rather than duplicating it. Update affected navigation and artifacts within scope; report work outside the assignment's scope. Add the chapter to the root index if it is new. Use unused numbers for new IDs and section folder numbers rather than renumbering existing material unnecessarily.
6. Run `python3 scripts/chapter_outline.py --check`. Read the proposed section order as a learner and identify any missing prerequisite or weak transition. Report the chapter outcome, section plan, changed files and verification results.

## Chapter manuscript loop

For a chapter assignment, keep the chapter in one work order and defer section PR handoffs to one chapter PR. Within a [whole-book manuscript assignment](../../../README.md#book-manuscript-loop), return the chapter's artifacts and review disposition to that loop instead of opening a separate chapter PR or work order.

1. **Assess and develop.** Compare the current sections with the chapter's intended outcome and briefs. Develop only sections needing work, in reading order, through the existing [section loop](../draft-section/SKILL.md). Reuse sufficient evidence and applicable reviews.
2. **Integrate.** Read the assembled chapter from the learner's starting point. Check prerequisites, transitions, consistent examples, repetition and whether the exercises demonstrate the chapter outcome. Route section gaps back through the section loop; revise the chapter plan for structural gaps within scope. Apply the alignment rule above; do not weaken the intended outcome to fit the draft. Report gaps in the book's destination, depth or cross-chapter progression for the [book planning and review loop](../../../README.md#book-planning-and-review-loop).
3. **Review and repeat.** Obtain [fresh-context review](../review-publication/SKILL.md#fresh-context-review) of the assembled chapter, focused on progression and integration and reusing applicable section reviews. Route material findings through development or planning, then return the revised chapter for re-evaluation under that procedure. Finish when all required sections are developed and reviewed, the assembled chapter supports its outcome and no material in-scope findings remain; report blockers with readiness unresolved.

Update the chapter status to reflect the assembled manuscript and hand off through the existing [contribution instructions](../../copilot-instructions.md) and [PR template](../../pull_request_template.md), including the review disposition and remaining limitations.

**Example.** For the Planning Factory, one section establishes current-state reconciliation, another covers reuse and access, and a third constructs and approves the work graph. The overview links them without repeating their explanations.
