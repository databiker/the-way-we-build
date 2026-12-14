# Research record for Understanding Context

14 December 2026 · [Commission](../input.md) · [Report](report.md)

Survey · Searched across agent engineering accounts, API contracts, benchmark papers and coding-agent trials. Separated availability, retrieval, message construction, service-side loading and effective use, then mapped the 27 questions below.

Trace · Ran the Jinja observation template from [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L111-L128) on the actual 10,674-character commission. The head and tail omitted 674 characters inside #398. Compared tool metadata with the adapter’s filtering of raw fields.

Cross-check · Compared [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9.pdf) with [CRE](https://arxiv.org/html/2605.23170v1) on position, [RULER v3](https://arxiv.org/html/2404.06654v3) on thresholds, [Li et al. v2](https://arxiv.org/html/2407.16833v2) on when full input wins and [SWE-agent results](https://arxiv.org/html/2508.21433v3) on the cost and solve-rate tradeoff.

## 1. Survey and search history

Used the supplied DeerFlow Deep Research instructions pinned at [328079d](https://github.com/databiker/the-way-we-build/commit/328079da141c14302770e8994bec1238e510ed3f). Began with three broad searches, including one pair of phrasings. Split the follow-up work between engineering mechanisms, published contracts and controlled studies. Searches below are the submitted strings, grouped by research stage. No earlier report was used.

### Initial survey

- `coding agent context harness compaction context management model instructions Codex Claude Gemini 2026`
- `context engineering agent harness context windows tool calls research effective Anthropic 2026`
- `AI agents context assembly tool calls context budget open source coding agents`
- `long context benchmark effective context length noise position controlled task quality 2026`

### Targeted follow-ups

- `site:arxiv.org long context reasoning irrelevant relevant replacement distractors controlled irrelevant context 2026 same length`
- `site:arxiv.org long context types distractors same length no distraction context rots beyond retrieval`
- `site:aclanthology.org Lost middle long contexts key value documents 20`
- `site:aclanthology.org RULER effective context 13 32k multiple tasks`
- `site:model-spec.openai.com chain of command instructions system developer user tool`
- `site:platform.claude.com/docs Tool search tool defer_loading tokens schema cost`
- `site:developers.openai.com/api function calling tools tokens input schemas strict`
- `site:code.claude.com/docs/en/hooks PreToolUse deny decision context compact`
- `site:developers.openai.com responses truncation auto disabled 400 context window input`
- `site:platform.claude.com context window exceeded output stop reason`
- `site:agentskills.io specification progressive disclosure skills metadata startup`
- `RULER what is the real context size 4 models ACL 32K`
- `site:platform.claude.com docs context windows extended thinking input output token budget 2026`
- `site:arxiv.org long context vs retrieval augmented generation stronger long context sufficient resources`
- `site:arxiv.org observation masking summarization cost solve rates simple observation masking software engineering agents JetBrains`
- `site:arxiv.org language models are few shot learners gradient updates in-context learning probability next token`
- `site:github.com/ggml-org/llama.cpp "--ctx-size" --context-shift server`
- `site:opentelemetry.io GenAI semantic conventions sensitive data prompts completions opt-in`

The skills search returned no results. Directly opening the [specification](https://agentskills.io/specification) resolved the loading stages. The older [OpenTelemetry GenAI page](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/) reported a move, so I used the maintained [sensitive-data guidance](https://opentelemetry.io/docs/security/handling-sensitive-data/). Static pages, full-text papers and pinned repository files sufficed. No browser interaction was needed.

## 2. Primary implementation and reproduction

Resolved the public [mini-SWE-agent commit](https://github.com/SWE-agent/mini-swe-agent/commit/04d809ceab9df28f9adaed044884180159172930) before fetching files. Reviewed the [base loop](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/default.py#L88-L190), [local execution](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/environments/local.py#L24-L43), [LiteLLM adapter](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/litellm_model.py#L47-L104), [tool definitions and result formatting](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L11-L112) and [CLI configuration selector](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/run/mini.py#L20-L36). Checked [default.yaml](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/default.yaml) but its text-action convention differs. A guessed file named `default_toolcall.yaml` returned 404. The CLI names [mini.yaml](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml), whose tool observation template I used. This is a specific configuration. The CLI can load overrides or a different agent or adapter.

The inspected code records `extra.raw_output` and includes only the rendered content in the message after filtering `extra`. I executed the original YAML template, without launching the agent, executing model-generated shell commands, invoking the adapter or sending a model request. The order of roles in the article is reconstructed from the code. The read1 identifier is illustrative.

### Reproduce the formatter and two comparisons

Use Python with PyYAML 6.0.2 and Jinja2 3.1.6. From this record’s directory, save the pinned [mini.yaml](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml) locally as `mini.yaml`. The run read the exact same brief under the local name `questions.md` and supplied the pinned YAML as a string. For publication only those two input paths have been adapted. The marker starts at offset 5,642. The full file’s SHA-256 is `19a00a73c7bf7356f9611948b1fa24e160ccaebf7bfc725dc0d32cbc5171cd92`.

```python
from pathlib import Path
import json, yaml, hashlib, jinja2, re
src = Path("../input.md").read_text()
print("sha256",hashlib.sha256(src.encode()).hexdigest())
cfg = yaml.safe_load(Path("mini.yaml").read_text())["model"]["observation_template"]
def render(text,template=cfg):
    return jinja2.Template(template, undefined=jinja2.StrictUndefined).render(
        output={"output":text, "returncode":0,"exception_info":""})
def decode(result):
    z=json.loads(result)
    return z.get('output',z.get('output_head','')+'\0'+z.get('output_tail',''))
ids = list(re.finditer(r'^## \[#(\d+)\]',src,re.M))
sections = {m[1]:src[m.start():(ids[i+1].start() if i+1<len(ids) else len(src))] for i,m in enumerate(ids)}
marker="Move the rule earlier, hold everything else fixed"
print("marker",src.index(marker), "section", src.index(sections['398']), len(sections['398']))
for name,s in [("unread", ""), ("whole", render(src)), ("section",render(sections["398"])), ("uncut",render(src,cfg.replace('10000','12000')))]:
    print(name,len(s),marker in s)
    for cap in [10500,12000]:
        print(cap, "reject" if len(s)>cap else "present" if marker in s else "absent")
print("Incomplete sections", [k for k,v in sections.items() if v not in decode(render(src))])
print("Individual complete", sum(v in decode(render(v)) for v in sections.values()))
for n in (9999,10000,10001):
    z=json.loads(render('A'*n))
    print(n,z.get('elided_chars','short branch'))
print("omitted ending",repr(src[5540:5674]))
print("tail starts",repr(src[5674:5740]))
# Same task, identical proposal placeholder, same single source and target section.
request = "What reaches the model along with my request, and does the order matter?"
for release in ("proposal", "review"):
    context = [request,render(src)]
    if release=="proposal":
        context.append(render(sections["398"]))
    before=any(marker in m for m in context)
    context.append("[fixed proposal]")
    if release=="review":
        context.append(render(sections["398"]))
    print(release, before, any(marker in m for m in context))
```

### Observed checks

| Check | Result |
|---|---|
| Threshold probe, 9,999 / 10,000 / 10,001 characters | Full output / split with 0 omitted / split with 1 omitted |
| Whole file through pinned template | 10,278 rendered characters. Source interval [5,000, 5,674) missing. Only #398 incomplete. |
| #398 alone | 1,094 source characters. 1,145 rendered. Marker present. |
| Individually supplied sections | 27 complete out of 27. No model grading. |
| Altered threshold control | 10,876 rendered. Rejected at artificial cap 10,500, accepted at 12,000. The replacement is exercised only below its new threshold. |
| Marker before proposal and before review | Early delivery gives true, true. Late delivery gives false, true. |

The marker tests exact phrase survival. Other clues to its meaning may survive. The review replay holds the proposal placeholder fixed. Changing delivery can change subsequent text in real runs. The two allowances are a synthetic downstream check in characters applied after actual rendering. They do not measure any service’s token limits. For a configurable real context size, verified that [llama.cpp CLI](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md) documents `--ctx-size`. No local inference comparison was run.

## 3. Evidence and conflicting findings

| Question group | Primary checks and limitations |
|---|---|
| #438, #439, #442, #455, #456 | [Anthropic’s engineering discussion](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents), [Codex loop](https://openai.com/index/unrolling-the-codex-agent-loop/), [Agent Skills](https://agentskills.io/specification) and the pinned functions above. The same project files can have different injection rules. |
| #398, #449, #450, #453, #454 | Early and late replay, [Liu et al.](https://aclanthology.org/2024.tacl-1.9.pdf) sections 2 and 5, [OpenAI authority rules](https://model-spec.openai.com/2026-10-29.html), [Claude Code hooks](https://code.claude.com/docs/en/hooks). Separated call chronology, placement inside the call and precedence. |
| #451, #457 | [Few-shot learning](https://arxiv.org/abs/2005.14165), [function schemas](https://developers.openai.com/api/docs/guides/function-calling) and hook denial examples. No extrapolation from type checks to correctness. |
| #505, #512, #504 | [Responses truncation](https://developers.openai.com/api/reference/python/resources/responses/methods/create), [Claude window rules](https://platform.claude.com/docs/en/build-with-claude/context-windows), [deferred tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool), [Responses compaction](https://developers.openai.com/api/docs/guides/compaction) and [Claude Code context](https://code.claude.com/docs/en/how-claude-code-works). An oversized input and generation exhausting remaining space are different events. |
| #431, #576, #577 | Crossed the observation variants with two allowances. In [RULER v1](https://arxiv.org/html/2404.06654v1) the model set differs from [v3, Table 3](https://arxiv.org/html/2404.06654v3). Used individual v3 rows and that table’s threshold. [Li et al. v2, Table 1](https://arxiv.org/html/2407.16833v2) compares full context and retrieval. Used direction of differences and exceptions, since the textual gaps do not match simple subtraction of displayed averages. |
| #586, #587, #589 | [Chroma’s terminology](https://www.trychroma.com/research/context-rot) checked against [CRE](https://arxiv.org/html/2605.23170v1) methods, Table 1, section 4.3 and limitations. Compared neutral and worked-example filler at the same length tier. Neutral filler and a second model provide counterexamples to a universal middle penalty. |
| #529, #590, #592 | [Subagents](https://code.claude.com/docs/en/sub-agents), [retrieval strategies](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) and [The Complexity Trap v3](https://arxiv.org/html/2508.21433v3), Table 1. The [earlier abstract](https://arxiv.org/html/2508.21433v1) and table disagree on the Qwen raw baseline. Used the revised paper’s labeled rows, uncertainty and significance marks. |
| #489, #458, #459 | Compared the saved trajectory against the adapter filtering path, [telemetry minimization](https://opentelemetry.io/docs/security/handling-sensitive-data/) and [agent evaluation guidance](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). Deterministic delivery results and a proposed repeated behavioral study are separate. |

## 4. Synthesis check

All 27 question IDs are covered. The implementation, specification and empirical evidence answer different questions. I inspected complete short implementation files and used full-text access to check relevant methods, results, exceptions and limitations in the papers. Longer references were read selectively, including targeted searches for `input tokens`, `strict mode`, `dropping items`, `permissionDecision`, `--ctx-size` and `data minimization`. Product documentation can change. The versioned studies do not certify present-day model performance.

The fixture is from the supplied commission. It does not reproduce separate chapter examples from #403, #404, #424 or #425. No proprietary provider internals, live model trials, latency or cost measurements were obtained here. The cost and performance data in the report come from the named papers.
