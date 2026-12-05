---
name: draft-chapter
description: Create or reorganize a chapter of The Way We Build, its landing page and ordered section plan. Use for chapter scope, navigation, sequencing and scaffolding; use draft-section to develop individual section prose.
---

# Draft a chapter

1. Start at the [book index](../../../README.md#read-the-book). Open the target chapter's README if it exists, and inspect its section links and the neighboring chapter outcomes. Find existing lessons before proposing new ones.
2. Read the [editorial guide](../../../docs/editorial-guide.md) and [chapter overview template](../../../docs/templates/chapter-overview.md). Establish the learner's starting point, central question and observable outcome. Decide which concepts belong here and what must wait. Use the [research-section skill](../research-section/SKILL.md) for unresolved foundational questions that could change the chapter plan; delegate detailed research to the relevant sections.
3. Group lessons into coherent sections, each with a distinct learner question or action. A section is not necessarily a single lesson or slide. Give it a short, scannable title and one-sentence purpose. Use Chapter 1's [overview](../../../chapters/01-the-agent/README.md) as the structural reference.
4. Create or update `chapters/NN-slug/README.md` as the chapter landing page. Link every section in reading order. Use the [section template](../../../docs/templates/section.md) for new section files and the [draft-section skill](../draft-section/SKILL.md) to develop their narrative. Keep all lesson content in section files; do not reproduce it in the overview.
5. Preserve existing lesson IDs and move their content instead of duplicating it. Update navigation, adjacent chapter transitions and affected session references. Add the chapter to the root index if it is new. Use unused numbers for new IDs and filenames rather than renumbering existing material unnecessarily.
6. Run `python3 scripts/chapter_outline.py --check`. Read the proposed section order as a learner and identify any missing prerequisite or weak transition. Report the chapter outcome, section plan, changed files and verification results.

**Example.** For the Planning Factory, one section establishes current-state reconciliation, another covers reuse and access, and a third constructs and approves the work graph. The overview links them without repeating their explanations.
