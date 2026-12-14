# Understanding context

A model can draw on what it learned in training and what reaches it on the current call, but a file it can ask for may still be missing when it proposes a change. A larger window helps when needed evidence would otherwise be cut, so check the deciding call and test the resulting change before paying to send more material.

## Follow one request

> Fix the quantity column in `export.py` to match the current CSV contract.

Suppose the code contains `return str(qty or "")`. It writes an empty field for both zero and a missing quantity. The current contract in `docs/csv.md` says **Write missing quantities as NA. Write zero as 0.** A previous version allowed a blank field. Which version guided the first proposed fix?

The application receives the request. Its **harness** is the software that coordinates the model, files, tools and permissions. It selects instructions, conversation history, references and tools, puts them in order, checks space and sends a model request. The model can reply directly or request a tool. The harness decides whether to run the tool and what to send back. This repeats until an answer, interruption, error or limit ends the loop. A remote model can request a read that runs in a local workspace. [VS Code describes its context sources](https://code.visualstudio.com/docs/agents/concepts/context) and [OpenAI documents the function call loop](https://developers.openai.com/api/docs/guides/function-calling).

| State | What it means in this example | What could establish it |
| --- | --- | --- |
| Available | The permitted workspace contains the contract. | Check the file, version, tool access and permissions. |
| Retrieved | A read returned text from that version. | Inspect the result and line range. A search hit may show only a path. |
| Supplied or loaded | The model received the operative lines on the call that produced the proposal. | Check the assembled input, including retained state and any clipping. Mark hidden portions unknown. |
| Used | The decision depends on the rule. | Check the patch and tests, then change only the rule in a separate trial and check whether the patch follows it. A correct guess remains possible. |

A repository, connected service or skill directory can be available without its contents consuming input tokens. A listing, description or search snippet costs space if supplied. A user can also paste a rule directly, skipping the read. Saved chat history may outlast its inclusion in the input. [VS Code context guide](https://code.visualstudio.com/docs/agents/concepts/context)

### Before and after the read

This **reconstruction** follows the [Chat Completions message format](https://developers.openai.com/api/docs/guides/function-calling). The CSV task and all its messages are invented for this walkthrough. [#424](https://github.com/databiker/the-way-we-build/issues/424) and [#425](https://github.com/databiker/the-way-we-build/issues/425) ask how a submission leads to a tool request and a later result. No product session was recorded. Model and generation settings are omitted.

**Call 1** contains a standing instruction, the user's request, selected code and a tool definition. The contract text is absent.

```json
{
  "messages": [
    {"role":"developer","content":"Use the current CSV contract. Propose a patch for review."},
    {"role":"user","content":"Fix the quantity column in export.py to match the current CSV contract.\nSelected code from export.py: return str(qty or \"\")"}
  ],
  "tools": [{
    "type":"function",
    "function":{
      "name":"read_file",
      "description":"Read a text file in the workspace.",
      "parameters":{"type":"object","properties":{"path":{"type":"string"}},"required":["path"],"additionalProperties":false},
      "strict":true
    }
  }]
}
```

**Pause when the model asks to read.** The path tells us where it wants to look. It tells us nothing about the file's first line. Suppose permission is granted and the read succeeds. For **call 2**, the harness keeps the first two messages and appends this pair in order. The example label `read1` connects the request to its result.

```json
[
  {"role":"assistant","tool_calls":[{"id":"read1","type":"function","function":{"name":"read_file","arguments":"{\"path\":\"docs/csv.md\"}"}}]},
  {"role":"tool","tool_call_id":"read1","content":"docs/csv.md, current revision. Write missing quantities as NA. Write zero as 0."}
]
```

Now the model can propose `return "NA" if qty is None else str(qty)`. If the result instead says *permission denied*, call 2 can use that failure to request an approved excerpt. A missing file might prompt a repository search for the new path. A documentation lookup could explain Python's treatment of zero, but it cannot establish this project's CSV contract. Check the actual exported rows before calling the fix complete.

The user’s **prompt** states the task. Prompt engineering might add “Find the current contract, cite its revision and test zero separately.” **Context engineering** also determines which code is attached, when to fetch the contract, whether to retain an earlier draft and what survives the next call. A read is one loading mechanism. Assembly is the whole selection, ordering and budgeting process. [Anthropic’s account of context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

## Which decision could the rule change?

An autoregressive model assigns probabilities to the next token given its current input and the tokens already generated. A different rule can change the probability of writing `NA`, requesting a file or producing some other continuation. The changed continuation becomes part of the next decision. Ordinary prompting leaves the learned weights fixed. [Brown et al., 2020](https://arxiv.org/abs/2005.14165)

**Timing** asks which call has the rule. Try the comparison in [#398](https://github.com/databiker/the-way-we-build/issues/398) with writes disabled. Replay the same request, code, tool permissions, model and settings. Have the harness supply the exact same contract excerpt once, moving only its delivery time.

| Run | Call that drafts the patch | Call that reviews the patch |
| --- | --- | --- |
| Late | Draft without the excerpt. Save the proposal. | Supply the rule now. Ask for review and allow a revision. |
| Early | Supply the rule before drafting. Save the proposal. | Retain the rule and ask for the identical review. |

Which proposal could the supplied rule have influenced? Only the early run's first draft. Both reviews can use it. A later correction cannot change what the first draft said or undo an executed write. Score the drafts separately from the final revisions. Hold the preceding history fixed and let the drafts vary, since they are the outcome being measured.

**Position** asks where the rule sits inside one input. In a separate experiment, supply it before drafting every time. Move the same paragraph among the same reference passages, keeping their relative order, role and total token count fixed. Test beginning, middle and end. An API caller can arrange passages in a template and order permitted messages. Keep tool requests paired with their responses. An editor user can reorder their own text and choose attachments, but the harness may control where it inserts them. Check the resulting requests.

**Priority** asks which instruction should govern a conflict. Under the [OpenAI Model Spec](https://model-spec.openai.com/2026-10-29.html), developer instructions outrank user instructions. Tool results provide data by default. The developer can designate the contract as the source for CSV syntax without giving arbitrary instructions in that file authority over tool permissions. Moving a passage to the end does not promote it.

## Decide when to load evidence and when to block an action

- **At startup**, supply stable constraints, the work order and a short guide to where evidence lives. [Copilot skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) expose names and descriptions for discovery. Activation loads the instructions in `SKILL.md`. Supporting files are read when needed.
- **At the decision**, use a file path, search or explicit attachment to fetch the relevant section. This is just-in-time retrieval. It can avoid carrying obsolete examples through every call. It also adds opportunities for delay, failed access and incomplete search. Fetch a known essential rule up front if the very first decision needs it.
- **At a phase boundary**, require a successful read of the approved revision before dispatching the draft request. Stop or report the missing input if the read fails. In the [Copilot harness](https://code.visualstudio.com/docs/agent-customization/hooks), a `sessionStart` hook can add initial context, `postToolUse` can return `additionalContext`, and `preCompact` can preserve state.
- **Before a write**, remove write access during research or deny a covered edit through `preToolUse` with `{"permissionDecision":"deny"}`. Test every permitted write path and failure mode. Copilot command-hook timeouts can fall through to ordinary permissions. For a hard requirement, make the sole write service reject unapproved changes. A read gate proves a read occurred. A [strict function schema](https://developers.openai.com/api/docs/guides/function-calling) constrains argument shape. Only a check of exported values tests this CSV rule.

**Tool selection also uses space.** An external router can filter tools before the model sees them. For model selection, loaded names, descriptions and parameter schemas cost input tokens even for tools never called. Generated calls and returned results use additional tokens. [Anthropic’s tool table](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) lists 497 extra system-prompt tokens for Claude Sonnet 4.6 with at least one tool and automatic selection, before schemas and results. That figure applies to the prompt as a whole.

With [Claude’s built-in tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool), the application can transmit all definitions while Claude initially sees only search and nondeferred tools. [OpenAI Responses tool search](https://developers.openai.com/api/docs/guides/tools-tool-search) can leave an individual deferred function’s name and description visible and append the full definition after discovery. A network capture can therefore overstate what the model saw. Discovery still leaves the separate decision to call the tool.

## Would more room help?

A token is a unit of encoded input or output. A word can span several tokens. Where input and generation share a window, reserve space for the full answer, including any reasoning counted toward generation. Separate input and output caps can also apply. Check [model limits](https://developers.openai.com/api/docs/guides/conversation-state) and [token counts](https://developers.openai.com/api/docs/guides/token-counting) for the selected API.

**Read the meter one call at a time.** Suppose successive calls include 8,000 then 9,000 input tokens, with the first 8,000 repeated. Their cumulative input is 17,000. The second input occupies 9,000. This explains how the cumulative figure in [#403](https://github.com/databiker/the-way-we-build/issues/403) could exceed 272K. A session's 17.5M input tokens cannot tell you which lines are in the current request. In [OpenAI Responses usage](https://developers.openai.com/api/reference/resources/responses/methods/create), cached input and reasoning output are breakdowns of totals. [Claude](https://platform.claude.com/docs/en/build-with-claude/context-windows) splits input into ordinary, cache-read and cache-creation counts. Add those three for its input occupancy. Cache reuse still takes space.

### Change capacity first, then change the input

For [#431](https://github.com/databiker/the-way-we-build/issues/431), keep the request, contract revision, model, output allowance and all other settings fixed. Disable extra retrieval during this comparison. Use a supported [VS Code model size control](https://code.visualstudio.com/updates/v1_142#_redesigned-model-picker) or a local model with [Ollama’s `num_ctx`](https://docs.ollama.com/faq). If increasing the limit switches models, record a combined change and avoid attributing any gain to capacity alone.

Here is an arithmetic example. Assume 1,536 other input tokens, a 1,024-token output reserve and a 7,168-token contract with the rule on the last page. The cells show remaining room under this budget. They are **not measured model results**.

| Contract selected for the draft | 8,192-token limit | 16,384-token limit |
| --- | ---: | ---: |
| None | 5,632 spare, rule absent | 13,824 spare, rule absent |
| Same first 5,632 tokens | 0 spare, rule absent | 8,192 spare, rule absent |
| Same 512-token excerpt containing rule | 5,120 spare, rule included | 13,312 spare, rule included |
| Full contract | Exceeds budget by 1,536 | 6,656 spare, rule included |

Read across the first two rows. What can more room do for a missing source or a tool that always returns the same prefix? Check the read limit first. Read down the smaller window's column and try the specific excerpt. If the fix needs exceptions scattered across the whole contract, try the larger window with the full source. Compare the excerpt and full source at the larger size. Mark a rejected request as rejected. If the harness silently shortens it, record exactly what survived. Neither case is a clean comparison of identical full inputs.

## What experiments tell us about using that space

A **window** is a limit. Define **effective capacity** for a particular job as the tested lengths and placements where the model still meets a chosen quality target. Three experiments show why this needs a task and a measure.

| Experiment | Measured result | What the comparison supports |
| --- | --- | --- |
| [Lost in the Middle, Fig. 5 and Table 1](https://aclanthology.org/2024.tacl-1.9.pdf#page=5) moved one answer passage among distractors on 2,655 questions. | GPT-3.5-Turbo scored 88.3% with the answer passage alone and 56.1% with no documents. Its worst position among 20 documents fell below 56.1%. | At a fixed document count, the ends often worked better than the middle. Adding one useful passage and adding a collection are different interventions. |
| [RULER, Table 3](https://arxiv.org/pdf/2404.06654#page=7) used 500 examples per task and length across 13 tasks. | At 4K and 128K, mean recall-based scores were 96.6% and 81.2% for GPT-4 preview, 96.7% and 94.4% for Gemini 1.5 Pro. GPT-4 got 100% on [simple passkey retrieval](https://arxiv.org/pdf/2404.06654#page=24) at all six lengths. | Finding a key can stay easy while combining evidence gets harder. The authors chose an 85.6% reference score. It is not a physical limit. |
| [Du et al., Tables 6–8](https://aclanthology.org/2025.findings-emnlp.1264.pdf#page=16) varied padding in HumanEval coding tasks for Llama 3.1 8B Instruct. | Coding accuracy started at 57.3%. With 7,500 intervening essay tokens it fell 20.1 percentage points. Exact repetition fell only 1 point from 100% in a separate test. The same number of whitespace tokens cost 12.2 points between specification and instruction, or 7.9 points before both. | Length, content and placement can each matter. Repeating the specification in another call does not establish how the model solved the problem. [Table 2](https://aclanthology.org/2025.findings-emnlp.1264.pdf#page=6) shows no drop for GPT-4o at 7,500 or 15,000 intervening whitespace tokens on this task. |

**Context rot** describes observed deterioration as input grows. [Chroma’s technical report](https://www.trychroma.com/research/context-rot) tested zero, one and four plausible distractors around a target fact. Some distractors caused more trouble than others. The test used one selected target per topic. It cannot predict the failure rate for a repository. An obsolete contract can also cause an error in a very short request. That is a freshness problem.

**Context pollution** is informal shorthand for avoidable clutter or misleading material. Repeated build logs consume room. An outdated CSV example can offer a competing answer. Test those effects separately by replacing the outdated example with equally long unrelated text, then removing that text. These studies altered inputs. They do not show that simply selecting a larger unused window harms performance.

## When the conversation fills

The application may compact early, the provider may reject input, or generation may stop. Check the status and the next request before diagnosing a model error.

- [OpenAI Responses](https://developers.openai.com/api/reference/resources/responses/methods/create) documents an HTTP 400 for oversized input under its default policy. Its deprecated `truncation` option describes `auto` dropping earlier items. Some models reserve their maximum output allowance.
- [Claude Messages](https://platform.claude.com/docs/en/build-with-claude/context-windows) rejects oversized input. On Claude 4.5 and newer, valid input plus a requested maximum that exceeds the window can still be accepted. If generation reaches the window, the stop reason is `model_context_window_exceeded`.
- [VS Code sessions](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions) can summarize older history automatically or through `/compact`. [Claude compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) uses a model-written summary. [OpenAI’s standalone compaction](https://developers.openai.com/api/docs/guides/compaction) needs input that still fits and returns a window with an opaque encrypted item and potentially other retained items. Pass that returned window on intact.

**Compression** covers several ways of representing evidence more briefly. A summary can preserve a decision but lose an exception. Selecting only a relevant passage preserves its wording but can omit a cross-reference. [LongLLMLingua](https://aclanthology.org/2024.acl-long.91.pdf#page=4) also scores individual tokens for removal. Keep exact literals and their sources available for a fresh read.

**Isolation** puts a separate task in another context. Give a [subagent](https://code.visualstudio.com/docs/agents/run/subagents) read access, a contract revision and a request to return the exact clause and exceptions. Its intermediate search results can stay out of the main input. Count the extra calls and check the handoff for omissions. Separate conversations can still edit the same files.

Try [#404](https://github.com/databiker/the-way-we-build/issues/404) with a copy of the fixture. Compare a compacted conversation, a fresh chat with a short handoff and a fresh read. Test missing and zero. Then change only the authoritative missing marker from `NA` to `NULL` and repeat. Record whether each route reread the source and which value the code emits. A summary may preserve the old rule perfectly and still produce the wrong result.

## Verify the change

1. **Capture the deciding calls.** In supported VS Code sessions, enable logging before reproduction. Use [Agent Debug Logs and Chat Debug](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view) for the event sequence and available request detail. Compare roles, order, activated skills, tool definitions, read ranges, returned text, revision, compaction boundaries, usage and stop reasons. For a custom harness, log the assembled request just before sending and match it to the response. A client may miss [provider-added messages](https://model-spec.openai.com/2026-10-29.html). Redact credentials and private content before storage, restrict access and expire traces when the test ends.
2. **Run paired trials.** Start with the normal workflow. Choose representative work orders, including renamed files, conflicting examples and multi-file changes. Reset the workspace for each run. Alternate or randomize run order. Pin the model version, tools, permissions and generation settings. Repeat each condition on each task. Change timing, position or selection in separate experiments.
3. **Grade outcomes.** Check exported rows for missing, zero and ordinary values, verify the diff stayed in scope and run regression tests. Score first draft and final success separately. Record failed reads, omitted evidence, ignored rules and blocked writes independently. A claimed success is weak evidence compared with [the resulting environment](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).
4. **Make the decision.** Report successes over attempts, average paired change across work orders and a 95% interval from resampling whole work orders with their repeats together. Include regressions, elapsed time, tool calls, tokens and actual cost when measured. If the interval includes both material harm and useful gain, collect more distinct tasks. If early delivery fixes drafts but edits still bypass review, fix the write gate separately.

## Unresolved

The example has no captured agent requests or measured speed, charges or patch success. Published results cover particular models and tasks. They leave the best placement and useful length for this workflow open. Neither the meter in [#403](https://github.com/databiker/the-way-we-build/issues/403) nor the visible transcript establishes the exact contents of a private call, the meaning of unlabeled colors or a bill.
