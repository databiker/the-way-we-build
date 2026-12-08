# How does retrieval work?

**Guide ID:** 01.22

**Status:** Illustrated draft

**Retrieval brings information from a stored source into the model's current context.** The agent finds candidate records, inspects what they contain, and follows references when it needs more evidence. A repository or search index helps locate information; it does not automatically put the whole project into every model request. [Microsoft: workspace search and reading](https://code.visualstudio.com/docs/agents/reference/workspace-context#search-and-read-tools)

![Three illustrated stages follow the task of explaining July's approved churn rule. Filename, text or meaning search finds candidate records. Reading shows churn-r1.md is superseded and approvals.md authorizes churn-r2.md for July. Selected rule and approval excerpts enter the next model request alongside the task and other context; other records remain outside.](01.22-retrieval.png)

Follow the blue arrows. The first panel locates possible sources. The middle panel establishes what applies: `churn-r1.md` says 60 days but is superseded for July; `approvals.md` identifies `churn-r2.md` as the Data team's approved July revision. The right panel carries the 30-day excerpt and its approval into the next request. The approval is evidence for choosing that revision; a high search rank would not supply that reason.

These are synthetic project records, available [in the teaching-records folder on GitHub](https://github.com/databiker/the-way-we-build/tree/main/book/01-the-worker/02-context-and-memory/05-how-does-retrieval-work/source/project-records). Their short rule fragments teach source selection, not a complete churn calculation. The picture is an explanation, not a captured agent run.

Search can start from different clues. A filename search helps when you know the naming convention. Text search finds words or patterns in file contents. Semantic search looks for meaning when you do not know the exact wording; in VS Code, it needs an available workspace index. These are alternative discovery methods, not three mandatory steps. [Microsoft: search tools and semantic search](https://code.visualstudio.com/docs/agents/reference/workspace-context#semantic-search)

Try the first two methods on the included records. From this guide's folder, enter `source/project-records/` in a shell with [ripgrep](https://github.com/BurntSushi/ripgrep) installed. These commands only read files; no account, service or cleanup is needed. The results below were checked against the committed teaching records.

| Action | Command | What it establishes |
| --- | --- | --- |
| Find likely rule filenames | `rg --files -g 'churn*.md'` | Finds `churn-r1.md` and `churn-r2.md`; neither filename establishes approval. |
| Find the exact phrase | `rg -l 'customer churn' .` | Finds `./approvals.md`; this search is case-sensitive. A different spelling or capitalization could be missed. |
| Read the decision and chosen rule | `cat approvals.md churn-r2.md` | Returns the July approval, supersession and 30-day excerpt. |

The first result gives you a location. The final command gives you source contents. If a search already returns a sufficient excerpt, that excerpt is also retrieved information; opening every matching file is not a ritual. Read further when the returned passage lacks the scope, revision or authority needed for the answer. Anthropic describes this on-demand approach as keeping references such as file paths and using tools to load information when needed. [Anthropic: context retrieval and agentic search](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents#context-retrieval-and-agentic-search)

In an agent workflow, the model proposes a search or read through available tools, the runtime executes it, and the returned output can enter the next model request. The shell trace above lets you inspect that information yourself. It does not test whether a model will choose the right source or answer correctly. [Microsoft: how context is assembled](https://code.visualstudio.com/docs/agents/concepts/context#how-vs-code-assembles-context)

Check what actually came back. Does the cited source contain the claim? Does its approval apply to the requested period and revision? If the decision is missing, inaccessible or contradictory, report that gap and seek the missing evidence. Search can miss records, and finding a plausible match does not prove that the search was complete. Point the agent to an important known source and verify its answer against the record. [Microsoft: search limitations](https://code.visualstudio.com/docs/agents/reference/workspace-context#search-and-read-tools)

The folio contains selected output alongside the task and other context. Keeping the remaining records available for later retrieval avoids bringing them all into this request. The next guide considers the space those choices consume.

**Search finds candidates. Source evidence establishes what applies.**

[Topic overview](../README.md) · [Supporting research](research.md)
