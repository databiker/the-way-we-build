# The Way We Build

An illustrated book and a companion series of live workshops about engineering with coding agents and Microsoft Fabric. The learner begins with a small local exercise, then follows customer data from its source to an answer about churn.

## Start here

- [STORY.md](STORY.md) maps the learner’s journey across 12 chapters and shows how to brief a lesson for the book and the live session.
- [lessons.tsv](lessons.tsv) preserves the initial draft of all 62 lessons. Each row contains the chapter number, title, teaching point, definition, story example, practical check, and takeaway, in that order. The file has no header row.
- The [Figma design workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH) holds the lesson and handbook layouts.

The [Chapter 1 section outline](chapters/01-the-agent.md) breaks *The agent* into four sections, drawing on all nine seed lessons. It ends with the learner adding a test in GitHub Copilot and comparing two runs of the same local task.

## Working on the book

Read the [editorial guide](docs/editorial-guide.md) before drafting a chapter. The [visual guide](docs/visual-guide.md) shows how the original illustrations work in a slide, a book page, and a diagram. To see just the seed material for one chapter, run `python3 scripts/chapter_outline.py 1` from the repo root. The utility uses the Python standard library.

New manuscripts live in `chapters/NN-short-title.md`. Companion teaching outlines live in `sessions/NN-short-title.md` and reference the lessons they cover. A session may draw from several chapters. The first writer creates the file for the work at hand.

## Working with Copilot

[Repository instructions](.github/copilot-instructions.md) orient Copilot in this project. The following skills cover recurring tasks. Try the example requests in VS Code’s Copilot agent mode with this repository open.

| Skill | Example request |
| --- | --- |
| [Draft a chapter](.github/skills/draft-chapter/SKILL.md) | “Draft the opening of Chapter 1 for a reader who has never opened VS Code. End where choosing a model becomes a natural question.” |
| [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) | “Turn the door-latch lesson into a ten-minute activity. Give me the facilitator prompt and time for the group to compare answers.” |
| [Design an illustration](.github/skills/design-illustration/SKILL.md) | “Brief an illustration of context as desk space. Show what changes when the desk gets larger.” |
| [Review a publication](.github/skills/review-publication/SKILL.md) | “Review this Week 1 slide: ‘Use High to guarantee a correct answer. Now configure a workspace identity.’ Where would a first-time reader get stuck?” |
