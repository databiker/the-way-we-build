# Illustration brief · 01.30

Work order: [#78](https://github.com/databiker/the-way-we-build/issues/78), under [#196](https://github.com/databiker/the-way-we-build/issues/196). Branch: `work-order-78-agent-stopping`. Base: `eb3ad9838eaa826191beb40d776e67bd6564951b`. Canonical guide resolved with `scripts/book.py --guide 01.30`.

## Teaching decision

- The reader knows that a model proposes actions, a runtime invokes tools, and observations can change a plan.
- New idea: stopping needs an observable reason. Meeting the requested checks, encountering a necessary permission boundary, and exhausting an agreed attempt budget have different meanings.
- Plain answer: the model judges progress from instructions and observations; the runtime can enforce permissions and limits. A final response alone proves neither success nor independent acceptance. Complete, pause for a decision, or stop with an incomplete handoff according to the evidence.
- Picture: three possible runs of one tiny text correction, each with its own observed result and appropriate handoff. These are constructed alternatives, not consecutive stages or an executed session.
- Later: autonomy settings, delegation, product controls and the learner's first agent assignment.

## Composition and exact labels

Complete landscape storybook page. Title: “How does an agent know when to stop?” Subtitle: “Three possible runs of one small task”. Small task ticket: “Fix ‘teh’ in note.txt. Keep other text.” Before sheet: “Bring teh book.”

Three equal illustrated parchment panels with hand-painted teaching objects, not flat UI screenshots:

1. Heading “Checked success”. A readback sheet: “Bring the book.” Two checks: “Typo fixed” and “Other text unchanged”. Outcome: “Report complete”.
2. Heading “Missing permission”. A writing tool meets a closed lock; tool-result slip: “Write denied”. An unchanged sheet: “Bring teh book.” Outcome: “Pause and ask the owner”.
3. Heading “Attempt limit reached”. A small attempt ledger with exactly two rows: “1 — check failed”, “2 — check failed”. Prominent small tag: “Budget: 2 attempts”. Outcome: “Stop retries; hand off evidence”.

Footer scroll: “Stopping is not always success.” Smaller text: “Report what passed, what blocked, and what remains.” Mark the comparison “Constructed example”. Separate panels with generous space; no connector suggests the permission denial is retried.

The two-attempt budget is an arbitrary teaching choice, not a recommended universal value. A complete attempt means an edit followed by its check; the limit applies to unsuccessful repair attempts. No timing, token or product setting is pictured. The success checks cover this tiny text request only.

## Evidence and reference inputs

See [research](../research.md). Production route: built-in image generation, complete flattened original. Prompt uses this composition and exact labels. The master governs parchment, serif hierarchy, blue explanatory copy, owl shelf, ivy, desk, distant landscape and takeaway scroll; the Parquet oracle governs the central comparison's clarity. Opened all three originals before composing.

Original oracle revision: `3976dc261979d320a66e569eddbff72b856e1c18`:

| File | Git blob |
| --- | --- |
| `design/references/reasoning-effort-slide.webp` | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` |
| `design/references/parquet-slide.png` | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` |
| `design/references/data-lake-slide.webp` | `00731137b50f0be68e1a4383d9bcbe93923b9c49` |

Generation reference inputs: actual master and Parquet original files at the paths above. No product screenshots or editable layers are claimed. Original-byte checkpoint and publication receipt belong in the work-order/PR handoff.
