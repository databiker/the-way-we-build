# Illustration brief · 01.16

Work order: https://github.com/databiker/the-way-we-build/issues/56

## Answer and learning boundary

A model can produce a fluent answer from learned patterns and supplied information without establishing that its factual claims are true. If a project decision is missing, a plausible guess cannot recover which decision was made. Training/evaluation can reward guessing; even supplied information can be misapplied. The reader should compare a confident claim with an authoritative source and leave an unavailable fact unverified.

The learner already knows training, text inference, tokens and variation from guides 01.01, 01.12–01.15. This guide adds hallucination and the distinction between fluency and evidence. Detailed retrieval, tool use, uncertainty policies and independent test design wait for their own guides.

## Visible answer

Use a literal comparison of two illustrated paper objects. Left: the supplied question and learned language patterns feed a model reply asserting 02:00 UTC. A visible note says the decision record was not supplied. Right: the approved current decision record states 04:00 UTC. A magnifier and comparison below make the discrepancy explicit, followed by an action to use the record or keep the fact unverified. The reply also fabricates the rationale “to avoid busy hours.” Neither this answer nor rationale comes from an observed model run.

Keep the mechanism visible through short labels, not a fictional human worker or screenshot. The paper objects represent text, not model internals. Do not imply the model always guesses or automatically checks sources. The source settles the chosen start time, not an actual run.

## Production and rebuild inputs

- Route: built-in image generation; complete flattened original page, preserved without re-encoding. Canonical guide copy stays editable in README.md; no editable artwork layers claimed.
- Prompt: [prompt.md](prompt.md), exact initial request. No supporting product captures required.
- Original oracle revision: `f9862469ee534e52beb37ae313b5a0da89a48d73`.
- Master: `design/references/reasoning-effort-slide.webp`; technical composition: `design/references/parquet-slide.png`. Both supplied as image references. Also inspected `design/references/data-lake-slide.webp`.
- Identity: warm restrained parchment, dark serif title, ink-blue copy, softly worn paper objects and illustrated magnifier in the teaching area; upper-right owl/shelf, ivy edges, lower-left desk, distant lower-right landscape, bottom takeaway scroll. Spacious technical comparison takes priority.
- Target: complete widescreen page, legible at GitHub reading width. Actual output size and byte checkpoint go in the PR.

## Exact facts

All project materials are synthetic. Asked: “What time did we choose for the nightly refresh?” Unsupported reply: “We chose 02:00 UTC to avoid busy hours.” Approved decision D-07: “Refresh starts at 04:00 UTC.” Comparison: `02:00 ≠ 04:00`. Takeaway: “Fluency is not evidence. Check important claims.”

## Self-check plan

Before prose, inspect the original at reading size and compare central objects and surroundings with the oracles. Check times, missing-record note, source authority, connectors and labels. Inspect the integrated guide and run `python3 scripts/book.py --check` and `git diff --check`. Leave Illustrated draft for separate fresh-context review. Review evidence and byte checkpoint belong in the PR.
