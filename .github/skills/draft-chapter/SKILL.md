---
name: draft-chapter
description: Draft or revise a chapter, lesson, or chapter brief for The Way We Build. Use for book prose, lesson sequencing, transitions, and self-guided exercises.
---

# Draft a chapter

1. Locate the chapter in the [story map](../../../STORY.md). From the repo root, run `python3 scripts/chapter_outline.py 1` with the requested chapter number, or read its rows in [lessons.tsv](../../../lessons.tsv). Read the existing manuscript and the adjacent ending or opening if available.
2. Use the four questions in the [editorial guide](../../../docs/editorial-guide.md) to bound the passage. For a brief, return the brief. For prose, write directly for the learner. Carry a question or an observation from one idea to the next.
3. Give the reader something they can do unaided. Supply the inputs, the prompt or action, and what to look for. If two runs are compared, identify what stays fixed and what changes. Confirm product-specific claims as needed.
4. Edit the existing chapter, or start a requested new one at `chapters/NN-short-title.md`. Preserve existing lesson identifiers. Treat the inventory as a starting point and check companion materials for references affected by a revision.

Read the result as someone who missed the live session. Could they follow the example and tell whether the exercise worked? Mention any technical step you could not verify.

**Example.** Lesson 01.03 can use the sticky-door puzzle to compare reasoning effort. Use the same puzzle and model for the two runs. A reader can judge whether either answer proposes a way to test its explanation.
