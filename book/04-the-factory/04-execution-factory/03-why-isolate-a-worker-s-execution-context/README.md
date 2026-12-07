# Why isolate a worker’s execution context?

**Guide ID:** 12.35

**Status:** Draft outline

Use a fresh session and bounded repository context for each worker. Give concurrent workers separate working copies or Git worktrees, each with its own branch, working files and staging area. A branch alone does not isolate edits in a shared checkout. Show two agents using separate Git worktrees at the same approved baseline, then inspect their separate changes and handoffs. Share approved inputs rather than mutable working state; filesystem isolation does not itself grant permissions or isolate shared external resources.

[Topic overview](../README.md) · [Supporting research](research.md)
