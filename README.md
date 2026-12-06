# The Way We Build

An illustrated guide collection about modern data and analytics engineering in an agentic world, told through four connected parts.

**The worker.** Meet a new engineer. What do they know, what fits on their desk, what can they find in the filing cabinet, and how do tools make them an agent?

**The work.** A business leader asks which customers are leaving. Follow the materials from their source through storage, processing, architecture and business meaning to an experience the leader can trust.

**The workshop.** Equip the shared engineering environment with discoverable knowledge, work orders, instructions, tools, skills, permissions and safeguards so another worker can reliably do the same work.

**The factory.** Coordinate repeatable discovery, planning, execution and optimization through the workshop. Use evidence and feedback to improve the system; people remain accountable for the work and its outcomes.

Each illustrated guide makes one concept intuitive. Read the story in order or return to an individual guide when you need it. The same collection supports a book, presentations and reference.

## Read the book

- [I · The Worker](book/01-the-worker/README.md) — Who is doing the work?
- [II · The Work](book/02-the-work/README.md) — What are we building?
- [III · The Workshop](book/03-the-workshop/README.md) — How do we equip the worker to succeed?
- [IV · The Factory](book/04-the-factory/README.md) — How do we make good work repeatable at scale?

Follow a part to its ordered topics, then directly to the individual illustrated guides. Guide IDs are stable identifiers, not reading-order numbers. An outline is planned coverage, not a completed illustrated guide.

## Work on the book

The product is one [illustrated guide](docs/editorial-guide.md#guiding-intent) per concept, not a chapter manuscript or a lesson plan. Find it through the book index or its stable ID.

| Location | Owns |
| --- | --- |
| [Book](book/) | Four parts, ordered topics, canonical individual guides; topic assets, research and practice. |
| [Copilot instructions](.github/copilot-instructions.md) | Agent entry point, repository-wide operating rules and contribution process. |
| [Editorial standards](docs/editorial-guide.md) and [visual standards](docs/visual-guide.md) | What good looks like, including guide completion. |
| [Skills](.github/skills/) | Procedures for particular kinds of work. |
| [Templates](docs/templates/) | Guide and topic file structure. |
| [Design references](design/references/) | Approved visual examples; [Figma workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH). |
| [Scripts](scripts/) | Deterministic checks and guide lookup. |
| [GitHub issues](https://github.com/databiker/the-way-we-build/issues) | Work orders and their desired outcomes. |

Within `book/NN-part/NN-topic/`, each guide has one `NN.NN-slug.md` file. The topic README links guides in reading order; keep related assets, research and practice in the topic. Put live-session adaptations in `sessions/` when needed, not in a second guide hierarchy.

### Find and validate

- `python3 scripts/book.py --list` — list the collection and guide statuses in reading order.
- `python3 scripts/book.py --status` — summarize production progress by part.
- `python3 scripts/book.py --next` — find the first unfinished guide in reading order; apply the [work selection rule](.github/skills/draft-guide/SKILL.md#select-the-next-guide) before starting.
- `python3 scripts/book.py --guide 02.09` — read one canonical guide.
- `python3 scripts/book.py --check` — validate structure, guide IDs, links and required artwork for illustrated or reviewed guides. CI runs the same check; it does not establish visual, editorial or technical correctness.

### Choose the procedure

| Work | Skill |
| --- | --- |
| Develop one illustrated guide | [Draft a guide](.github/skills/draft-guide/SKILL.md) |
| Plan or develop a topic or the collection | [Draft a topic](.github/skills/draft-topic/SKILL.md) |
| Verify technical foundations | [Research a guide](.github/skills/research-guide/SKILL.md) |
| Create artwork | [Design an illustration](.github/skills/design-illustration/SKILL.md) |
| Preserve original image bytes | [Transfer an image asset](.github/skills/transfer-image-asset/SKILL.md) |
| Review a deliverable | [Review a publication](.github/skills/review-publication/SKILL.md) |
| Adapt a guide or topic for a live session | [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) |

Follow the [contribution instructions](.github/copilot-instructions.md) for repository changes.
