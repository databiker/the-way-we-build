# The Way We Build

An illustrated book and companion live workshops about engineering with coding agents and Microsoft Fabric.

The reader begins with a small local assignment and follows a business question about customer churn from its source data to a trustworthy analytical experience. The later chapters turn that individual journey into a shared engineering workshop and repeatable factories for discovery, planning, execution and codebase optimization.

## Read the book

Start at the chapter landing page, read its overview and section briefs in order, and follow the relevant link to the manuscript. Use stable lesson IDs to find a concept, example or exercise.

- [01 · The agent](chapters/01-the-agent/README.md)
- [02 · The Fabric world](chapters/02-the-fabric-world/README.md)
- [03 · The first work order and identity](chapters/03-work-orders-and-identity/README.md)
- [04 · Git and Azure DevOps](chapters/04-git-and-azure-devops/README.md)
- [05 · Tools, MCP and skills](chapters/05-tools-mcp-and-skills/README.md)
- [06 · Data engineering building blocks](chapters/06-data-engineering-building-blocks/README.md)
- [07 · Medallion architecture and products](chapters/07-medallion-architecture-and-products/README.md)
- [08 · Semantics](chapters/08-semantics/README.md)
- [09 · AI-ready data and agents](chapters/09-ai-ready-data-and-agents/README.md)
- [10 · Fabric Apps](chapters/10-fabric-apps/README.md)
- [11 · The engineering workshop](chapters/11-the-engineering-workshop/README.md)
- [12 · The engineering factory](chapters/12-the-engineering-factory/README.md)
- [13 · The discovery factory](chapters/13-the-discovery-factory/README.md)
- [14 · The planning factory](chapters/14-the-planning-factory/README.md)
- [15 · The execution factory](chapters/15-the-execution-factory/README.md)
- [16 · The optimization factory](chapters/16-the-optimization-factory/README.md)
- [17 · Beyond the migration](chapters/17-beyond-the-migration/README.md)

## Work on the book

Start here, then open the relevant chapter README and choose the authoring skill below. Read only the target section, its research if present and the adjacent material needed for the assignment.

| Location | Owns |
| --- | --- |
| Root `README.md` | Book navigation, shared authoring route and links to governing guidance. |
| `chapters/NN-slug/README.md` | Chapter-specific editorial intent: overview, outcome, ordered section briefs and transition. No general authoring rules. |
| `chapters/NN-slug/NN-section-slug/manuscript.md` | Canonical narrative, stable lesson IDs, examples, exercises and reader-facing citations; outline through publication. |
| `chapters/NN-slug/NN-section-slug/research.md` | Optional, living evidence for the same section: findings, currency, limitations and open questions; create only when research exists. |
| `sessions/` | Facilitation, pacing and demonstrations linked to canonical lessons; create when needed. |

Preserve existing lesson IDs and sources. Develop the manuscript in place; refresh research independently. Do not create parallel outlines, section-level READMEs, empty research placeholders or a separate evidence inventory. Use the templates for structure, the guides for editorial and visual standards, and the skills for procedure. Do not copy these rules into chapter READMEs.

- [Editorial guide](docs/editorial-guide.md) — writing and teaching standards.
- [Visual guide](docs/visual-guide.md) — layout, illustration and publication checks.
- [Chapter template](docs/templates/chapter-overview.md) and [section template](docs/templates/section.md) — reusable authoring contracts.
- [Figma design workspace](https://www.figma.com/design/EXFW9KAMeTpotZJ1BU3pIH) — reusable visual layouts and design assets.
- [Design references](design/references/) — visual examples.
- [Copilot instructions](.github/copilot-instructions.md) — how to find the right source and work in this repository.

Run `python3 scripts/chapter_outline.py 1` from the repository root to read Chapter 1, or `python3 scripts/chapter_outline.py --list` to list chapters. Run `python3 scripts/chapter_outline.py --check` to validate chapter and section contracts, navigation, lesson IDs and relative links. Reading a chapter prints its overview and manuscripts, not research. The script follows the canonical Markdown indexes; it does not maintain a second lesson inventory.

### Maintain alignment

When changing an artifact, identify existing artifacts that depend on it. Assess whether the change affects their accuracy, scope, sequencing or consistency. Trace relationships through section briefs, stable lesson IDs and existing references.

Update directly affected artifacts within the assignment's scope. Report necessary follow-up work outside that scope, including the affected artifact and reason. Do not regenerate unaffected material, silently expand the assignment, or create a separate dependency or status inventory.

Material changes to reviewed content require renewed review. Return materially edited reviewed manuscripts to `Draft manuscript` and materially revised reviewed chapter plans to the appropriate draft status; report invalidated reviews of dependent artifacts not edited in this assignment. Use Git for history. Run the structural checker after navigation or file structure changes.

GitHub Actions also runs the existing checker on pushes and pull requests; it checks structure, not editorial or technical correctness.

### Process improvement loop

Evaluate the process at each work-order handoff, separately from judging the deliverable. Reuse the run's evidence and existing PR or work-order handoff; do not create another status or evidence inventory.

1. **Inspect and diagnose.** Identify missing guidance, user interventions, improvisation and unnecessary instruction or repeated work. Cite an observed example and distinguish work-order, repository, tooling and execution causes. Expected external research is not missing repository guidance. Check relevant recent changes to the procedures used for expectations awaiting a fresh run.
2. **Decide.** Record the finding and its evidence under **Limitations and follow-up**, or record **No change needed**. One failure does not automatically justify another instruction; preserve the deliverable's acceptance and review criteria.
3. **Improve proportionately.** Propose the smallest justified fix in the existing instruction, procedure, example or check. Use a separate PR for material process changes and the existing contribution and review safeguards. Report out-of-scope work as follow-up; do not delay a ready deliverable for optional improvements.
4. **Verify through use.** In a process-change PR's **Validation**, name the observable improvement expected from a fresh relevant work order. Mark it untested until that run occurs. In that later run's handoff, link the change and record whether it resolved the problem or added friction; use that evidence to retain, revise or remove it. If no relevant run or sufficient evidence exists, leave the expectation pending rather than claim success.

## Recurring authoring work

| Skill | Example request |
| --- | --- |
| [Draft a chapter](.github/skills/draft-chapter/SKILL.md) | Create or reorganize the Planning Factory chapter overview and section plan. |
| [Research a section](.github/skills/research-section/SKILL.md) | Ground the desk and file drawer analogy in authoritative sources; identify its limits. |
| [Draft a section](.github/skills/draft-section/SKILL.md) | Develop the section on dependency-aware planning into narrative prose. |
| [Adapt a live session](.github/skills/adapt-live-session/SKILL.md) | Turn the door-latch lesson into a ten-minute comparison activity. |
| [Design an illustration](.github/skills/design-illustration/SKILL.md) | Brief an illustration of context as desk space. |
| [Review a publication](.github/skills/review-publication/SKILL.md) | Check whether the learner has the prerequisites for this slide. |
