# The Way We Build

We’re building an illustrated field guide to data and analytics engineering with AI agents.

The book and reading website are the product; the surrounding engineering guidance, reusable skills and tooling form the shared workshop. This repository is also where we test the way of working the guides teach. We give an agent a work order, review what a reader can learn from the finished guide, and use that feedback to improve the instructions and examples for the next one.

**The worker.** Understand models, reasoning, context, memory, tools and agents. No data or Fabric background is needed.

**The work.** Follow data from a business question through storage, processing, architecture, semantics and consumption.

**The workshop.** Equip the engineering environment with repositories, work orders, instructions, tools, skills, permissions and safeguards.

**The factory.** Coordinate repeatable discovery, planning, execution and optimization. Improve the process with evidence and feedback; people remain accountable for outcomes.

Each illustrated guide answers a useful question and makes its connected ideas intuitive. Read the story in order or return to an individual guide when you need it. The same collection supports a book, presentations and reference.

## How we build — bird by bird

Solve the problem in front of us. Know the direction, but start with the simplest safe approach that can deliver the outcome. Be curious: give the worker real work, inspect what it produces, and learn where it succeeds or struggles before adding another instruction, skill, tool or layer of orchestration.

**Complexity must earn its place.** Test changes against the same acceptance criteria across representative runs. Keep what improves the result, revise or remove what does not, and preserve necessary safeguards. Different execution paths can be valid; what matters is the quality of the outcome. Then solve the next problem.

## Read the book

- [I · The Worker](book/01-the-worker/README.md) — Who is doing the work?
- [II · The Work](book/02-the-work/README.md) — What are we building?
- [III · The Workshop](book/03-the-workshop/README.md) — How do we equip the worker to succeed?
- [IV · The Factory](book/04-the-factory/README.md) — How do we make good work repeatable at scale?

Follow a part to its ordered topics, then directly to the individual illustrated guides. Directory order, the numbered topic indexes and production order agree. Each guide retains a stable work-tracking ID separately from its numbered folder. An outline is planned coverage, not a completed illustrated guide.

## Work on the book

The [reading website](site/README.md) publishes reviewed guides from this collection to GitHub Pages. Its layout, local preview and publication setup live in `site/`; the book folders remain the content source.

The product is an [illustrated guide](docs/editorial-guide.md#guiding-intent) that delivers a satisfying insight. Related concepts can share one guide; definitions do not automatically become separate pages. Find it through the book index or its stable ID.

| Location | Owns |
| --- | --- |
| [Book](book/) | Four parts, ordered topics, numbered guide folders, research, illustrations and shared practice. |
| [Copilot instructions](.github/copilot-instructions.md) | Agent entry point, repository-wide operating rules and contribution process. |
| [Editorial standards](docs/editorial-guide.md) and [visual standards](docs/visual-guide.md) | What good looks like, including guide completion. |
| [Skills](.github/skills/) | Procedures for particular kinds of work. |
| [Templates](docs/templates/) | Guide, research note and topic index formats. |
| [Design language](design/) | Shared artwork, meanings, references and template. [Figma workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH). |
| [Scripts](scripts/) | Deterministic checks and guide lookup. |
| [GitHub issues](https://github.com/databiker/the-way-we-build/issues) | Work orders and their desired outcomes. |

Open a numbered guide folder to read its `README.md` on GitHub. The guide, `research.md`, finished illustration and any supporting images linked for readers sit at the top level. Put any guide-specific files needed to rebuild the image in `source/`. Create that folder only when there are separate inputs. For an example, open [What is a token?](book/01-the-worker/01-models-and-reasoning/04-what-is-a-token/). Topic indexes list these guides in reading order. Shared practice stays with the topic. Reusable artwork lives in [design/](design/).

### Find and validate

- `python3 scripts/book.py --list` — list the collection and guide statuses in reading order.
- `python3 scripts/book.py --status` — summarize production progress by part.
- `python3 scripts/book.py --next` — find the first unfinished guide in reading order; apply the [work selection rule](.github/skills/draft-guide/SKILL.md#select-the-next-guide) before starting.
- `python3 scripts/book.py --scope book/01-the-worker/02-context-and-memory/README.md` — resolve an indexed topic or part into ordered guide IDs, paths and statuses (JSON).
- `python3 scripts/book.py --guide 02.09` — read one canonical guide by its stable work-tracking ID (even after it moves).
- `python3 scripts/book.py --check` — validate structure, reading order, guide IDs, links and required artwork for illustrated or reviewed guides. CI runs the same check; it does not establish visual, editorial or technical correctness.

### Choose the procedure

| Work | Skill |
| --- | --- |
| Develop one illustrated guide | [Draft a guide](.github/skills/draft-guide/SKILL.md) |
| Run a batch, topic or part parent work order in ChatGPT | [Run a guide batch](.github/skills/run-guide-batch/SKILL.md) |
| Plan or reshape editorial coverage and progression | [Draft a topic](.github/skills/draft-topic/SKILL.md) |
| Critique a topic, part or collection for payoff, repetition and guide boundaries | [Editorial outer loop](.github/skills/draft-topic/SKILL.md#editorial-outer-loop) |
| Verify technical foundations | [Research a guide](.github/skills/research-guide/SKILL.md) |
| Create artwork | [Design an illustration](.github/skills/design-illustration/SKILL.md) |
| Preserve original image bytes | [Transfer an image asset](.github/skills/transfer-image-asset/SKILL.md) |
| Review a deliverable | [Review a publication](.github/skills/review-publication/SKILL.md) |
| Adapt a guide or topic for a live session | [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) |

To produce a topic or part, execute its parent GitHub issue (for example, [#184 — Complete Context and Memory](https://github.com/databiker/the-way-we-build/issues/184)). The issue names the outcome and indexed scope; the batch controller resolves existing guide work orders, coordinates one PR per guide and holds them for human approval. The canonical indexes still own reading order and guide status. See the [parent-work-order procedure](.github/skills/run-guide-batch/SKILL.md#parent-work-orders).

Follow the [contribution instructions](.github/copilot-instructions.md) for repository changes.
