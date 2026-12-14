# Can you trust a green check?

[The field guide](../) · [Issue T-17](ISSUE.md) · [Team contracts](starter/rules.md) · [Starter implementation](starter/handlers.py)

Support staff paste a title into a ticket. The stored title breaks the layout on creation and after an edit. A colleague suggests fixing every place that uses the same code. You decide which change to accept.

Begin with one local work order. The goal is a repeatable route from a report to an independently reviewed change, including the cases where the right answer is to leave the code alone. Use your choice of coding assistant or work through the maintainer’s decisions by hand.

## First five minutes

The copy commands use a POSIX shell, Python 3.10 or later and Git 2.28 or later. The lab uses the standard library. From the root of this repository, copy **only** the issue, the starter and the lab into an empty practice directory. Leave the worked review out of the worker’s context.

```sh
book_root=$PWD
practice=$(mktemp -d)
cp -R curriculum/project/starter curriculum/project/ISSUE.md curriculum/project/lab.py "$practice/"
cd "$practice"
git init -q -b main
git add ISSUE.md starter lab.py
git -c user.name="Practice maintainer" -c user.email="practice@example.invalid" commit -qm "Starting application"
base=$(git rev-parse HEAD)
git switch -c work/T-17
python3 -B lab.py smoke
python3 -B lab.py scan
# Before seeing the cases, predict both forms and the label for your own input.
python3 -B lab.py check
```

The last command intentionally exits with code 1 on the starter. It prints the exact inputs, actual results and expected results. The smoke test passes. The lab checks the string that leaves each handler. The layout complaint comes from the user report. There is no UI test here. Would the maintainer be right to close T-17?

