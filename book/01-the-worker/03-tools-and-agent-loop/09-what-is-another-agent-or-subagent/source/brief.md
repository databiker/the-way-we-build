# Illustration brief · 01.31

Work order [#80](https://github.com/databiker/the-way-we-build/issues/80), parent [#196](https://github.com/databiker/the-way-we-build/issues/196). Stable guide resolved with `python3 scripts/book.py --guide 01.31`. Production record dated 2026-12-08, pre-review. Current publication stage belongs to the guide README.

## Reader and answer

The reader knows a model sees context, a runtime executes tools, and autonomy has boundaries. A subagent is another agent run given part of the work; in this illustrated pattern it investigates in its own model context, chooses tool calls and returns evidence to the main agent. The main agent keeps the overall assignment and checks the return. A plain file-reading tool returns contents; delegated investigation adds another model-directed loop. Delegation may itself be a tool call. State, timing and access depend on the runtime.

## Teaching choice

Two visibly bounded parchment work areas show main-agent and subagent model contexts. Arrows carry a bounded question out and a compact finding back. Inside the second context, a small read/inspect loop shows the extra decision-making. A lower comparison contrasts one file read with investigating which document answers a question. The content is a constructed document search about bringing a library card, not an executed run. No analytics prerequisite. Next topic handles giving an agent a useful assignment; no orchestration implementation here.

## Original references

Opened all three actual originals before composition, bytes identical to commit `3976dc261979d320a66e569eddbff72b856e1c18`:

| Oracle | Git blob | Role |
| --- | --- | --- |
| `design/references/reasoning-effort-slide.webp` | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` | Master visual identity, supplied to generation |
| `design/references/parquet-slide.png` | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` | Technical comparison and legibility, supplied to generation |
| `design/references/data-lake-slide.webp` | `00731137b50f0be68e1a4383d9bcbe93923b9c49` | Scenic oracle inspected; not needed in generation |

## Generation prompt

Use case: scientific-educational. Generate a complete landscape instructional storybook page, preserving the supplied master original's warm restrained parchment, dark serif title, ink-blue copy, hand-painted worn paper, owl/books/lantern at upper right, edge ivy, lower-left desk and distant lower-right landscape, with a takeaway scroll. Use the second original's clear central explanatory organization and readable labels. Central teaching artwork must itself be richly illustrated paper objects, not flat app UI or screenshots. No product logos.

Title: “What Is a Subagent?” Subtitle: “Another agent investigates a bounded task and returns a result.” Main central composition: two spacious parchment work areas, left “Main agent” with “Overall task” and “Check the returned evidence”, right “Subagent” with “Own model context” and three small illustrated papers “Choose a step”, “Read a file”, “Inspect result” joined as a clear cycle. The main agent also has a label “Own model context”. Two separate, unmistakably directed arrows between the areas: top left-to-right “Task + boundaries”; bottom right-to-left “Finding + source + unknowns”. An assignment slip associated with outgoing arrow reads “Find what to bring. Read only.” A return slip associated with returning arrow reads “Bring a library card. rules.txt, line 2”. Keep slips clear of arrows and labels. Below the contexts, two compact illustrated comparison cards: “File tool” / “Returns one file’s contents” with a single sheet; “Subagent” / “Chooses steps to investigate” with a few files and a magnifying glass. Footer above scroll: “Context sharing and permissions depend on the runtime.” Scroll: “Delegate a bounded task. Check the evidence that comes back.” Use ample space, large readable type, simple connectors; avoid excess small text. All example file text is constructed. No portrayal of separate context as enforced file isolation.

## Production and transfer

Built-in image generation from the actual master and Parquet originals, then one targeted generation edit swapping the lower cycle labels so existing arrows follow Choose → Read → Inspect → Choose. Original flattened artwork; no editable layer claim. Author inspection findings belong in the PR conversation, outside this neutral brief. Independent review remains the controller's responsibility.

Pre-staging transfer checkpoint, 2026-12-08: source `/workspace/scratch/e0cbb239f483/generated_images/exec-93d8e966-b271-454b-9a94-10648965b89f.png`; original PNG 1672×941, 2,551,238 bytes; Git blob `581c54822348e570574568047fdddaaaa1fb6713`; SHA256 `50226a91bbf0d73c7a4b4ae3334c9e5903f404f570481734dab4f93b5ad32260`; destination `book/01-the-worker/03-tools-and-agent-loop/09-what-is-another-agent-or-subagent/01.31-subagent-delegation.png`; branch `work-order-80-subagents`. Source and local destination bytes matched before staging. No Drive bridge or temporary Drive file used. Durable checkpoint also posted to work order #80 before Git staging. Exact-commit verification follows publication.
