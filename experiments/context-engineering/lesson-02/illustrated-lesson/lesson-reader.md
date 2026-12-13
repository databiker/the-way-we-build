A test account signs in. Should our active user count go up? No. The definition counts signed-in accounts, but a footnote excludes test accounts. An assistant could quote the definition perfectly, link to the right page and still get this wrong. The search system can split that page into pieces, each with the same citation. The model might see just one piece.

I’d follow the footnote through the system. Did the version available to this user include it? Did it survive text extraction and get indexed? Keeping track of where each passage came from would let us fetch the footnote alongside the definition.

Even if the footnote is searchable, it can lose out. A search by meaning might connect “dummy logins” to “test accounts” and rank the footnote first. In the example, the definition comes second in both the word and meaning searches. It gets credit twice and wins when the lists are combined. If we send only the winner to the reranker, there’s nothing left for it to compare.

The most useful check for me was comparing what search returned with what the app kept. In run A, the app had five words to spare. Asking search for a second passage filled that space. In run B, search already returned both passages. The app needed ten words of room instead of five. I’d also check which fields the app copied, since dropping an effective date could change the answer even if the whole sentence made it through.

What’s still uncertain is why the assistant in the opening got it wrong. The experiment stopped at selecting text. I’d want the search results and outgoing request from that particular exchange. If both sentences were already in the request, I’d move on to checking how the model handled the exception.
