# Understanding Context · Four independent research reports

[Research #662](https://github.com/databiker/the-way-we-build/issues/662) · [Article #661](https://github.com/databiker/the-way-we-build/issues/661) · [Shared input](input.md) · [Original scope](../questions.md)

**Stage 1 of 7 is awaiting review.** Each researcher received the same 27 questions, one pinned method and a fresh conversation on December 14, 2026. They worked without the previous findings or one another’s answers. Read the reports separately before deciding whether to proceed.

| Original output | What to inspect | Evidence of execution |
| --- | --- | --- |
| [Research Atlas V2.1](research-atlas/report.md) | A rapid map of 30 candidates. Follow the citations, the team and relevance scores, and the file-viewer experiment. One expansion round still found new work. | [Queries and scoring](research-atlas/log.md) · [Run record](research-atlas/run.json) |
| [Gemini Deep Research](gemini/report.md) | Two parallel investigations into empirical studies and API behavior. Includes a hypothetical CSV case throughout the report. | [Search tracks and verification](gemini/log.md) · [Run record](gemini/run.json) |
| [ByteDance DeerFlow](deerflow/report.md) | A trace of a pinned mini-SWE-agent formatter, tested on this very brief. The log includes the runnable test and exact missing span in #398. | [Code and reproduction](deerflow/log.md) · [Run record](deerflow/run.json) |
| [Last30Days](last30days/report.md) | **Limited.** The local engine returned zero usable items. Separate checks found six merged changes, one issue and three preprints dated November 15 through December 14. | [Command, source failures and supplements](last30days/log.md) · [Run record](last30days/run.json) |

## What ran

Four isolated Codex sessions used the repository’s [pinned research instructions](../../../.github/skills/create-lesson/methods.md). The names identify the workflows. Gemini and DeerFlow ran in Codex without calling the corresponding hosted research services. Last30Days also executed its bundled Python engine. Network name resolution failed during retrieval. Its supplementary sources cannot establish how prevalent a practice is.

The reports and logs are the individual researchers’ outputs. Examples, scope limitations and disagreements are left visible. The study results are attributed to their authors. The DeerFlow test ran a formatter locally. None of these runs measured live model behavior on the article questions.

The [earlier single-session report](https://github.com/databiker/the-way-we-build/blob/dbe3e66024c2b4a1a80c444f4daca88ff0f5790e/articles/understanding-context/research/README.md) and its [byte-budget replay](replay.py) remain available for comparison. They were excluded from the shared input and the four new results.

## Questions commissioned

The groups describe the input. Check the actual reports for depth and missing comparisons.

**What can influence a response?**

Questions · #438 #439 #442 #451

**What consumes the window?**

Questions · #505 #512 #576 #577

**When would a larger window help?**

Questions · #431 #586 #587 #589

**How does the harness assemble and order inputs?**

Questions · #398 #449 #450 #453 #454 #455 #456 #489

**What should carry forward?**

Questions · #504 #529 #590 #592

**What can we enforce and measure?**

Questions · #457 #458 #459

## Review decision

Which investigations need more work before synthesis? Check the evidence on timing and capacity, the boundaries of the local test and the limited recent-source coverage. Flag any example that displaced the underlying engineering question. No synthesis has begun.
