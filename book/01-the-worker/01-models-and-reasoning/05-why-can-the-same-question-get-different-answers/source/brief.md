# Illustration brief · 01.15

Work order: [#55](https://github.com/databiker/the-way-we-build/issues/55). No existing open guide PR found at selection. Starting main: `73b47d21533b46937a44118a8ccf1f2f09ca1139`.

The reader knows that an answer grows token by token. They should now explain why even unchanged model input can lead to different wording: sampling can select different next tokens, and each selection changes the continuation. The same typed question can also accompany different conversation input or model versions.

Use a branching comparison rather than a worked scenario. One shared question and one shared next-token distribution feed two illustrated runs. Run 1 selects It and continues “It generates text.” Run 2 selects A and continues “A model generates text.” Both express the same basic idea. Invented probabilities: It 60%, A 30%, other tokens 10%. These are next-token chances, not confidence in facts or complete-answer probabilities. Make the invented-example label visible. Arrows must trace each chosen token to the corresponding reply; explicitly show that generation continues token by token.

What waits: hallucination detail (01.16), context construction, API setup and advanced decoding methods. No product controls require a screenshot.

Production route: built-in image generation of a complete illustrated page. Opened all three original oracles; supply the master identity and Parquet comparison oracle as image references, not recent generated guides. Warm restrained parchment, dark serif title, ink-blue copy, watercolor/ink teaching objects, owl/shelf upper right, ivy edges, desk lower left, distant landscape lower right, takeaway scroll. No modern UI panels or photographic inserts. Canonical copy remains Markdown; the original raster has no editable layers.

Oracle revisions: all at starting main above. `design/references/reasoning-effort-slide.webp` governs identity; `design/references/parquet-slide.png` governs technical hierarchy; `design/references/data-lake-slide.webp` inspected for scenic treatment.

Exact prompt: [prompt.md](prompt.md). Original byte checkpoint and candidate-specific review disposition belong in the PR handoff.
