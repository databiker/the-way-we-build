# How can a search find the right document and lose the rule?

A test account signs in to your app. Should that make your active user count go up?

Your assistant says yes. It even quotes the right document, *Active users*. You open it and find two sentences, one right under the other.

> Active counts authenticated user accounts.
>
> Active excludes all test accounts.

Here, “authenticated” means signed in. The account meets the definition, but the exception settles it. The count should stay the same.

A search can return just one passage from a document. And even when it returns both, the app building the model’s request can leave one out. **Which would you change first, the search or the way the app puts the request together?**

## One title, two passages

When a system prepares a document for search, it can split the text into pieces called *chunks*. Each can carry the same title and link back to the same file. In [Microsoft’s example](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections), each piece gets its own entry in the search index.

Imagine the split falls between those two sentences. A link to *Active users* looks equally convincing whichever sentence came back. To find out what happened, you need the words on each side of the handoff from search to the app.

![One flower-marked folder holds the rule and its exception. Only the rule has a copy on the green desk.](01-one-folder.png)

*The file is right. The copy on the desk tells only half the story.*

## Try one change

In a [small experiment](https://github.com/databiker/the-way-we-build/blob/106f8ad4fb55905ff50ca66bafee57460c506824/experiments/context-engineering/lesson-02/replay.py), we stored the sentences separately and searched for **active**. Both matched. They tied, so we put the definition first.

Search has a limit on how many passages it can return. The app has a separate allowance for evidence. It checks each whole passage in order and keeps it if it fits the remaining space. Each sentence costs five words. We’re counting words to make the experiment easy to follow. The app would use the passages it keeps as evidence in the request.

| What happened | Run A | Run B |
| --- | --- | --- |
| Search limit | 1 passage | 2 passages |
| Room for evidence | 10 words | 5 words |
| Search returned | Definition | Both |
| App kept | Definition | Definition |

Both runs kept only the definition. Which one limit would you change in each, and why?

## Check your prediction

**In A, ask for two passages.** There was room for five more words, but search had stopped. Even twenty words of room left us with just the definition.

**In B, make room for ten words.** The exception had already come back. Asking for three passages still left us with just five words of space.

Both fixes bring us to the same settings. We ran the search again with a two-passage limit and ten words of room. Here’s the exact text the app kept.

> Active counts authenticated user accounts. Active excludes all test accounts.

Why check both sentences? We also tried searching for **test** with a one-passage limit and ten words of room. We got the exception back and lost the definition. We could answer the question about the test account, but what would tell us whether to count an ordinary account that never signed in?

![A has room for another five words but retrieves only the rule. B finds both passages but can fit only the rule. Raising the search limit in A or the word allowance in B keeps both.](02-two-fixes.png)

*The rule is the definition of an active user. A asked for one passage and B asked for two. Only B had the exception in hand.*

## Where to look next time

Pick the sentence that changes the answer. Compare the current source, the passages search actually returned and the exact request the app sent for that answer. If all you have is a citation, you still need those last two records.

If search missed the exception, try fetching the neighboring passage with the match. If the app dropped it, check how it chose what to keep. Either way, repeat the same question and look for **both the rule and its exception** in the outgoing request.

Our experiment stops at the selected text. It never calls a model. If the app sent both sentences and the answer was still wrong, run a separate test. Change just the exception, keep the rest of the request fixed and see whether the answer changes with it.

That checks one answer. What happens tomorrow, when the assistant picks up the conversation from a summary?
