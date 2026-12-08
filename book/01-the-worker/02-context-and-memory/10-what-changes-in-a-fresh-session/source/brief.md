# Illustration brief · 01.25

Work order: [#71](https://github.com/databiker/the-way-we-build/issues/71), parent [#184](https://github.com/databiker/the-way-we-build/issues/184). Canonical guide: `../README.md`. Candidate remains an Illustrated draft until independent acceptance.

- Reader already understands active context, retrieval and external memory (01.11).
- Reader can predict that a new conversation without supplied earlier discussion cannot use that discussion; retained project records can inform it only when discovered and read. A handoff preserves enough evidence and uncertainty to resume.
- Plain answer: conversational context must be assembled again; starting a conversation does not itself erase the same repository, but neither its files nor an earlier chat are automatically all available to the model. Resume and configured cross-session memory can behave differently.
- Picture: compare earlier discussion, the same retained project records, and a new conversation after reading those records. Physical folios and papers illustrate information roles. Center-to-right arrows carry evidence into current context; no arrow carries the unsupplied earlier discussion. Carry the earlier guides' synthetic July rule and August uncertainty forward.
- Defer: tool invocation mechanics, workspace setup, framework configuration, compaction internals and a runnable exercise.

## Evidence and production route

See [research](../research.md). Records are invented teaching artifacts: July-only 30-day rule at decision v1, a handoff asking to check August, no August approval. No captured run or complete churn specification is claimed.

Generate one complete page with built-in image generation using the actual `design/references/reasoning-effort-slide.webp` master and `design/references/parquet-slide.png` technical comparison original. Open all three originals before composition; Data Lake informs scenic restraint, not the central diagram.

Oracle revision: `da2f6f53f9c32930bbee71e66c16063e7d33803d`.

| Original | Git blob |
| --- | --- |
| reasoning-effort-slide.webp | 2cfcc2a0bdab09c89ac8e13bceaeb849a4b662e8 |
| parquet-slide.png | a512c26c7518fee1c7e415d1de3057bd8b8a3268 |
| data-lake-slide.webp | 00731137b50f0be68e1a4383d9bcbe93923b9c49 |

Retain the original PNG unchanged beside the guide. This is a flattened illustration, without editable layers. No product screenshot is needed for this conceptual comparison.

## Generation prompt

Use case: scientific-educational. Create a complete landscape illustrated field-guide page, in the exact warm watercolor-and-ink storybook language of the supplied original references. Image 1 is the master identity reference; image 2 is the technical composition reference. Preserve restrained parchment, dark serif title, ink-blue copy, worn paper edges, the owl and books on an upper-right shelf, ivy at the edges, lower-left desk and distant lower-right landscape, and a bottom takeaway scroll. Give the central teaching objects the same rich hand-painted dimensional quality as the Parquet wooden cabinets. No screenshots, flat dashboard cards, modern UI, or extra decorative scenery in the center. Generous space; large readable exact labels.

Title: "What changes in a fresh session?" Small kicker: "01.25 · Context and memory" Subtitle: "A new conversation needs context, even in the same repository."

Three illustrated groups left to right: (1) a closed old folio with faded discussion slips, heading "Earlier conversation", slip "We also discussed August…", caption "Not supplied to the new chat"; no arrow from this group to the new conversation. (2) heading "Same project records", a small wooden rack containing two clearly distinct readable sheets: "Approved rule" / "July only" / "30 days inactive" / "decision v1" and "Handoff" / "Next: check August" / "August rule unapproved". (3) heading "New conversation", an open working folio with a page titled "Current context", listing "July rule: verified" and "August rule: unknown". Draw two unambiguous blue arrows from the retained sheets in group 2 into the working folio in group 3, grouped under "Read sources". Keep the old discussion separate. Below groups a slim parchment strip: "Handoff: goal · sources and revisions · progress and checks · unknowns · next step". A small blue caption: "Retention and recall depend on the runtime." Footer scroll text: "Key takeaway" and "Carry evidence forward, then reopen and verify it." No additional claims or numbers.


## Author revision and final source

Author inspection of the first generation found that both read arrows appeared to leave the handoff sheet. Before independent full review, edit the central rack into two horizontally wide sheets stacked vertically, preserving all other artwork and copy. Top sheet: Approved rule / July only · 30 days inactive / decision v1; lower: Handoff / Next: check August / August rule unapproved. Require the top arrow to start at the right edge of the approved-rule sheet and end at July rule verified; lower arrow starts at the handoff edge and ends at August rule unknown. No arrow crosses the other sheet. The edit supplied the first generation plus the original master and Parquet references. This author revision is not independent acceptance.

Final original source: `/workspace/scratch/e0cbb239f483/generated_images/exec-c40bd17e-45fc-4668-b8c1-c1bdd536e856.png`. PNG, 2,537,611 bytes; Git blob `f30d7a489da550ff8a4031499bd5209a1499facd`; SHA-256 `eea6571130561e7c8f0df89cd03269274c79d7e0d158e48d2398678111191169`. Copied unchanged to `../01.25-fresh-session.png`; durable pre-staging checkpoint on issue #71. No private bridge or cleanup was needed. The first generation is superseded and not included in the publication tree.
