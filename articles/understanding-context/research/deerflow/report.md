# Understanding context

Independent research · 14 December 2026 · DeerFlow Deep Research

A coding agent can read a file successfully and still leave out the exact instruction you need. I tested this with the [27 questions for this investigation](../input.md). A real mini-SWE-agent template retained the beginning and end of the file. **The one section it split was the question about when to supply information.** The instruction to move a rule earlier disappeared in the gap.

The first diagnostic question is therefore concrete. In the call that proposed the change, where is the rule? If the tool never looked for it, change retrieval. If a formatter discarded it, change what the tool returns. If the complete evidence exceeded the admission limit, try a larger budget or a smaller selection. If it was present, test whether it affected the decision.

## Follow one request through the harness

Use the question from [#398](https://github.com/databiker/the-way-we-build/issues/398) as the work order.

> What reaches the model along with my request, and does the order matter?

Suppose the agent consults the source brief to prepare an answer. Four different claims are possible.

| Claim | Evidence for this case | What remains open |
|---|---|---|
| Available | A permitted read can reach the brief. | Whether anything requested it. |
| Retrieved | The test read produced all 10,674 characters. | Which parts survived formatting. |
| Supplied | The tool message contains the beginning, end and a warning. | What the downstream service actually placed in model input. |
| Used | A controlled change in the rule alters proposals in the predicted direction across trials. | The model’s internal route to that behavior. |

Here **loaded context** means the information conditioning a particular inference. A capture at an API boundary establishes what the client sent. A provider can expand references, apply templates, defer tools or trim state. A trace at one boundary cannot settle all four claims. Correct answers can come from prior training or another clue. Even this brief’s introduction mentions delivery time separately.

A prompt can mean the whole prepared input. Here the user prompt is the work order above. Adding “find the section headed #398 and check its reader exercise before drafting” is prompt engineering. Choosing how to locate the section, when to send it, how to label it, what to keep across turns and what to verify is [context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). The harness is the software doing that work around the model. Each read loads a piece. Assembly decides which pieces, instructions, tools and earlier messages make the next request, in what order and within what budget.

### What the code actually does

I traced [mini-SWE-agent at 04d809c](https://github.com/SWE-agent/mini-swe-agent/commit/04d809ceab9df28f9adaed044884180159172930). The following is a reconstruction of the base agent with the `mini.yaml` templates, a local read and the LiteLLM tool-calling adapter. The template results below were executed separately. No live inference or provider traffic was captured.

1. [The agent](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/default.py#L88-L157) renders system and user templates and queries the model with the accumulated messages. The [templates](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L1-L50) add a workflow, command requirements and system information around the task. The [adapter](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/litellm_model.py#L64-L85) passes messages and a Bash function definition to LiteLLM.
2. Suppose the assistant asks to read the brief. The [parser](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L30-L76) checks the requested function and command argument. The [local environment](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/environments/local.py#L24-L43) returns output and status. The [formatter](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L79-L112) renders a tool message linked to the request and also records raw output in `extra`.
3. On the next query the adapter strips `extra`. The trajectory can therefore contain the very text that the model-facing content omitted. The [agent’s step, time and spending checks](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/default.py#L130-L151) are separate from the [observation length rule](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L111-L128).

A shortened view of the structure at the adapter follows. The second call keeps the first two messages and adds the last two. Angle brackets stand for omitted data. Both calls advertise the tool.

```json
{
  "tools": [{"type":"function","function":{"name":"bash","parameters":{"type":"object","properties":{"command":{"type":"string"}},"required":["command"]}}}],
  "messages": [
    {"role":"system","content":"<computer assistant instruction>"},
    {"role":"user","content":"<work order and workflow>"},
    {"role":"assistant","tool_calls":[{"id":"read1","type":"function","function":{"name":"bash","arguments":"{\"command\":\"cat input.md\"}"}}]},
    {"role":"tool","tool_call_id":"read1","content":"<JSON with returncode, output_head, output_tail, elided_chars and warning>"}
  ]
}
```

The first call can choose a read without seeing the file’s body. The second can use what survived. A further targeted read could supply the missing passage on another call. A product may also inject material before the first call. [OpenAI’s January 2026 Codex account](https://openai.com/index/unrolling-the-codex-agent-loop/) describes project instruction discovery and skill listings. The [Agent Skills specification](https://agentskills.io/specification#progressive-disclosure) separates startup names and descriptions, activated instructions and later references. A catalog entry can cost tokens while the rest of the directory costs none. The same goes for a database reachable through a tool. None of these conventions establishes what a different coding agent did in your session.

## A bigger window and a better read answer different questions

The [pinned template](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L111-L128) uses character counts. Below 10,000 it includes the full output. At 10,000 or more it retains the first and last 5,000. Reading the entire brief elided **674 characters**, starting at zero-based offset 5,000. The tail resumed with “ything else fixed”. Reading only #398 returned its entire 1,094 characters. Across the brief, 26 of 27 sections survived intact together and all 27 survived when read individually. Separate reads require knowing which section to select or paying for more retrievals.

I then varied two things independently. The underlying file and question stayed fixed. Rows change the supplied observation. Columns change a downstream fit check for **that observation alone**, with the rest of the request held outside the allowance. The test asks whether the whole phrase “Move the rule earlier, hold everything else fixed” survives.

| Observation supplied | Rendered characters | 10,500-character allowance | 12,000-character allowance |
|---|---:|---|---|
| No read | 0 | Absent | Absent |
| Whole-file read through pinned formatter | 10,278 | Absent | Absent |
| Targeted #398 read through pinned formatter | 1,145 | Present | Present |
| Whole-file read with clipping threshold raised for this test | 10,876 | Rejected | Present |

Only the last row benefits from more room. The source length differs from the rendered length because the wrapper adds fields and escapes characters. **These allowances are artificial.** The [replay](log.md) measures deterministic delivery only. It supplies no measurements of model accuracy, token usage, cost or speed.

For a real capacity comparison use a serving configuration that exposes a limit, such as [llama.cpp’s `--ctx-size`](https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md). Fix the build, weights, tokenizer, prompt template, decoding, output reserve and source revision. Verify the actual accepted sizes. Replay byte-identical requests at two supported sizes, first one that fits both, then one requiring the larger size. At each size repeat with the missing, clipped, targeted and complete source. Record rejection or actual trimming separately from wrong answers. If switching size changes models or hidden assembly, report the combined product change. A larger maximum alone cannot recover a missing read.

## Before, near and above mean different things

**Timing.** Use the same request, the same clipped read and the same additional #398 excerpt. In one replay release the excerpt before proposing a change to the answer. In the other release it only after that proposal, before review. Hold the proposal text fixed for the replay. The phrase is present at proposal and review in the early condition, and only at review in the late condition. Which decision could the late rule change? It can guide revision or rejection. An executed write needs an explicit correction. To test behavior, let proposals vary in fresh runs and score whether the first proposal includes the timing comparison. Measure repairs separately.

**Position.** Within one request, move the same passage among the beginning, middle and end of a same-role evidence block. Keep the other contents and total token count fixed. This tests placement while holding delivery time fixed. An API client can order its own messages, sort evidence, select templates and keep call/result pairs together. A hosted interface might only allow attaching a file or choosing the next message. Its system prefix, provider serialization and internal trimming may be inaccessible. Front-loading unrelated logs can displace later evidence, create competing examples and increase input processing.

**Authority.** [OpenAI’s published Model Spec](https://model-spec.openai.com/2026-10-29.html#follow-all-applicable-instructions) gives developer instructions priority over conflicting user instructions and treats tool data as having no authority by default unless delegated. A later line in a file does not acquire developer authority through proximity. This describes intended behavior for that system. It supplies no guarantee of compliance.

At fixed weights, the probability of the next token depends on the input and the tokens already generated. A new constraint can change a tool choice, which changes the next observation and the rest of the trajectory. [Few-shot experiments](https://arxiv.org/abs/2005.14165) illustrate adaptation through input without training updates. To enforce a workflow, withhold write access during research and have a trusted executor check the exact candidate against tests and required approvals. A [Claude Code PreToolUse hook](https://code.claude.com/docs/en/hooks#pretooluse) can deny a matched invocation. Cover alternative write paths too. A [strict function schema](https://developers.openai.com/api/docs/guides/function-calling#strict-mode) constrains argument shape. A valid path string can still designate the wrong file. A mandatory read proves delivery at the checked boundary, never understanding.

## What longer inputs actually change

A nominal window defines a limit. Effective capacity is the range over which a specific workload meets a chosen quality threshold. Finding a string, combining two distant facts, applying an exception and obeying an instruction require different tests.

| Evidence | Result | Interpretation |
|---|---|---|
| [Lost in the Middle, sections 2 and 5](https://aclanthology.org/2024.tacl-1.9.pdf) | Moving the answer-bearing document often hurt multi-document QA in the middle. GPT-3.5-Turbo and its 16K counterpart had nearly overlapping curves where the 10- and 20-document inputs fit both. | More room gave little advantage on those fitting inputs. The comparison involved related model versions, so it cannot isolate a runtime limit. |
| [RULER v3, Table 3](https://arxiv.org/html/2404.06654v3) | Across 13 synthetic tasks the authors used 85.6% as their cutoff. GPT-4 scored 87.0 at 64K and 81.2 at 128K. Gemini-1.5-Pro scored 94.4 at 128K. | A cutoff is an evaluator’s choice. Neither model’s result specifies a safe coding limit. |
| [Zhang et al., 2026 preprint, Table 1 and section 4.3](https://arxiv.org/html/2605.23170v1) | At the 64K tier, MiMo-v2-Flash scored 96% at the end and 8% in the middle on GSM8K with worked examples as filler. With neutral filler the middle led by two points. GLM-5.1 also showed a two-point middle advantage with worked examples. | Filler, position and model interact. With 50 examples per condition, small differences are uncertain. These are math tasks. |
| [Li et al., Table 1](https://arxiv.org/html/2407.16833v2) | Across nine datasets, long input beat Contriever-based retrieval on average for each of three models. Retrieval won on two very long tasks for the 16K GPT-3.5-Turbo. | Keeping more source material can preserve evidence a retriever misses. This comparison also changes supplied material. |

[Context rot](https://www.trychroma.com/research/context-rot) is a name for measured deterioration as inputs grow. It differs from stale knowledge or an obsolete policy. *Context pollution* is informal shorthand for redundant, misleading, conflicting or irrelevant material. Repeated logs take space even when harmless. A plausible outdated example can actively mislead. To separate these effects, vary length using neutral filler, then substitute competing examples at matched length and position. A passage physically cut out by a formatter is a delivery failure. Calling that “rot” would point to the wrong fix.

## Manage the next call

Budget the instructions, tool definitions, selected history, task, retrieved material and result wrappers. Reserve generation room, including reasoning where the model counts it, and check separate input and output caps. The tokenizer and protocol matter. Characters in a tool template cannot be converted reliably with a single universal multiplier.

- **Tool selection.** [OpenAI function definitions](https://developers.openai.com/api/docs/guides/function-calling) loaded for inference count as input even when unused. Generated arguments consume output and returned results can consume later input. [Anthropic tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool) lets the request carry deferred schemas that enter model context only upon discovery. Discovery itself needs a tool and an interaction.
- **Overflow.** The [Responses API](https://developers.openai.com/api/reference/python/resources/responses/methods/create) defaults to a 400 error for oversized input with truncation disabled. Automatic truncation can drop early items. [Claude’s context guide](https://platform.claude.com/docs/en/build-with-claude/context-windows) describes a different case for Claude 4.5 and newer. If input fits but input plus requested generation exceeds the window, generation may stop with `model_context_window_exceeded`. Check the stop reason before accepting a partial answer.
- **Retrieval.** Load stable constraints at initialization. Keep paths and short descriptions until a specific decision requires the evidence. Search headings, read the relevant range, then fetch linked exceptions before drafting. Gate the next phase on a verified source revision if omission matters. Deferred discovery can miss a source or add round trips.
- **Compression and compaction.** Selective retrieval avoids loading everything. Masking replaces older observations with placeholders. Summarization rewrites them and can erase qualifications. Compaction reorganizes working history at a threshold or explicit checkpoint. [Claude Code](https://code.claude.com/docs/en/how-claude-code-works#the-context-window) describes automatic compaction. [OpenAI Responses](https://developers.openai.com/api/docs/guides/compaction) supports an opaque encrypted compaction item. Preserve source pointers, decisions, exact constraints and unresolved checks externally. Reopen originals after a boundary and test a continuation that depends on an exception.
- **Isolation.** A [Claude Code subagent](https://code.claude.com/docs/en/sub-agents) can explore in a separate context and return a summary. Transfer the scope, revision and constraints explicitly, then require evidence references back. Check inherited permissions and shared files. A separate conversation does not isolate writes. Duplicate setup, extra calls and omissions in the handoff are real tradeoffs.

There is practical evidence for testing simple reductions first. In [The Complexity Trap, v3, Table 1](https://arxiv.org/html/2508.21433v3), SWE-agent on SWE-bench Verified with Qwen3-Coder 480B went from $1.29 to $0.61 per instance under observation masking. Solve rates were 53.4% and 54.8%, with no significant gain marked. For Gemini 2.5 Flash with thinking, masking reduced costs and the reported solve rate fell from 40.4% to 36.4%. Those estimates belong to that experiment, a different harness from the mini-SWE-agent template tested here.

## Verify the change before adopting it

Capture a sanitized record immediately before each model call and compare it to what retrieval returned. Include model and harness versions, roles in order, source revision and ranges, rendered lengths, skill activation, loaded versus deferred tools, paired results, trimming and summary boundaries, usage, stop reason and resulting action. Record the provider’s usage fields separately from local estimates. A screenshot, a transcript containing raw tool output or a total token count cannot prove an exact passage survived. Use harmless test markers. [Minimize telemetry](https://opentelemetry.io/docs/security/handling-sensitive-data/), redact secrets before persistence, restrict access and expire samples promptly.

For the next experiment, preselect representative work orders covering single-file rules, cross-file exceptions, long logs and tasks where no special rule applies. Freeze snapshots, tool permissions, decoding and test graders. Use the current read as baseline. Change only whole-file versus targeted retrieval, then test timing and position in separate runs. Alternate condition order, reset state and repeat each condition per work order. Include unsuccessful reads and rejected requests in the denominator.

Score exact delivery, first-proposal compliance, final task success against tests, introduced regressions, extra calls, token charges and end-to-end time separately. Review failures blind to condition. Report paired differences with 95% intervals resampling work orders together with their repeats. Keep a held-out set for confirming changes. [Anthropic’s evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains why transcripts and actual outcomes need separate grading.

For this brief the defensible first change is a targeted read of #398 before proposing an answer. It restored the missing comparison in the measured formatter. Whether that improves the published answer remains an empirical question.
