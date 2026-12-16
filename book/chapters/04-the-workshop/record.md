# Chapter 4 · The workshop

[What is a harness? (#396)](synthesis/396-the-workshop.md) **A tool can read the wrong README successfully.** Check the path and result before crediting the model with a better answer.

These reviews link to one note for each of the 23 related questions in the [proposed issue map (#672)](https://github.com/databiker/the-way-we-build/pull/672).

- [What gives a session a new ability?](synthesis/application.md) · 8 notes
- [How can a successful read miss the right file?](synthesis/execution.md) · 7 notes
- [Where should the next reliability check live?](synthesis/extension.md) · 8 notes

## Expanded research · December 15, 2026 (Pacific)

We added 20 independent Codex investigations to the pilot’s three. Three analysts independently applied the book’s [Knowledge Synthesis](https://github.com/databiker/the-way-we-build/blob/ba5b33a6bf22a4c044d1190919f9cd0b6c676bf0/.github/skills/knowledge-synthesis/SKILL.md) method. [#481](research/481-agent-scaffold.md), [#556](research/556-model-and-harness.md) and [#561](research/561-build-your-own.md) draw on the same SWE-agent experiment. We count it once.

In [#375](research/375-imported-settings.md#which-server-url-reached-the-lock-file), the reference said the first imported server URL would win. Conflicting compiler code prompted us to reverse two direct imports. With `gh-aw` v1.4.13, the **last import** supplied the URL in both lock files. No workflow ran.

### Choosing the answer

Three writers started fresh with the same questions, access to public sources and a 720-word limit. Three independent model reviewers scored anonymous drafts in rotated order.

- Solo · **30/30**
- With all 23 notes · **29/30**
- With the three reviews and access to the notes · **30/30**

Two reviewers gave every draft full marks. The third flagged limited access to one suggested model.

The scores show no convincing gain on this question. Fewer writing sessions broke the tie in favor of the solo draft. We replaced the example all three drew from the issue history with [the shell check in #445](research/445-execution-environment.md) and added a fallback model choice. The revision was unscored. We didn’t test what readers learned.

### Checking claims

A separate read-only audit used Copilot CLI 1.0.126 and `gpt-6-luna` on [23 notes frozen before the compiler check](https://github.com/databiker/the-way-we-build/tree/6622bb2bf21f1470fe518d78ba15ba5784971bc9/book/chapters/04-the-workshop/research). Each round covered the same 23 claims in four batches, one claim per note. We reversed the order of solo and team runs in round two. Each of eight coordinators invoked [Dispatching Parallel Agents](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/dispatching-parallel-agents/SKILL.md) and assigned one `explore` worker per claim. All 46 workers finished.

We checked each label against a key. Did the note support the claim (S), contradict it (R) or leave it unresolved (U)? A strict pass also required 4–12 words quoted verbatim from the raw Markdown. This test didn’t judge whether the quote supported the label.

| Sessions | Correct labels | Strict passes | Model calls | AI credits | Summed time |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8 solo | 46/46 | 43/46 | 17 | 1.157 | 82.22 s |
| 8 with workers | 44/46 | 32/46 | 145 | 2.287 | 141.44 s |

Totals exclude warmup. On [#443](research/443-agent-definition.md) and [#559](research/559-building-or-extending.md), workers contradicted their own quotes. Coordinators relayed the labels as instructed.

For fixed checks like these, start with a single pass, verify selected claims and investigate gaps individually. See [PR #681](https://github.com/databiker/the-way-we-build/pull/681) for the methods, detailed results and three original drafts.

## Earlier pilot · December 15, 2026 (Pacific)

### Which lines reach a task brief?

[Is a skill part of a harness?](https://github.com/databiker/the-way-we-build/issues/560) We traced one handoff. The controller is the agent assigning work. The [Superpowers v7.1.0 skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md#L202-L220) tells it to choose a task, run a helper and ask a new agent to read the resulting file first.

Bash runs [`task-brief`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/task-brief). It calls [`sdd-workspace`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace) to prepare a directory for briefs in the current Git working tree. It then uses `awk` to select the plan header and the requested task. The harness, the software running the session, starts the new agent separately.

### What ran in the pilot

Three researchers in Codex investigated [execution environments](research/445-execution-environment.md), [switching models](research/557-switching-models.md) and [skills](research/560-skill-and-harness.md) in parallel. They had Bash. Copilot CLI was absent from their `PATH`. The controller used the unmodified Superpowers scripts to prepare separate briefs for the [pilot synthesis](https://github.com/databiker/the-way-we-build/blob/4ae4b2464ba3501ea0df614939de7a85b6dcbb39/book/chapters/04-the-workshop/synthesis/396-the-workshop.md) and the original record.

In that earlier session the controller ran [`copilot skill list --json`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#managing-skills-non-interactively) in a disposable project copy on Linux with an empty temporary home. Copilot CLI 1.0.126 listed **2** enabled project skills initially, **17** after linking `.agents/skills/superpowers` to the upstream `skills/` directory and **2** again after removing the symbolic link. All 15 additions matched upstream skills. This pilot check measured skill discovery only. It made no Copilot model calls and tested no script approvals.

### Repeat the file check

Start in an empty directory with Bash, Git and standard Unix utilities. For an offline run, replace the URL with the path to a local clone containing the pinned commit. This check needs no model or credentials.

```bash
(
set -eu
git clone -q --no-checkout https://github.com/obra/superpowers.git upstream
git -C upstream checkout -q --detach 522986dabe61efd8bee711a6ffe30df679cf6195
brief="$PWD/upstream/skills/subagent-driven-development/scripts/task-brief"
git init -q book
cd book
cat > plan.md <<'PLAN'
## Global Constraints
Keep the original file.
### Task 1
Index the atlas.
### Task 2
Proofread the glossary.
PLAN
for n in 1 2
do
  bash "$brief" plan.md "$n"
  cat ".superpowers/sdd/plan/task-$n-brief.md"
done
)
```

Both files had 11 lines and included `Keep the original file.`

| Brief | Present | Absent |
| --- | --- | --- |
| `task-1-brief.md` | `Index the atlas.` | `Proofread the glossary.` |
| `task-2-brief.md` | `Proofread the glossary.` | `Index the atlas.` |

### What the file check leaves open

Both tasks remained readable in `plan.md`. To limit what an agent can read, check file access separately. In a live session, Copilot CLI [chooses which tools to offer and checks permission to run them](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools). It can supply other context or [summarize a result](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management). A local file reveals neither the complete private request nor which server handled it.

**Which lines reached the next model call?** In a controlled session that exposes the outgoing request, compare it with the first brief after the agent reads it. Check for the shared rule, the atlas instruction and any mention of the glossary.
