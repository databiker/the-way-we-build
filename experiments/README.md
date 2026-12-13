# Context engineering in the storybook

[Reusable workflow](../.github/skills/create-lesson/SKILL.md) · [Chapter plan and evidence](context-engineering/lesson-plan.md) · [Run configuration](context-engineering/flow.json)

[Design D and the comparison notes](book-design/README.md) · [Illustrated lesson](context-illustration-comparison/illustrated-lesson/README.md) · [Fresh reader response](context-illustration-comparison/illustrated-lesson/lesson-reader.md)

From the repository root run `python3 -m http.server 8000 --bind 127.0.0.1` and open [the combined edition](http://127.0.0.1:8000/experiments/book-design/D/) or [compare all four designs](http://127.0.0.1:8000/experiments/book-design/). The existing Pages build stays unchanged.

D combines A’s cover, B’s chapter spread and C’s reading column. Its text is a snapshot. Keep the [lesson source](context-illustration-comparison/section.md) and the HTML in sync when editing. The reader feedback for A–C does not evaluate D.

## From research to lesson

Start with the [synthesis](knowledge-synthesis/context-engineering/README.md). The [illustration controller](context-illustration-comparison/controller.md) records how the figures were selected and checked.

| Experiment | Original source |
| --- | --- |
| [Research outline](../research/context-engineering/README.md) | [#380 snapshot](https://github.com/databiker/the-way-we-build/tree/90d112ed54e9b134be6a3cd26c6b2bf9fc244077) |
| [Documentation Writer](context-engineering/README.md) | [#382 snapshot](https://github.com/databiker/the-way-we-build/tree/90aa12b1e5c3d9dcc7f2baf4425a4a947f052d22) |
| [Gemini](gemini-deep-research/context-engineering/README.md) | [#383 snapshot](https://github.com/databiker/the-way-we-build/tree/86fd306a84628a9e3766ff938a67ae564dca2d22) |
| [Last30Days](last30days/context-engineering/README.md) | [#384 snapshot](https://github.com/databiker/the-way-we-build/tree/e78df60b0f45c26c240c623f17c0f2cbe70ee215) |
| [DeerFlow](deerflow-deep-research/context-engineering/README.md) | [#385 snapshot](https://github.com/databiker/the-way-we-build/tree/328079da141c14302770e8994bec1238e510ed3f) |
| [Research Atlas](research-atlas/context-engineering/README.md) | [#386 snapshot](https://github.com/databiker/the-way-we-build/tree/6f8b76c072944ba93bf4ca9e937b8b3d338ee0af) |
| [Knowledge synthesis](knowledge-synthesis/context-engineering/README.md) | [#387 snapshot](https://github.com/databiker/the-way-we-build/tree/15b70549e4d751eb86b0464890fcdaa74929a0e2) |
| [Illustrations and book designs](book-design/README.md) | [#388 snapshot](https://github.com/databiker/the-way-we-build/tree/55d8e12009cf22bb9752f81caa4bfba718f5ed48) |

The snapshots retain the experimental skills and their licenses. Gemini and DeerFlow used the same skill directory. This collection keeps both reports without installing either research tool. Documentation Writer and Knowledge Synthesis are included with their licenses.
