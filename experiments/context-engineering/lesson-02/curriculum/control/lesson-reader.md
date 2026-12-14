A signed-in test account should leave the active user count unchanged. The policy counts signed-in accounts but explicitly excludes test accounts. An assistant could quote the first sentence accurately, link to the right policy and still get that question wrong. Search can split neighboring sentences into separate passages that share the same link.

I’d trace the exception from the current policy through the search results to the exact request the app sent to the model. Where did it disappear?

In run A, search returned only the definition. The app had five words of space left, enough for the exception, so I’d ask search for two passages. In run B, search returned both sentences, but the first used up the app’s entire five-word allowance. I’d raise that allowance to ten words.

I’d repeat the question and check that both sentences made it into the request. Searching for “test” alone found the exception, which settles this case but leaves us guessing about an ordinary account that never signed in.

The experiment stopped before calling a model, so I still don’t know whether the model would apply the exception. I’d change only the exception to say signed-in test accounts count and see if the answer flips. I’d also want to check whether a later conversation summary preserves the exception.
