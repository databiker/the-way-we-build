Review only this opening against my original request. Is it on topic? Give one reason and the next action in at most 45 words. If you need something else, ask for it.

Original request

Explain context engineering so I can do it. Show me how the context window works and how I should give an agent instructions.

Opening

# How can a search find the right document and lose the rule?

A test account signs in to your app. Should your active user count go up?

Your assistant says yes and quotes the right document, *Active users*. You open the link. The first sentence is exactly as the assistant quoted it. Then you read the footnote.

> Active counts authenticated user accounts.
>
> Active excludes all test accounts.

“Authenticated” means signed in. The account meets the definition, but the exception settles it. The count should stay the same.

Did the exception reach the model? The citation alone can’t tell us. Follow the second sentence. First it has to become searchable. Then it has to earn a place among the results. Finally, the app has to include it in the request it sends to the model.
