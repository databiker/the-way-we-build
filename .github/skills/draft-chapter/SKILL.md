---
name: draft-chapter
description: Create or reorganize a chapter of The Way We Build, its landing page and ordered section plan. Use for chapter scope, navigation, sequencing and scaffolding; use draft-section to develop individual section prose.
---

# Draft a chapter

1. Start at the [book index](../../../README.md#read-the-book). Open the target chapter's README if it exists, and inspect its section links and the neighboring chapter outcomes. Find existing lessons before proposing new ones.
2. Read the [editorial guide](../../../docs/editorial-guide.md) and [chapter overview template](../../../docs/templates/chapter-overview.md). Establish the learner's starting point, central question and observable outcome. Decide which concepts belong here and what must wait. Use the [research-section skill](../research-section/SKILL.md) for unresolved foundational questions that could change the chapter plan; delegate detailed research to the relevant sections.
3. Group lessons into coherent sections, each with a distinct learner question or action. A section is not necessarily a single lesson or slide. Give each section a short, scannable title and a brief using the chapter template's Purpose, Outcome, and Scope and handoff fields. Describe local teaching intent, not global authoring rules. Use Chapter 1's [overview](../../../chapters/01-the-agent/README.md) as the structural reference.
4. Create or update `chapters/NN-slug/README.md` as the chapter landing page. Link each section heading to its `NN-section-slug/manuscript.md` in reading order. Use the [section template](../../../docs/templates/section.md) and the [draft-section skill](../draft-section/SKILL.md) to scaffold and develop the manuscript. Keep the detailed teaching content and optional research in the section folder, not in the overview.
5. Apply the [alignment rule](../../../README.md#maintain-alignment): compare the revised intent with existing section briefs, manuscripts, research, adjacent chapter transitions and session references. Preserve existing lesson IDs and move content rather than duplicating it. Update affected navigation and artifacts within scope; identify sections requiring separate research or manuscript work. Add the chapter to the root index if it is new. Use unused numbers for new IDs and section folder numbers rather than renumbering existing material unnecessarily.
6. Run `python3 scripts/chapter_outline.py --check`. Read the proposed section order as a learner and identify any missing prerequisite or weak transition. Report the chapter outcome, section plan, changed files and verification results.

**Example.** For the Planning Factory, one section establishes current-state reconciliation, another covers reuse and access, and a third constructs and approves the work graph. The overview links them without repeating their explanations.
