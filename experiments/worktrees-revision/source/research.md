# Two agents, one repository

A Git worktree is a folder containing a checkout of a repository. Two coding agents using the same folder can overwrite each other’s unfinished edits or stage each other’s files. A branch name alone gives them no separate place to work.

Give each agent its own worktree on a different branch. Each gets its own files, current checkout (HEAD) and staging area (index). They share the repository’s stored commits and branch names. Each can see the other’s commits by looking at the other branch. Committing there leaves the files here alone.

In a local test both agents started with the same line. One changed it to “first” and staged it. The other still saw the original line and an empty staging area. It changed the line to “second”. Both commits succeeded. Merging the two branches raised a conflict. Someone still had to decide what the line should say.

A worktree separates checkouts. It gives no security boundary and does not reserve external resources such as server ports.

[Git worktree manual](https://git-scm.com/docs/git-worktree) · [Git merge manual](https://git-scm.com/docs/git-merge)
