# Chapter 4 · The workshop

[Read the chapter](README.md) · [Original question #396](https://github.com/databiker/the-way-we-build/issues/396)

> Is the harness a layer between me and the model? Is GitHub a coding agent provider? Where do instructions and the power to act come from?

## Repeat the two reads

From a checkout of this branch, with Python 3.10 or later and the standard Unix `head` program, run the following command from the project root.

```sh
python3 book/chapters/04-the-workshop/replay.py
```

Compare [the program](replay.py) with [the recorded output](results.txt). It runs without a model, credentials or a network. It calls the same program with the same relative name from two directories, then supplies the absolute path to the root file from each. Both relative reads succeeded and the headings differed. Both absolute reads retrieved the book heading.

The replay also checks eight combinations of source, success and proposed first line. Three meet the rule. Five remain unverified, including a duplicate title in a temporary file, a failed read and a reference to a nonexistent read. A match in this exercise is an exact, nonempty line after removal of the line ending. This assumes fixed, trusted local files. The program assigns numbers to six reads and checks the cited record, including a request for a nonexistent seventh read. It cannot establish which evidence caused a model to answer. A system handling concurrent changes needs to bind the read and the accepted text to the same version.

## From research to the reader

We used the [existing investigation](https://github.com/databiker/the-way-we-build/pull/681) and the [shell check](research/445-execution-environment.md) at [7e61a13](https://github.com/databiker/the-way-we-build/tree/7e61a136dad369d6884774f349de34742f605ab7). Chapter 3 already traces an action. Here we ask which decisions the user, product and organization can change. Two successful reads isolate the starting directory, and a third file with the same heading demonstrates why checking the answer can miss a source error.

The MAI Code 2 sequence illustrates a documented configuration. We did not capture that session or run a model comparison for the chapter. The earlier research audits below used another model and answered a different question. The chapter ends where a project has to name its authoritative copy, leading to the proposed chapter on knowledge.

A reader of the first draft asked how to link the quotation to one particular read. We changed page 8 and the replay so that two records containing exactly the same heading give different verdicts when cited. The chapter proposes this as an application design. Copilot’s [event documentation](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/streaming-events#tool-execution-events) shows how its tool results correspond to requests. It does not imply that Copilot verifies citations for us.

## Illustrated edition

The [first reading copy](https://github.com/databiker/the-way-we-build/tree/b0d513703df88a2317e761c7098f165d0511d723/book/chapters/04-the-workshop) and [revised copy](https://github.com/databiker/the-way-we-build/tree/ac37b4aa7f309834830ea4ae779cb44c726f3171/book/chapters/04-the-workshop) use the shared book template. The ninth page holds the sources.

- [Technical and editorial checks](reviews/text.md) distinguished tool descriptions from execution and qualified automatic model selection.
- [Artwork review and original files](reviews/artwork.md) show why the press became a magnifying glass and where we added a return arrow.
- [Reader and independent grader](reviews/reader.md) record the four distinctions, the follow-up on supplier roles and the focused reread of page 8. One model reader cannot establish how a person will understand the chapter.
- [Acceptance](acceptance.json) binds the reviewed text, artwork, page design, replay, output and evidence. [Build and test the reader](../../../site/README.md#check-before-delivery) to inspect the pages together.

## Research index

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

The scores show no convincing gain on this question. Fewer writing sessions broke the tie in favor of the solo draft. We replaced the example shared by all three drafts with [the shell check in #445](research/445-execution-environment.md) and added a fallback model choice. The revision was unscored. We didn’t test what readers learned.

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
