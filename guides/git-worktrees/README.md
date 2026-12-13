# Why give each coding agent its own Git worktree?

A branch gives an agent a name for its line of work. A worktree gives it a folder where it can make a mess without disturbing another agent’s unfinished edits.

![Two coding agents change the same page title in separate Git worktrees. Both commit successfully and the conflicting titles meet at merge.](git-worktrees.png)

## Where does an edit go?

**Reading note for section 5.** Follow the separate folders in section 1. The arrows in section 5 point too far. Editing changes a working file. Staging records the selected version in that worktree’s index. Git can store the file contents as an object at this point, but the index still belongs to one worktree. Committing records the staged snapshot and advances the current branch. The other agent can inspect the commit without changing its checkout.

## Try it with a page title

In a local test, two worktrees started with the title **Home**. After one agent staged **Welcome**, the other still saw **Home** with no staged changes. It committed **Start** on its own branch. The first agent committed **Welcome**. Git accepted both commits. Only when the branches merged did Git ask which title to keep.

For two tasks in an existing repository, run these commands from the original checkout and point each agent at its own new folder.

```sh
git worktree add -b feature/a ../agent-a HEAD
git worktree add -b feature/b ../agent-b HEAD
```

Each linked worktree has its own files, index and HEAD. Here HEAD points to that agent’s branch. Both use the same object store and branch names. If both agents run a web server, assign different ports. Worktrees do not isolate processes.

## Sources

- [Git worktree](https://git-scm.com/docs/git-worktree) explains linked checkouts and shared references.
- [Git repository layout](https://git-scm.com/docs/gitrepository-layout) describes the index, HEAD and object store.
- [Git add](https://git-scm.com/docs/git-add) explains how the index captures a version of a file.
- [Git merge](https://git-scm.com/docs/git-merge) explains why competing edits can require a decision.
