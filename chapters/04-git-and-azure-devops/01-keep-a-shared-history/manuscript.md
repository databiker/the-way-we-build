# Keep a shared history

**Status:** Draft manuscript

The shortcut record sits on one desk. Give the next worker both the blueprint and its history.

### 04.01 · Meet Git

**Git** records versions of tracked files. A **commit** records a snapshot; a **diff** shows differences. Saving a file does not automatically commit it, and a local commit does not automatically share it. [Git tutorial](https://git-scm.com/docs/gittutorial)

Install Git if needed and check `git --version`. Create a disposable shared-practice folder, open it in VS Code and copy Chapter 1's original names.py and one-test test_names.py into it. Run that chapter's Python test command; expect one pass. Create a .gitignore file containing `__pycache__/` so generated Python bytecode is excluded from the recorded source. In this folder:

```sh
git init -b main
git config user.name "Training Learner"
git config user.email "training@example.invalid"
git add names.py test_names.py .gitignore
git commit -m "Record the one-test baseline"
git status
```

Use approved personal attribution for actual collaboration. These settings apply to this repository. Add stages named files; commit records them; status should now report a clean working tree.

### 04.02 · Branches and working copies

Make a proposal branch with `git switch -c practice/baseline-record`. Create verification.md containing “Baseline: one passing test.” Save it, then run:

```sh
git status
git diff
git add verification.md
git diff --cached
git commit -m "Add the baseline verification record"
git log --oneline
```

An untracked file appears in status but not ordinary diff. The staged diff should show the exact added line. A branch is a movable reference to a commit, not a separate physical folder. A clone creates another local repository/working copy from a remote one. Branches do not prevent conflicts.

### 04.07 · Offer the blueprint for inspection

For shared practice, the organizer supplies an empty private Azure Repos repository, approved authentication, push permission and a peer. Follow its Clone/push-existing-repository instructions to publish this baseline and branch. Stop if it already contains work; this setup assumes an empty target.

Open a PR from practice/baseline-record to main, link the next section's work item and include the observed command/result. The peer inspects the diff and requests the Python version and date in verification.md. Edit that file on the same branch, rerun the test, commit and push. Inspect the updated PR. The author proposes, the peer reviews and an authorized human decides merging under the repository's policies. [Microsoft: PRs](https://learn.microsoft.com/en-us/azure/devops/repos/git/pull-requests?view=azure-devops)

Without a host, inspect `git diff main...HEAD` locally and mark PR execution pending. For reset, preserve the evidence and use a new disposable folder/repository. Never erase shared history to restart an exercise. A reviewed file still proves nothing about deployed Fabric behavior.

[Chapter overview](../README.md) · [Next section](../02-make-work-discoverable/manuscript.md)

