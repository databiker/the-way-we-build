# The Way We Build

This repository is the shared workshop for an illustrated book and companion live sessions about coding agents and Microsoft Fabric.

## Find the right source

- Start at the [book index](../README.md#read-the-book), then open the target chapter's `README.md` for the overview, outcome and ordered section links.
- Follow the relevant section link in that overview. Section files own lesson text, stable IDs, examples and exercises; develop outlines into prose in place.
- `sessions/` owns facilitation, pacing and demonstrations, not a second manuscript. Reference canonical lesson IDs and section paths.
- [Editorial guide](../docs/editorial-guide.md) governs teaching and voice. [Visual guide](../docs/visual-guide.md) governs illustration and layout.

## Choose the authoring skill

- [Draft a chapter](skills/draft-chapter/SKILL.md): create or reorganize a chapter, its overview and section plan.
- [Research a section](skills/research-section/SKILL.md): ground the story and technical claims in authoritative evidence before substantive writing.
- [Draft a section](skills/draft-section/SKILL.md): create, develop or revise an individual section's narrative and exercises.
- [Adapt a live session](skills/adapt-live-session/SKILL.md): teach existing book content in a facilitated format.
- [Design an illustration](skills/design-illustration/SKILL.md): visualize a specific teaching idea.
- [Review a publication](skills/review-publication/SKILL.md): check learner readiness, accuracy and fidelity.

## Work in this repository

- Discover existing content before creating anything. Read the relevant section and nearby passages, not the entire book.
- Follow the chapter and section templates linked by the authoring skills. Use Chapter 1's scene-led outline as the voice reference. Keep navigation separate from teaching content.
- Preserve stable lesson IDs, prerequisites and source evidence. Update affected links when moving content. Do not create parallel outlines, inventories or manuscripts.
- Use the research skill for new substantive explanations or uncertain claims; reuse verified evidence already in the section. The analogy helps the learner but is not evidence. Verify changeable technical claims with primary sources. Distinguish proposed exercises from observed results. Inspect actual rendered visual deliverables.
- Run `python3 scripts/chapter_outline.py --check` after changing chapter structure or links. Review narrative quality separately. Report what was actually checked.