The scanner compares Python function bodies after replacing the name of one parameter. It is a small reproduction of a [trial in our scanner guide](../../guides/when-does-matching-code-belong-together/). GitHub Next’s [Duplicate Code Detector](https://github.com/githubnext/agentics/blob/main/workflows/duplicate-code-detector.md) uses different tools and can propose issues. Extending a candidate through implementation and review is our exercise. No GitHub integration is installed by these commands.

## Build the route in three passes

A commit is a recorded revision. A branch is a name that can move to a newer revision. A pull request, or PR, asks someone to review a proposed change between revisions. The local version uses the same diff and review decision without posting anything. The event names below describe a possible hosted version.

### 1 · Investigate a complaint

**Theory.** Matching bodies identify candidates. Ownership determines which behaviors have to change together. Read [why the scanner needs judgment](../../guides/when-does-matching-code-belong-together/) and [what a file read can establish](../../guides/how-does-an-ai-agent-read-a-file/).

1. Write down one new pasted title and the three expected strings before reading the nine examples. Keep this probe separate from the supplied lab. Save the starting revision with `git rev-parse HEAD`. Record what the smoke run misses and one other team's behavior that must be protected.
2. Give the worker the local [issue](ISSUE.md). Ask it to name the governing rule for each match before editing. Choose whether to use one helper or independent implementations. Defend that choice against a future change of owner.
3. Decide which operations should be deterministic, which require the worker’s judgment and which belong to a reviewer. If a contract is missing, ask its owner before proceeding.

**Transition.** A maintainer could mark a scoped issue ready. Advance only if a second person can reproduce a failure and name the protected behavior. A duplicate report alone is insufficient.

### 2 · Produce a change another person can check

**Theory.** [A proposed edit and permission to apply it](../../guides/what-should-the-factory-let-a-worker-change/) are different responsibilities. A reader needs [evidence at a specific revision](../../guides/what-proves-an-agent-finished-a-github-issue/).

1. Keep the worker in the practice copy. It may propose a change to `starter/handlers.py` only. Try a proposed change to a protected file on paper and specify the check that should refuse it. Enforcing that restriction in a hosted run remains an exercise. The reviewer should have a fresh copy. Keep acceptance with the maintainer.
2. Run `python3 -B lab.py check`. Inspect the diff and the list of changed files. Ensure one representative failure turns green while unrelated contracts stay intact. A patch that changes the lab to pass is out of scope.
3. Commit only the candidate using `git add starter/handlers.py` and `git -c user.name="Practice worker" -c user.email="worker@example.invalid" commit -m "T-17 Handle pasted titles"`. Record the candidate revision. Use `git diff main...HEAD` for the proposal.
4. Give the reviewer the issue, base, candidate and command. Withhold the worker’s verdict. The reviewer compares both revisions in clean copies, tries an input of their own and returns a hold or recommendation. After a correction recheck the new revision. Stop before merge.

From the practice repository, prepare clean copies for review. Use the same shell as above. A solo run is rehearsal. For evidence of independent review use a separate reviewer who has not seen the answer.

```sh
candidate=$(git rev-parse HEAD)
git worktree add --detach "$practice-base" "$base"
git worktree add --detach "$practice-review" "$candidate"
git diff --name-only "$base" "$candidate"
(cd "$practice-base" && python3 -B lab.py check)
(cd "$practice-review" && python3 -B lab.py check)
```

The first check should fail. Compare the failing cases with the second check. Practice holding a named incomplete revision, then repeat against a new candidate with a fresh review path. The recorded trial reviewed one real local revision. Its two incomplete alternatives are constructed for comparison.

**Transition.** Opening a draft PR or updating its head would prompt a review. Advance on evidence for both ticket forms and negative controls at the exact revision. Demonstrate which remaining behavior is wrong in each 8/9 candidate in the [comparison](review/). A passing total cannot decide this for you.

### 3 · Turn one repair into a repeatable process

**Theory.** A [handoff](../../guides/how-does-a-second-workflow-pick-up-where-the-first-stopped/) should survive the loss of a conversation. A [retry](../../guides/retrying-a-work-order/) should account for a write that already happened.

1. Specify the trigger, issue eligibility, branch, evidence and human decision for T-17. Trace three cases on paper. An eligible issue starts, an already fixed issue returns evidence, and conflicting rules stop the run.
2. Return to the book repository with `cd "$book_root"`. Run `python3 -B guides/retrying-a-work-order/source/retry_test.py`. Compare a blind retry with a keyed one. In the practice route simulate losing the completion note just after the draft is created. Reconcile the existing issue, branch and revision before proposing any new write. Describe how the system would prevent two simultaneous workers from claiming the same job.
3. Use `python3 -B curriculum/project/review/replay.py` from the book root to change only the acceptance check across four fixed candidates. Count false approvals, valid approvals and holds. Say what other evidence would justify the expense of automation.
4. Hand a second maintainer a fresh request. **Payments now allows refunds through day 45. Returns has made no change.** Start with a clean copy of the reviewed T-17 candidate after the practice maintainer accepts it. If your candidate is on hold, use the [reviewed handler](review/solution/handlers.py) with the original lab and rules. Verify 9/9 first. The new request T-18 supersedes the scope of T-17. It authorizes updating only R1 in the rules, refund behavior and the corresponding checks, including negative controls for exchanges. Agree on outcomes for days 30, 31, 45 and 46 on both paths. Prove the new refund expectation fails before the fix, then retest all contracts. Simulate a lost completion note on T-18 and record how the next person found the existing change, any human correction and what remains uncertain.

**Transition.** A repeated dispatch or a new eligible issue should lead to one durable outcome per request. Keep the first request’s evidence separate from the second one. The SQLite trial illustrates the local effect. GitHub concurrency, permissions and remote recovery still need their own integration test.

## Hand the result to a maintainer

Return the original request, the two revisions, a short diff, commands, observed outcomes, an independent decision and what you would change next time. Name the missing evidence if you would hold the change. The audience is someone who was absent from your conversation.

This outline adapts [GitHub Skills’ exercise template](../../.github/skills/create-lesson/references/exercise-creator/skill-exercise-outline.md). The local commands correspond to activities and transition checks. A hosted exercise could use [GitHub’s workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) after a separate implementation review.
