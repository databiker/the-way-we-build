# How can a search find the right document and lose the rule?

A test account signs in to your app. Should your active user count go up?

Your assistant says yes and quotes the right document, *Active users*. You open the link. The first sentence is exactly as the assistant quoted it. Then you read the footnote.

> Active counts authenticated user accounts.
>
> Active excludes all test accounts.

“Authenticated” means signed in. The account meets the definition, but the exception settles it. The count should stay the same.

Did the exception reach the model? The citation alone can’t tell us. Follow the second sentence. First it has to become searchable. Then it has to earn a place among the results. Finally, the app has to include it in the request it sends to the model.

## One title, two passages

Suppose the definition and its footnote are on page six. Before changing the search, check which revision the service could read and which records this user was allowed to see. Yesterday’s copy might have no footnote at all.

To prepare the file for search, a program **extracts** the text. Check the extracted page. If extraction lost the footnote, a search can still find the definition. It can’t recover the missing words from that text.

Next, the program can split the page into short passages called *chunks*. A short passage lets you find one definition in a long manual. A cut between the definition and the footnote can make that match dangerously precise.

Each passage gets an entry in a searchable structure called an **index**. [Microsoft’s example](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections) keeps the title and the source document’s ID with each entry. Both hits can point to *Active users* even if only one contains the exception.

Keep the page and position, too. If the definition came from paragraph four, you can fetch the next paragraph or the footnote it refers to in that same revision. Without that location you may have to search the entire file again.

![One flower-marked folder holds the rule and its exception. Only the rule has a copy on the green desk.](01-one-folder.png)

*The file is right. The copy on the desk tells only half the story.*

## What if you call them dummy logins?

Suppose both passages carry the same metric ID, *AU17*. How could you find the exception?

**You know the metric ID.** Search for *AU17*. A keyword index can list the records that contain each term, much like the index at the back of a book. Look for the literal entry *AU17* in the metric ID field. That gives you a way to check you’ve found the right metric.

**You know what you mean.** You ask about “dummy logins.” Neither word appears in “Active excludes all test accounts.” A search that requires a shared word misses it. A model can represent each passage and your question as lists of numbers called *embeddings*. Comparing those lists can put similar meanings close together. A **vector search** might find the exception even though the wording is different. It might also find instructions for setting up a dummy login.

## Which passages get through?

Suppose the app searches for “active dummy logins.” The word search accepts a match on any one of those words. A passage in the running is a *candidate*. Each search puts its candidates in order. Here’s one possible result if we take the first two from each list.

- By words, a help page about dummy logins comes first. Both of our passages match “active.” Suppose the definition wins the tie for second place. The exception misses the cut.
- By meaning, the exception comes first and the same definition comes second.

A **hybrid search** combines the two rankings. [One method](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking) gives each passage credit for its position in each list. Higher positions earn more. The definition earns credit twice. In [this worked example](https://github.com/databiker/the-way-we-build/blob/78453856935643e1370d56d14a5052d3b5f20010/experiments/context-engineering/lesson-02/rank_example.py) it comes first. The help page and the exception tie behind it.

Now suppose the app passes all three candidates to a **reranker**. It reads the question against each passage more closely. It could move the exception to the top. But suppose the app cuts the combined list down to one passage first. The reranker gets only the definition. It can’t promote an exception it never received.

Would a better reranker help if a filter had already removed every footnote? It can only reorder what it gets. Check the query, filters and list going into that step before changing how it ranks things.

![Word search ranks Help then Rule. Meaning search ranks Exception then Rule. Rule wins on combined credit. The app passes only the winner to the reranker, leaving Help and Exception tied outside the cutoff.](03-two-searches.png)

*Here the desk shows what the reranker gets. Rule is the definition. In this example the app sends only the winner, so the reranker never sees the exception.*

## What does the app actually send?

Open a returned record. Suppose it contains the exception plus a separate field saying *Effective 1 July*. The app copies only the sentence into the request. Can the model tell from that sentence whether the exception applied in June?

That date was in the search result. It vanished when the app chose which fields to copy. [This example app](https://docs.langchain.com/langsmith/evaluate-rag-tutorial#generate-answers) shows how code can keep the full records while copying just their passage text into a prompt.

Space matters, too. Instructions, your question and earlier messages take up room. The app chooses how much of the remaining space to spend on evidence. Even an exception that ranked high enough to come back might never make it into the request.

## Try one change

The rankings above were illustrative. Now try a [reproducible search](https://github.com/databiker/the-way-we-build/blob/106f8ad4fb55905ff50ca66bafee57460c506824/experiments/context-engineering/lesson-02/replay.py) with just the two sentences from the opening. Search for **active**. Both match the word. They tie, so the experiment puts the definition first.

Each sentence takes five words. The app checks each whole passage in order and keeps it if it fits the remaining allowance. We count words here so you can do the experiment on paper.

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

With two passages and ten words, the app kept exactly this text.

> Active counts authenticated user accounts. Active excludes all test accounts.

What if you searched for **test** instead? Only the exception contains that word. We tried it and got the exception alone. That answers today’s question. Tomorrow someone asks whether to count an ordinary account that never signed in. You’ll need the definition back.

![A has room for another five words but retrieves only the rule. B finds both passages but can fit only the rule. Raising the search limit in A or the word allowance in B keeps both.](02-two-fixes.png)

*The rule is the definition of an active user. A asked for one passage and B asked for two. Only B had the exception in hand.*

## Where to look next time

Pick the sentence that would change the answer. **Where did you last see it, and where was it first missing?**

Imagine you have the indexed footnote and a copy of the outgoing request. The footnote is missing from the request. Without the search results for that call, you can’t tell which step lost it. Get that record before picking a fix.

If the exception came back, check what the app copied. If it didn’t, check the filters and rankings before raising the limit. A and B are just two ways the same words can disappear.

After the repair, repeat the same question. Check the outgoing request for both the definition and its exception. Then check the answer. Our experiment stops at the selected words. It never calls a model, so it can’t establish what a model received or used.

That accounts for one question. What happens tomorrow, when the assistant picks up the conversation from a summary?
