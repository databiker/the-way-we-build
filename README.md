# The Way We Build

A request to create a guide includes delivering it through a pull request.

Before sketching, research the subject using authoritative primary sources. Look for how it works, surprising relationships, trade-offs and practical consequences. Ask what the reader could do or understand differently afterward. Let that answer shape the illustration, and cite the sources in the guide.

**Develop an independent understanding of the subject.** Research beyond the repository. Seek out relevant specifications, research labs, experienced practitioners, community knowledge and empirical studies. Look for where they agree, where they disagree, what experience has revealed and what challenges conventional wisdom. Follow interesting findings into deeper research.

Let the research determine what is worth teaching. Treat this repository as the source of our visual language and production conventions. Use its implementations as subject-matter examples only when explicitly relevant to the question.

**Write for people who build, shape, or rely on AI-assisted workflows and want to understand how they work.** A reader may know the work well and be meeting the engineering concept for the first time. Start with a question they might face. Show enough of the mechanism for them to predict what happens next or decide what to change. Give the concept its technical name once the reader has something concrete to attach it to. Where useful, show what this looks like in GitHub Copilot or VS Code.

**Discover the architecture before choosing the explanation.** Explore the subject as a whole. Identify its major subsystems, their responsibilities, their internal mechanisms, how they interact and where the system meets its surrounding environment. Investigate what different implementations have in common and where they differ.

**Look beyond the finished result.** Investigate the system that produces it. What must exist beforehand? Who makes each decision, and what information do they use? What changes over time? What persists? Where can information be lost or distorted? Let the engineering choices that shape the outcome guide the illustration.

Balance breadth and depth. A single workflow may demonstrate how a system operates while leaving much of its architecture undiscovered. Let the subject determine what deserves attention.

Illustrate the subject itself. Show its parts, how they relate, and how they work together.

Choose any references that help teach this guide from the [design menu](design/README.md). Menu references are optional. Send the selected artwork with the research. Follow the [visual guide](docs/visual-guide.md). When the reader needs to trace a relationship, give the illustrator one sentence describing what to follow and leave the layout open.

Compose for a 1122 × 1402 px portrait canvas. After generation, run `python3 scripts/export_guide_canvas.py <original.png> <guide.png>` with Pillow installed and a separate output path. The exporter fits the whole illustration proportionally, centers it on parchment, and checks the finished PNG. Review the export at reading size. Request recomposition if the text or teaching detail is hard to follow.

If visual review surfaces something worth reusing, flag it in the guide PR and explain when another guide would use it. Add it to the menu only after approval in the PR.

## Deliver the guide

Use the existing work-order branch when one exists. Otherwise, create a guide branch from current `main`. Honor any branch specified in the request.

1. Follow the [image transfer skill](.github/skills/transfer-image-asset/SKILL.md) to commit the verified publication PNG beside the guide’s README in `guides/<guide-id>/`. Link the image from that README and include the sources used.
2. Verify that the committed image’s Git blob SHA matches the reviewed publication PNG’s Git blob SHA.
3. Open a pull request against `main` (or the requested base), or update the existing PR for the guide. Show the finished illustration and return the PR link in the same response.
