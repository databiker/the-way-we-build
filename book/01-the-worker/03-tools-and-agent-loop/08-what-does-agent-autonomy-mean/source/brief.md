# Illustration brief · 01.32

Production snapshot: 2026-12-08, before independent review. The canonical `README.md` owns current guide status.

## Reader and answer

The reader has met tools, the agent loop, planning and stopping. No programming, data or Fabric knowledge is assumed. They should be able to distinguish an answer, a prescribed file edit and delegated choice of intermediate actions, then name the boundary at which a person must decide.

**Plain answer:** Agent autonomy is the discretion delegated to an agent to choose intermediate actions toward an agreed outcome. It has a scope: which decisions it may make, which resources and actions are allowed, when approval is needed and when it must stop. A model's ability to propose an action does not authorize that action. The runtime and underlying services enforce configured permissions; an instruction alone cannot grant access.

Evidence: the sibling research note identifies model-directed process selection, runtime approval and tool execution, human review and enforced resource boundaries. The three requests below are our constructed comparison, not standardized product modes or an executed session.

## Teaching composition

Generate one complete storybook page, with the actual master and Parquet original references. Three parchment panels compare the same note, “Bring teh book.”:

1. **Explain** — “What is wrong with this sentence?” A response card says “teh → the”; the file remains unchanged. Footer: “You decide what to do.”
2. **Make this change** — “Read note.txt. Replace teh with the. Read it back.” Three illustrated tickets show “Read”, “Edit”, “Read back”, leading to “Bring the book.” Footer: “You prescribe the actions.”
3. **Reach this outcome** — “Fix spelling in note.txt. Choose the steps.” A small illustrated loop connects “Read”, “Choose an edit”, “Check”; a return arrow from check to choice shows adaptation if needed. Footer: “Agent chooses the next action.”

A boundary strip applies to the file-changing examples: “Only note.txt · Check other words unchanged · Stop when checked”. An envelope beyond a visible gate reads “Share the note”; gate text: “Ask first”. This must not look like approval to edit is also approval to send. The boundary is an explanatory symbol; actual controls are software.

Title: “What does agent autonomy mean?” Subtitle: “Freedom to choose steps within an agreed boundary.” Takeaway scroll: “Capability is not authority.” Secondary scroll line: “Agree the goal, allowed actions and approval points.”

Keep title and teaching text readable at approximately 960 px width. Match warm parchment, dark serif headings, ink-blue copy, painted objects and softly worn panel edges throughout the center. Recurring owl/books/lantern upper right, ivy edges, lower-left desk, distant landscape lower right. Keep decoration subordinate. No screenshots or product controls. These are three examples, not levels or a progression that always improves results.

## Reference provenance and route

All three originals opened and inspected directly before composition, from Git revision `3976dc261979d320a66e569eddbff72b856e1c18`:

| Original | Git blob | Role |
| --- | --- | --- |
| `design/references/reasoning-effort-slide.webp` | `2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8` | Master identity; supplied to generation. |
| `design/references/parquet-slide.png` | `a512c26c7518fee1c7e415d1de3057bd8b8a3268` | Technical comparison; supplied to generation. |
| `design/references/data-lake-slide.webp` | `00731137b50f0be68e1a4383d9bcbe93923b9c49` | Scenic oracle inspected; composition uses the technical comparison. |

Production route: built-in image generation with actual original reference files. The selected publication candidate is a generated revision correcting one forward connector: Read → Choose an edit → Check, with a separate Check → Choose an edit return when needed. No local painting or re-encoding was performed on publication bytes. Preserve the selected output bytes unchanged beside the guide. The publication image is flattened; the Markdown and this generation brief remain editable. Original-byte checkpoint is recorded in the work-order/PR handoff before staging.

## Scope limits

The reading question is conceptual; no installation or live tool exercise is required. The file comparison and proposed boundary instructions are constructed teaching examples. Product-specific permission configuration, a runnable local assignment, and delegation to subagents wait for their owning guides. Do not claim fewer prompts imply more correctness, or that a sandbox guarantees correctness or absolute security.
