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

**Transfer question.** Can a different maintainer change one deadline while preserving the other policy and the first repair?

## Does the approach transfer to a second change?

We ran the [refund request T-18](T-18.md) in a new local copy with the reviewed T-17 candidate as the starting application. A fresh AI practitioner received the revised issue and the previous application’s files. Their [candidate patch](T-18.patch) extends refunds only, updates R1 and introduces checks for both teams on days 30, 31, 45 and 46. No human correction was supplied during the run.

For a recovery drill, a separate reviewer received the starting commit and a new checkout with no completion message. The reviewer found one candidate on the work branch, checked its parent and reproduced the results without asking for another write. The reviewer had inspected T-17 earlier and did not see the T-18 worker’s report.

| Local state | Observed result |
| --- | --- |
| Base `c82e69fb5d9eeb29f1b80c5de3598ef597db289a` | 9/9 on the previous contract. |
| Revised checks against base code | 11/13. Refunds on days 31 and 45 failed. |
| Candidate `4a28a53347be4c29371af65e77e0b649ea5a5626` | 13/13. An additional day 37 probe changed from both denied to refund allowed and exchange denied. |

The reviewer recommended accepting the existing candidate. These local hashes identify the trial. The combined commit lets us reproduce the failing combination, but cannot establish when the worker first ran the tests. The missing note was simulated. There was no remote PR, concurrent job, deployment or test with human readers.

### Reproduce the second comparison

From the book root in a POSIX shell, the commands below use a temporary directory and apply the saved candidate in two parts. The middle check should exit with code 1.

```sh
case_root="$PWD/curriculum/project"
trial=$(mktemp -d)
mkdir "$trial/starter"
cp "$case_root/lab.py" "$trial/"
cp "$case_root/review/T-18.md" "$trial/ISSUE.md"
cp "$case_root/review/solution/handlers.py" "$case_root/starter/rules.md" "$trial/starter/"
cd "$trial"
python3 -B lab.py check
git apply --check "$case_root/review/T-18.patch"
git apply --include=lab.py "$case_root/review/T-18.patch"
python3 -B lab.py check
git apply --include='starter/*' "$case_root/review/T-18.patch"
python3 -B lab.py check
```
