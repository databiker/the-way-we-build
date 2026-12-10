# The Way We Build

We’re building an illustrated field guide to data and analytics engineering with AI agents.

The book and reading website are the product; the surrounding engineering guidance, reusable skills and tooling form the shared workshop. This repository is also where we test the way of working the guides teach. We give an agent a work order, review what a reader can learn from the finished guide, and use that feedback to improve the instructions and examples for the next one.

**The worker.** Understand models, reasoning, context, memory, tools and agents. No data or Fabric background is needed.

**The work.** Follow data from a business question through storage, processing, architecture, semantics and consumption.

**The workshop.** Equip the engineering environment with repositories, work orders, instructions, tools, skills, permissions and safeguards.

**The factory.** Coordinate repeatable discovery, planning, execution and optimization. Improve the process with evidence and feedback; people remain accountable for outcomes.

Each illustrated guide answers a useful question and makes its connected ideas intuitive. Read the story in order or return to an individual guide when you need it. The same collection supports a book, presentations and reference.

## Read the book

- [I · The Worker](book/01-the-worker/README.md) — Who is doing the work?
- [II · The Work](book/02-the-work/README.md) — What are we building?
- [III · The Workshop](book/03-the-workshop/README.md) — How do we equip the worker to succeed?
- [IV · The Factory](book/04-the-factory/README.md) — How do we make good work repeatable at scale?

Follow a part to its ordered topics, then directly to the individual illustrated guides. Directory order, the numbered topic indexes and production order agree. Each guide retains a stable work-tracking ID separately from its numbered folder. An outline is planned coverage, not a completed illustrated guide.

## Work on the book

This branch is an experiment in minimal production guidance. Use a fresh session and a simple question or work order. Read the existing guide and its neighbors as needed; find reliable sources, develop an interesting explanation, and produce the actual finished artwork. No required creative sequence, specialist agent, brief, or batch controller.

- [Book](book/) — content, indexes, research and finished illustrations.
- [Design language](design/) — actual approved visual references and vocabulary.
- [Visual standard](docs/visual-guide.md) — visual identity, not a prescribed composition.
- [Editorial standard](docs/editorial-guide.md) — quality of the outcome.
- [Image transfer](.github/skills/transfer-image-asset/SKILL.md) — preserve original image bytes.
- [Reading website](site/README.md) — existing publication tooling.

Keep the existing stable guide ID, folder, research, reader-facing Markdown and finished illustration. Put rebuild inputs in `source/` only when needed. Do not change the product structure just to run this experiment.

### Find and validate

- `python3 scripts/book.py --guide NN.NN` — find a guide.
- `python3 scripts/book.py --list` — find reading order.
- `python3 scripts/book.py --check` — validate structure and links.

### Choose the procedure

No prescribed production procedure. Use the [image-transfer skill](.github/skills/transfer-image-asset/SKILL.md) when required and follow the [repository instructions](.github/copilot-instructions.md) for safe delivery. Compare the result against the same assignment on main and the simple conversational baseline. Keep the model, tools, reference access and revision budget comparable; record outcomes rather than assuming this branch improves them.
