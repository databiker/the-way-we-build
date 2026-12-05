---
name: draft-section
description: Create, develop or revise a canonical section of The Way We Build, including scene-led lesson outlines, manuscript prose, transitions and learner exercises. Use for one bounded section, not an entire chapter plan.
---

# Draft a section

1. Find the target through the [book index](../../../README.md#read-the-book) and chapter overview. Read the target section brief, its `manuscript.md`, any sibling `research.md`, and immediate neighbors as needed. Confirm the outcome, scope and what has already been taught.
2. Read the [editorial guide](../../../docs/editorial-guide.md) and [section template](../../../docs/templates/section.md). Use [From the file drawer to the desk](../../../chapters/01-the-agent/02-from-the-file-drawer-to-the-desk/manuscript.md) as the narrative-outline reference and [Teach the agent a procedure](../../../chapters/05-tools-mcp-and-skills/02-teach-the-agent-a-procedure/manuscript.md) as a concise later-chapter example.
3. Before developing substantive explanations, inspect existing citations and the sibling `research.md`, if present. Use the [research-section skill](../research-section/SKILL.md) for new claims, missing evidence or uncertain mechanisms; reuse sufficient verified evidence instead of repeating research. Let the evidence shape the story, including the boundaries of its analogies.
4. Start from an actual learner question or scene. Let the need for the technical concept emerge from the story, then explain the real mechanism. Give the learner a practical check with the input, action and observable evidence. End with a useful insight or transition. Do not print an internal five-field lesson checklist as reader-facing prose.
5. Develop `manuscript.md` in place. Preserve its stable lesson headings, existing examples and acceptance criteria. Add new lessons only when justified by the requested outcome. For outline work, keep a concise narrative plan and `Draft outline` status; for reader-facing prose, set `Draft manuscript`. Keep facilitation and art-production details out of finished book prose.
6. Cite supporting evidence near the claims it establishes, using the research findings. Verify current product behavior against primary documentation. Keep unresolved questions explicit in `research.md` and exclude that file from reader-facing outputs. Do not invent training-environment results; identify unrun exercises and unresolved claims. Use the illustration or session skill only when those outputs are requested.
7. If the section is new or its purpose changes, update its section brief in the chapter README and navigation. Do not repeat repository-wide guidance there. Run `python3 scripts/chapter_outline.py --check`. Read the result against the source, adjacent lessons and intended learner outcome. Report what changed and what remains unverified.

**Example.** Ask what width was approved for the refrigerator. Follow the index to the current drawing, compare it with an obsolete revision, and have the reader verify the answer. Introduce context and discoverability through that task rather than starting with abstract definitions.
