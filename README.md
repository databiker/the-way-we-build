# The Way We Build

An illustrated book and companion live workshops about engineering with coding agents and Microsoft Fabric.

The reader begins with a small local assignment and follows a business question about customer churn from its source data to a trustworthy analytical experience. The later chapters turn that individual journey into a shared engineering workshop and repeatable factories for discovery, planning, execution and codebase optimization.

## Read the book

The chapter files are the authoritative educational content. Each begins as an outline and matures into manuscript prose in place. Use this index to find the relevant chapter; use the chapter's stable lesson IDs to locate its concepts, examples and exercises.

- [01 · The agent](chapters/01-the-agent.md)
- [02 · The Fabric world](chapters/02-the-fabric-world.md)
- [03 · The first work order and identity](chapters/03-work-orders-and-identity.md)
- [04 · Git and Azure DevOps](chapters/04-git-and-azure-devops.md)
- [05 · Tools, MCP and skills](chapters/05-tools-mcp-and-skills.md)
- [06 · Data engineering building blocks](chapters/06-data-engineering-building-blocks.md)
- [07 · Medallion architecture and products](chapters/07-medallion-architecture-and-products.md)
- [08 · Semantics](chapters/08-semantics.md)
- [09 · AI-ready data and agents](chapters/09-ai-ready-data-and-agents.md)
- [10 · Fabric Apps](chapters/10-fabric-apps.md)
- [11 · The engineering workshop](chapters/11-the-engineering-workshop.md)
- [12 · The engineering factory](chapters/12-the-engineering-factory.md)
- [13 · The discovery factory](chapters/13-the-discovery-factory.md)
- [14 · The planning factory](chapters/14-the-planning-factory.md)
- [15 · The execution factory](chapters/15-the-execution-factory.md)
- [16 · The optimization factory](chapters/16-the-optimization-factory.md)
- [17 · Beyond the migration](chapters/17-beyond-the-migration.md)

## Work on the book

- [Editorial guide](docs/editorial-guide.md) — writing and teaching standards.
- [Visual guide](docs/visual-guide.md) — layout, illustration and publication checks.
- [Figma design workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH) — reusable visual layouts and design assets.
- [Design references](design/references/) — visual examples.
- [Copilot instructions](.github/copilot-instructions.md) — how to find the right source and work in this repository.
- `sessions/` — companion teaching outlines, created when needed; they reference chapter lesson IDs and own only facilitation, pacing and demonstrations.

Run `python3 scripts/chapter_outline.py 1` from the repository root to read Chapter 1, or `python3 scripts/chapter_outline.py --list` to list chapters. The script reads the canonical chapter files directly; it does not maintain a second lesson inventory.

## Recurring authoring work

| Skill | Example request |
| --- | --- |
| [Draft a chapter](.github/skills/draft-chapter/SKILL.md) | Develop the Planning Factory chapter (Chapter 14). |
| [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) | Turn the door-latch lesson into a ten-minute comparison activity. |
| [Design an illustration](.github/skills/design-illustration/SKILL.md) | Brief an illustration of context as desk space. |
| [Review a publication](.github/skills/review-publication/SKILL.md) | Check whether the learner has the prerequisites for this slide. |
