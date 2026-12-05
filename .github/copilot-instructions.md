# The Way We Build

This repository is the shared workshop for an illustrated book and companion live sessions about coding agents and Microsoft Fabric.

- Start at the [root README](../README.md): follow the book index to the relevant chapter and use the linked guides, templates and authoring skill for the assignment. Chapter READMEs provide local editorial intent; they do not repeat repository-wide rules.
- Discover existing content before creating or moving files. Keep the work scoped to the requested artifact and preserve stable lesson IDs, prerequisites and source evidence. Update affected links when moving content.
- Use the research skill for new substantive explanations or uncertain claims; reuse sufficient verified evidence. Distinguish proposed exercises from observed results. Inspect actual rendered visual deliverables.
- Run `python3 scripts/chapter_outline.py --check` after changing chapter structure or links. Review narrative quality separately. Report what was actually checked.
- At work-order handoff, run the [process improvement loop](../README.md#process-improvement-loop); record the result in the existing handoff.

- For repository changes, use a working branch (`work-order-<issue>-<slug>` for issue-backed work) and open a pull request into the default branch using the PR template. Link the work order; use `Closes #N` only if the change resolves it. Do not commit directly to the default branch or merge without explicit human approval. Read-only work needs neither a branch nor a PR.
