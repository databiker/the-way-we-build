# Keep a shared history

**Status:** Draft outline

Use Git, branches and working copies to make changes discoverable and reviewable.

### 04.01 · Meet Git

We retain the earlier refrigerator blueprint as we improve the cooling design, rather than overwrite every prior version. Git records the evolution of tracked project files. A repository contains files and history. A commit records a snapshot of staged changes; a diff shows changes between versions or working files.

In a sandbox repository, inspect git status, make a small change, inspect git diff and create a commit with a meaningful message.

The desk is temporary. The recorded work is durable.

### 04.02 · Branches and working copies

Two engineers explore different cooling designs without immediately changing the approved blueprint. A branch lets work evolve separately from the shared baseline. Clone a repository to a working copy, branch from the correct baseline, commit changes and push them to the remote. Pull and merge integrate work.

Create a training branch, make a commit and inspect the difference from main. Explain why a branch does not prevent all conflicts.

Give the agent a bounded place to make changes.

### 04.07 · Offer the blueprint for inspection

The engineer puts a proposed change beside the approved blueprint so a teammate can inspect it before adoption. Introduce a pull request through that need. Use the small repository change from this section, link its work order and checks, and ask a peer to inspect the diff and request one correction. Revise the branch, rerun the relevant check and distinguish proposing, approving and merging. Use a training repository where the learner has the necessary permissions.

Carry this review route into subsequent work orders. Chapter 15 will apply it to coordinated delivery with deployment gates; a reviewed change here does not yet prove anything about a Fabric runtime.

[Chapter overview](../README.md) · [Next section](../02-make-work-discoverable/manuscript.md)
