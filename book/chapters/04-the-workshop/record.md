# Which lines reach a task brief?

[Is a skill part of a harness?](https://github.com/databiker/the-way-we-build/issues/560) We traced one handoff. The controller is the agent assigning work. The [Superpowers v7.1.0 skill](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md#L202-L220) tells it to choose a task, run a helper and ask a new agent to read the resulting file first.

Bash runs [`task-brief`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/task-brief). It calls [`sdd-workspace`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace) to prepare a directory for briefs in the current Git working tree. It then uses `awk` to select the plan header and the requested task. The harness, the software running the session, starts the new agent separately.

## What ran in the pilot

Three researchers in Codex investigated [execution environments](research/445-execution-environment.md), [switching models](research/557-switching-models.md) and [skills](research/560-skill-and-harness.md) in parallel. They had Bash. Copilot CLI was absent from their `PATH`. The controller used the unmodified Superpowers scripts to prepare separate briefs for the [synthesis](synthesis/396-the-workshop.md) and this record.

Later the controller ran [`copilot skill list --json`](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#managing-skills-non-interactively) in a disposable project copy on Linux with an empty temporary home. Copilot CLI 1.0.126 listed **2** enabled project skills initially, **17** after linking `.agents/skills/superpowers` to the upstream `skills/` directory and **2** again after removing the symbolic link. All 15 additions matched upstream skills. This measured discovery. There was no Copilot model call or script approval test.

## Repeat the file check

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

## What remains open

Both tasks remained readable in `plan.md`. To limit what an agent can read, check file access separately. In a live session, Copilot CLI [chooses which tools to offer and checks permission to run them](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools). It can supply other context or [summarize a result](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management). A local file reveals neither the complete private request nor which server handled it.

**Which lines reached the next model call?** In a controlled session that exposes the outgoing request, compare it with the first brief after the agent reads it. Check for the shared rule, the atlas instruction and any mention of the glossary.
