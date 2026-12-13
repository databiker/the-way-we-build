# Review T-17

[Try it first](../) · [User request](../ISSUE.md) · [Before](../starter/handlers.py) · [Reviewed patch](solution/handlers.py) · [Replay](replay.py)

**Recommendation from the independent reviewer — accept the proposed code change for T-17.** Only the two Support paths share the new cleanup. Fulfillment keeps interior spaces and both deadlines remain independent. The exercise stops at a recommendation.

## What happened

One AI worker received an isolated local Git repository containing only the user request, rules, starter code and test commands. It reproduced the failure, identified the owning teams and committed a single-file change. A separate AI reviewer received the original request, base and candidate in a clean detached copy. The reviewer checked the diff, reran the before and after commands and changed an input without seeing the worker’s conclusion.

| Local review evidence | Base | Candidate |
| --- | --- | --- |
| Local commit, outside the book’s Git history | `83ff722082fe94eccbbbb14033cd09b7b6499eb9` | `6824dfe8f9882f0b02b26e812c37c2ed9bf222b6` |
| SHA-256 of the linked handlers file | `e025a994dec179cd15795d8d75f07aaa3f22828542e0043d0aede8c5d9530c9e` | `3a5f3997375776f7cef702e74bc7661f8b79e14f85c2811e664c74bf8ec87dde` |
| Smoke | 1/1 | 1/1 |
| Full | 6/9 | 9/9 |
| Scanner | Both forms and the label grouped together. The deadlines matched. | The two forms share a call. The deadlines still match. |

The candidate changed only `starter/handlers.py`, with six insertions and two deletions. A title with two interior spaces became a title with one. The reviewer substituted a nonbreaking space in the edit case. The original retained it. The proposed version used an ordinary space in both forms and preserved the nonbreaking space in shipping. The changed suite passed all nine checks.

The local commit IDs identify the trial. New copies will have different IDs. The two linked source files preserve the exact contents. No live GitHub issue, PR, production workflow or user deployment was part of the trial.

## Would a better check change the decision?

From the book root run `python3 -B curriculum/project/review/replay.py`. This uses the stored worker solution and two constructed alternatives, one that changes too little and one that changes too much.

| Fixed candidate | Smoke | Full | Maintainer decision |
| --- | --- | --- | --- |
| Starter | 1/1 | 6/9 | Hold. Both ticket entry points still fail. |
| Creation only, constructed | 1/1 | 8/9 | Hold. Editing a title still preserves the extra space. |
| All three strings, constructed | 1/1 | 8/9 | Hold. The shipping label loses required spacing. |
| Reviewed change | 1/1 | 9/9 | Recommend acceptance at the reviewed revision. |

Under a pass-only decision rule the smoke check would admit all three unacceptable variants. The wider checks admit zero of those three and keep the single acceptable change. These deliberately chosen examples expose a blind spot. They cannot estimate a production error rate, reviewer time saved or a human learning gain.

**Next test.** Have a different operator run the deadline change with new expectations. Carry forward the permission boundaries and retry record. A strong response names the contract that changed and the one that stayed fixed. Preserve any failed attempt alongside the revision that corrected it.
