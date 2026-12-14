# Context engineering in AI agents | Last30Days run log

Command · `last30days.py 'context engineering in AI agents' --emit=compact --save-dir="" --save-suffix=v3 --days=29 --as-of=2026-12-14 --no-browser-cookies --subreddits=AI_Agents,ClaudeCode,codex --dedicated-subreddits=ContextEngineering --devto-tags=ai,agents,llm --tiktok-hashtags=contextengineering,aiagents,llm --plan - --reddit-threads -`

Window · 2026-11-15 through 2026-12-14 inclusive, 30 calendar dates. The engine subtracts the lookback from the end date and includes both endpoints. The last day was still in progress.

Native results · 0 usable items from five attempted sources. Four were marked unreachable, and one was marked rate-limited despite DNS errors. Seven supplied Reddit thread URLs yielded zero hydrated threads.

Supplements · 10 dated sources retained independently, including [a first-request regression test](https://github.com/openai/codex/pull/66531). Six merged PRs, one public issue and three preprints. None counted as native results.

## Execution record

The [pinned repository revision](https://github.com/databiker/the-way-we-build/tree/e78df60b0f45c26c240c623f17c0f2cbe70ee215) supplied Last30Days 4.10.0. The only brief was the 27 questions in *Understanding Context*. The topic concerns a technical concept across tools. It needed no brand, personal account, single repository, product comparison or date-number disambiguation.

The runtime check found no alternate cached root and selected Python 3.13.5. The empty home triggered the first-run check. Public-only scope ruled out onboarding, credentials, browser sessions and publication. The process received an allowlist of environment variables. Local history lookup and automatic report saving were disabled. The save-directory resolver returned the empty string. The local backend identified Reddit, Hacker News, Polymarket and GitHub. The development tags enabled dev.to. The web backend was unpinned. The initial diagnostic detected a GitHub CLI on the system path. The repeat diagnostic with the narrower path below confirmed no CLI or GitHub credential, with the same four default sources. The research command used the latter environment. No mock, private corpus or hosted research endpoint was used.

The engine exited 0 after 96.9 seconds. Its concept planner accepted the first two of four proposed searches. The cap in `scripts/lib/planner.py` explains why the compaction and capacity subqueries in the input below were absent from the executed plan. The Hacker News and GitHub adapters reduced the second term to `coding agent results`. The standard output contained a badge and no fenced statistics footer.

### Selected output, with duplicate network errors omitted

```text
[reddit] host Reddit threads: accepted 7 of 7 (dropped: none)
[Planner] Plan: intent=concept, freshness=evergreen_ok, cluster_mode=none, subqueries=2, source=external
[Planner]   sq1 label=primary search="context engineering agents" sources=[reddit,hackernews,github,polymarket,devto]
[Planner]   sq2 label=timing search="coding agent tool results" sources=[reddit,hackernews,github]
[GitHub] Network error: <urlopen error [Errno -3] Temporary failure in name resolution>
[reddit] host Reddit threads: accepted 7 of 7 (dropped: unhydrated 7); kept 0 after hydration
✓ Research complete (96.9s) - Reddit: 0 threads, HN: 0 stories, dev.to: 0 articles, Polymarket: 0 markets, Github: 0 results
- Limited recent data: no usable dated evidence made it into the retrieved pool.
```

| Engine source | Items | Recorded outcome | Observed detail |
| --- | ---: | --- | --- |
| Reddit | 0 | unreachable | Public search and Arctic Shift name lookups failed. The web and listing fallbacks supplied no threads. |
| Hacker News | 0 | unreachable | Both searches logged name resolution failures. |
| Polymarket | 0 | unreachable | Both topic lookups failed during name resolution. |
| GitHub | 0 | rate-limited | Anonymous REST requests logged name resolution errors. No observed HTTP response establishes throttling. |
| dev.to | 0 | unreachable | Tag and text searches logged name resolution failures. |

The CLI's source-availability score cannot establish retrieval success. None of the five attempts had a clean zero-match outcome. No X or YouTube evidence was collected.

## Queries and screening

Each web query below returned a page of candidates. Counts describe listings, including overlap and out-of-window pages. Date terms did not enforce publication dates. The three planning queries informed targeting only. Seven explicitly dated Reddit URLs entered the engine. The inferred hashtags did not enable a TikTok search. The three web supplements ran after the engine. The [AWS article](https://aws.amazon.com/blogs/machine-learning/four-layers-of-context-engineering-for-production-ai-agents-how-deep-insight-applies-them-in-working-code/) was dated November 4 and the [LangChain article](https://www.langchain.com/blog/context-engineering-challenges-late-2026) November 2, so both were excluded.

| Stage | Exact web search | Listings |
| --- | --- | ---: |
| Planning 1 | `context engineering in AI agents subreddit reddit community after:2026-11-14 before:2026-12-15 site:reddit.com` | 10 |
| Planning 2 | `context engineering in AI agents news after:2026-11-14 before:2026-12-15` | 10 |
| Planning 3 | `"context compaction" coding agents subreddit site:reddit.com after:2026-11-14 before:2026-12-15` | 10 |
| Supplement 1 | `"context engineering" in AI agents tool results context window after:2026-11-14 before:2026-12-15 -site:reddit.com -site:x.com -site:twitter.com` | 10 |
| Supplement 2 | `"context compaction" coding agents evaluation context engineering in AI agents after:2026-11-14 before:2026-12-15 -site:reddit.com -site:x.com -site:twitter.com` | 10 |
| Supplement 3 | `long context effective context capacity distractors window agents evaluation after:2026-11-14 before:2026-12-15 -site:reddit.com -site:x.com -site:twitter.com` | 10 |

The separate GitHub checks were restricted to public data, with a maximum of 12 results per query. The issue endpoint returned issues even for some PR filters. Counts of zero from that endpoint do not establish the absence of PRs. I used the dedicated pull-request endpoint with all states, then verified the merge timestamp and examined the diffs of each retained PR. Search hits alone did not establish implementation.

| Endpoint | Exact GitHub search | Returned |
| --- | --- | ---: |
| Issue | `is:public repo:openai/codex is:pr is:merged merged:2026-11-15..2026-12-14 compaction` | 0 |
| Issue | `is:public repo:langchain-ai/deepagents is:pr is:merged merged:2026-11-15..2026-12-14 context` | 0 |
| Issue | `is:public repo:anthropics/claude-code is:issue created:2026-11-15..2026-12-14 compaction instructions` | 12 |
| Issue | `is:public repo:openai/codex is:pr merged:2026-11-15..2026-12-14 context in:title` | 0 |
| Issue | `is:public is:pr merged:2026-11-15..2026-12-14 "context compaction" in:title` | 0 |
| Issue | `is:public repo:openclaw/openclaw is:pr merged:2026-11-15..2026-12-14 compaction in:title` | 0 |
| Issue | `is:public repo:openai/codex is:pr created:2026-11-15..2026-12-14 compaction in:title` | 12 |
| Issue | `is:public repo:openclaw/openclaw is:pr created:2026-11-15..2026-12-14 compaction in:title` | 12 |
| Issue | `is:public repo:langchain-ai/deepagents is:pr created:2026-11-15..2026-12-14 context in:title` | 2 |
| PR | `is:public repo:openai/codex is:pr is:merged merged:2026-11-15..2026-12-14 compaction` | 12 |
| PR | `is:public repo:langchain-ai/deepagents is:pr is:merged merged:2026-11-15..2026-12-14 context` | 12 |
| PR | `is:public repo:openclaw/openclaw is:pr merged:2026-11-15..2026-12-14 compaction in:title` | 12 |

### Retained GitHub evidence

| Public pull request | Merged UTC | What was checked |
| --- | --- | --- |
| [openai/codex#65128](https://github.com/openai/codex/pull/65128) | 2026-12-02 | Retain source order in compacted history |
| [openai/codex#66531](https://github.com/openai/codex/pull/66531) | 2026-12-09 | Check the first resumed request for one queued user correction |
| [openai/codex#67076](https://github.com/openai/codex/pull/67076) | 2026-12-11 | Configure catalog layout and preserve mappings across compaction |
| [langchain-ai/deepagents#8244](https://github.com/langchain-ai/deepagents/pull/8244) | 2026-12-07 | Use selected tools in context diagnostics |
| [langchain-ai/deepagents#8296](https://github.com/langchain-ai/deepagents/pull/8296) | 2026-12-09 | Compare a deferred oversized tool with the selected tool in a simulated model test |
| [openclaw/openclaw#204758](https://github.com/openclaw/openclaw/pull/204758) | 2026-11-24 | Leave room after a summary and test a tight window |

[openai/codex#66262](https://github.com/openai/codex/issues/66262) was opened on December 7. The reporter supplied a sanitized chronology and explicitly left the queueing cause unresolved. Its inter-agent delivery path differs from the user input path in #66531. I checked no private logs, reran no upstream tests and made no determination about release availability.

### Retained web evidence

- [CompAct-Bench, November 19](https://arxiv.org/abs/2611.25673) supplied a [task-selection and continuation protocol](https://arxiv.org/html/2611.25673v1). The baseline filter limits generalization to the selected tasks.
- [Equal Predictive Information, Unequal Context Utilization, December 4](https://arxiv.org/abs/2612.07339) supplied a controlled distractor result. The primary abstract was checked after discovery through a PDF mirror.
- [I Told You Not To, December 6, revised December 8](https://arxiv.org/abs/2612.09551) supplied the [placement comparison](https://arxiv.org/html/2612.09551v2). Summing the three task rows in Table 4 gives 12 + 2 + 45 versus 1 + 0 + 2 executed violations, with 2 + 0 + 26 versus 0 + 0 + 30 interrupted runs. Table 2 reports 95% Wilson intervals of 26.3% to 39.9% and 0.6% to 4.8% respectively. The comparison places both rules before action and does not test delivery after a decision.

These are preprints. Their submission dates fall inside the window. No new model experiment, request capture, usage comparison or replication was performed for this report. The brief is a recent-evidence supplement to the 27 questions. It does not supply a complete primer, a universal token threshold or an estimate of how often users encounter these behaviors.

## Reproduction

Use a copy of the pinned skill as `skill` under a clean working directory. The snippet uses portable bindings for the skill root, fresh home and validated Python 3.13 interpreter. The research arguments and standard input follow the executed command. Diagnostic reads were `--resolve-save-dir`, `--diagnose --include-research-backend` and `doctor --cached --json`. The last performed a probe on a cold cache. Those checks are separate from the research query. Results depend on network access and indexing.

```bash
SKILL_DIR="$PWD/skill"
LAST30DAYS_PYTHON="$(command -v python3.13)"
export HOME="$(mktemp -d "$PWD/run.XXXXXX")"
export LAST30DAYS_NATIVE_SEARCH=1
runner=(env -i HOME="$HOME" TMPDIR="$HOME" PATH=/usr/local/bin LANG=C.UTF-8 LAST30DAYS_NATIVE_SEARCH=1 LAST30DAYS_MEMORY_DIR="" LAST30DAYS_LIBRARY_CONTEXT=off FROM_BROWSER=off AGENTCOOKIE=off BROWSER_CONSENT=false REDDIT_BROWSER_CONSENT=false "$LAST30DAYS_PYTHON" "$SKILL_DIR/scripts/last30days.py")
LAST30DAYS_MEMORY_DIR=""
RESEARCH_TOPIC='context engineering in AI agents'
"${runner[@]}" "$RESEARCH_TOPIC" --emit=compact --save-dir="${LAST30DAYS_MEMORY_DIR}" --save-suffix=v3 \
  --days=29 --as-of=2026-12-14 --no-browser-cookies \
  --subreddits=AI_Agents,ClaudeCode,codex --dedicated-subreddits=ContextEngineering \
  --devto-tags=ai,agents,llm --tiktok-hashtags=contextengineering,aiagents,llm \
  --plan - --reddit-threads - <<'INPUT_EOF'
{
  "plan": {
    "intent": "concept",
    "freshness_mode": "evergreen_ok",
    "cluster_mode": "none",
    "polymarket_hints": {
      "kind": "other",
      "aliases": [
        "context engineering"
      ],
      "related": []
    },
    "subqueries": [
      {
        "label": "primary",
        "search_query": "context engineering agents",
        "ranking_query": "What do AI agents actually receive at each model call?",
        "sources": [
          "reddit",
          "hackernews",
          "github",
          "polymarket",
          "devto"
        ],
        "weight": 1
      },
      {
        "label": "timing",
        "search_query": "coding agent tool results",
        "ranking_query": "When do tool results and instructions enter an agent request?",
        "sources": [
          "reddit",
          "hackernews",
          "github"
        ],
        "weight": 0.8
      },
      {
        "label": "compaction",
        "search_query": "agent context compaction",
        "ranking_query": "Which details get lost during compaction and how do developers check?",
        "sources": [
          "reddit",
          "hackernews",
          "github"
        ],
        "weight": 0.8
      },
      {
        "label": "capacity",
        "search_query": "long context evaluation",
        "ranking_query": "When does a larger context window improve task success?",
        "sources": [
          "reddit",
          "hackernews",
          "github"
        ],
        "weight": 0.7
      }
    ]
  },
  "reddit_threads": {
    "schema": "last30days-reddit-threads/1",
    "topic": "context engineering in AI agents",
    "threads": [
      {
        "url": "https://www.reddit.com/r/ContextEngineering/comments/1y5cgix/in_an_existing_workflow_are_the_lines_blurred/"
      },
      {
        "url": "https://www.reddit.com/r/AI_Agents/comments/1xx5l8s/im_tired_of_ai_explaining_things_instead_of/"
      },
      {
        "url": "https://www.reddit.com/r/ClaudeCode/comments/1xwt6qe/a_poster_analyzed_500_builder_discussions_and/"
      },
      {
        "url": "https://www.reddit.com/r/ClaudeCode/comments/1yjxrxt/a_different_approach_to_context_building/"
      },
      {
        "url": "https://www.reddit.com/r/AI_Agents/comments/1ykmdhl/my_coding_agents_skip_their_oneline_done/"
      },
      {
        "url": "https://www.reddit.com/r/ClaudeCode/comments/1yje2wu/claude_code_compaction_is_messed_up_context_fills/"
      },
      {
        "url": "https://www.reddit.com/r/codex/comments/1yc7fzt/codex_stopping_after_context_compaction/"
      }
    ]
  }
}
INPUT_EOF
```
