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

**Calibration.** A Week 1 exercise asking a beginner to diagnose a Fabric shortcut assumes ideas taught in later chapters. Point to the chapter where that material enters and suggest an example the beginner already understands.
