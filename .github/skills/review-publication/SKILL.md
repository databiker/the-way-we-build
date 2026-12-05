---
name: review-publication
description: Review a manuscript, session outline, illustration, or exported PDF or PowerPoint for learner readiness, technical accuracy, visual fidelity, and consistency across formats.
---

# Review a publication

Identify the requested artifact or review scope, audience and related canonical source. For a chapter-wide or book-wide consistency review, start at the [book index](../../../README.md#read-the-book) and follow chapter and section order, checking briefs, manuscripts, research and existing dependent materials. Focus on changed or at-risk content unless a full review is requested. For navigation or structure changes, run `python3 scripts/chapter_outline.py --check`. Apply the [alignment rule](../../../README.md#maintain-alignment) to identify mismatched or stale dependent artifacts. Review what is supplied; make edits when the request includes a fix. Do not mark material reviewed unless the applicable checks have actually been completed.

| When reviewing | What to examine |
| --- | --- |
| Chapter or lesson | Walk through it from the learner’s starting knowledge in the canonical section, its chapter overview, section brief, sibling `research.md` if present, and adjacent lessons (see the [chapter index](../../../README.md#read-the-book)). Flag the first unexplained dependency, weak transition, or exercise whose result the reader cannot check. Check that material technical claims have appropriate evidence, that cited sources support the actual claim, and that analogies do not misrepresent the real mechanism. Before publication, revalidate changeable empirical and operational claims against current evidence; check for superseding research or product changes since verification. Use the [research-section skill](../research-section/SKILL.md) for material gaps, stale evidence or uncertain claims. Distinguish proposed designs from measured or documented findings. |
| Session outline | Compare the example and expected outcome to the manuscript, or to the provisional outline if no manuscript exists. Exclude `research.md` from reader-facing content. Check that the facilitator can run the prompt, demonstration, and discussion in the available time. |
| Illustration or layout | Inspect it at reading or projection size against the [visual guide](../../../docs/visual-guide.md). Check whether the artwork conveys the intended relationship and labels remain readable. |
| PDF or PowerPoint | Open or render the actual file. Check page breaks, clipped labels, and readability. For a digital book, confirm the main text can be selected or extracted. For an editable deck, inspect actual text objects. A screenshot can establish appearance only. |

Lead with findings that would mislead or stop a learner. For each, point to the exact passage, page, slide, or frame, explain the effect, and give the smallest useful correction. State which artifacts or claims you verified and which remain open. If nothing material surfaced, say that.

## Fresh-context manuscript review

For a section or chapter manuscript handoff, follow the writer's self-check with review by a separate agent or session that has not inherited the authoring conversation. Keep it within the same work order. Give the reviewer the goal and scope, exact candidate commit or file snapshot, and access to the repository. Have it reconstruct the requirements and teaching context from the work order, canonical briefs, guides, evidence and surrounding content. Do not supply the writer's rationale, self-review verdict or conversation history; a reviewer persona in the authoring thread does not meet this requirement.

Return findings with exact passages, learner impact and the smallest useful correction. Distinguish material findings from optional polish and out-of-scope follow-up. Record the candidate version, scope, checks performed, unresolved questions and readiness recommendation in the review handoff.

Resolve material findings through research, drafting or affected canonical artifacts within scope. Return material revisions and their surrounding context to the reviewer for re-evaluation; repeat until no material in-scope findings remain or a blocker requires human judgment. The reviewer may use its earlier findings to check closure, without the writer's private conversation. Record the final reviewed version and disposition in the PR or work-order handoff. Do not create a separate review issue or evidence inventory. If fresh-context review is unavailable, report that limitation and leave readiness unresolved rather than substituting self-review. Fresh-context review does not replace human merge approval.

**Calibration.** A Week 1 exercise asking a beginner to diagnose a Fabric shortcut assumes ideas taught in later chapters. Point to the chapter where that material enters and suggest an example the beginner already understands.
