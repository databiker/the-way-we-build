# Run four independent investigations

Each researcher sees the same source questions and one pinned method. Keep initial findings, the other reports and any desired conclusion out of their working context. A shared search engine is fine. Independent investigations can cite overlapping sources. Record which host and source channels actually worked.

## Prepare

Check the original issue snapshot. Use a clean directory outside the checkout. The exporter reads the [pinned methods](../create-lesson/methods.md) at their historical Git revisions, including companion resources and scripts. Both deep-research packages use the same directory name in their original commits. Keep them separate.

```sh
article=articles/SLUG
packets=$(mktemp -d)/workers
day=$(date -u +%F)
python3 scripts/article_flow.py "$article" status
python3 scripts/article_research.py "$article" "$packets" --as-of "$day" prepare
```

If a commit is absent from a shallow clone, fetch that revision or use GitHub to retrieve the pinned directory into `CACHE/METHOD/skill/`. For the latter route pass `prepare --cache CACHE` with a new workspace. Verify companion files against their Git blobs. The exporter checks each instruction file against its pinned digest. Inspect the generated brief for prior conclusions before dispatch. The coordinator's article link and the “Prior evidence” line stay outside each packet.

## Dispatch

Start four fresh sessions with no inherited conversation. Give each only its own directory, a research date and the following assignment. The Python scripts prepare and verify files. A host with research access runs the investigations.

> Read questions.md and the entire skill/SKILL.md. Use that method and its companion resources to independently investigate the question set. Search original sources and give direct links. Keep the subject broad. Report observations, evidence limits and unresolved questions. Leave your original findings in report.md and your search and execution record in log.md. Public material only. Do not read earlier reports, other workers’ files or any previous synthesis. Do not start the next stage.

Append only the relevant row below. Each named entry uses its own line in the log, such as `Seed · https://…`. Keep the concrete evidence behind those entries available for review.

| Packet | Method | Required record |
| --- | --- | --- |
| `research-atlas` | Research Atlas V2.1 | Map the field, follow citations, check overlap and identify omissions. Log Seed with its URL, Snowball with the actual trail and Coverage with the mode and limits. |
| `gemini` | Gemini Deep Research | Run parallel, non-overlapping investigations per the pinned workflow. Log Track A and Track B with their primary URLs and Verification with the recheck. Record any fallback to direct searches. |
| `deerflow` | ByteDance DeerFlow Deep Research | Follow the staged investigation through one concrete implementation. Log Survey, Trace with its pinned URL and Cross-check with independent evidence. |
| `last30days` | Last30Days | Execute the bundled engine and applicable runbook on public sources. Log Command with the actual invocation, Window with dates, Native results beginning with the numeric count, and Supplements separately. Count only eligible engine hits as native. Never upload credentials, private traces or caches. |

A workflow run on a different host must identify the host. An unavailable service or an empty native result is a limitation. A web search on its own cannot stand in for running the engine. Keep an investigation pending if it has no usable evidence.

## Collect and stop

Inspect each report and log for accurate attribution, working sources, actual method evidence and safe publication. Use `complete` for the declared scope or `limited --limit "reason"` for a material shortfall. Collect each independently, replacing METHOD with its packet ID.

```sh
python3 scripts/article_research.py "$article" "$packets" --as-of "$day" collect METHOD --outcome complete
```

Collection verifies the exact input and skill, imports only the report and log and records their hashes. Keep `research/README.md` as a review index with links, outcomes and original question references. Keep the four answers separate. Record the prior revision by permalink if this is a rerun.

```sh
python3 scripts/article_flow.py "$article" submit research --issue NUMBER
python3 scripts/article_flow.py "$article" status
```

Link the four reports and their logs on the existing stage issue, then wait. A changed report requires research rework, fresh collection and another decision. Reuse unaffected runs only when their input and cutoff remain current and the operator has requested a partial rerun. If a run was limited, surface its limits in the approval decision.

The checks reject absent methods, wrong inputs or pins, copied files, missing method evidence and stale receipts. They cannot certify independent thought, truth, breadth or operator approval. Check those against the visible work. Only after explicit research acceptance and a request to proceed may the synthesis worker read the four reports together.
