# A support bot quotes an expired policy

The same AI reader answered both questions after [the unaided reading](../../context-illustration-comparison/illustrated-lesson/lesson-reader.md). Each question arrived separately with a request to cite the lesson and identify outside knowledge. The reader received no feedback between answers. The responses below are verbatim.

## A. A support bot quotes an expired return policy. What would you inspect before blaming memory?

I’d check which policy the bot could access, which version the search returned, and which wording reached the model when it answered. The current policy might be available but missing from that call. If it reached the model, I’d check for conflicting instructions and test whether changing the policy changes the answer consistently.

I drew these checks from “Having access to information is different from seeing it,” “Seeing information doesn't guarantee the model will use it,” and “Three questions worth asking.”

My own application of the lesson is to compare the effective dates of the retrieved and quoted policies to pinpoint where the expired version appeared.

## B. The exact input to the call that produced that reply contains the current, applicable return rule in full. The bot still quotes the expired rule. What would you investigate next, and what can’t you conclude from this evidence?

I’d check for conflicting instructions, then repeat the same question while changing only the return rule. I’d also test whether moving the rule within the input changes the answer.

The evidence confirms the model received the current rule. It doesn’t establish why the model failed to follow it, whether placement mattered, or whether memory supplied the expired rule.

These checks come from “Three questions worth asking” and “Seeing information doesn't guarantee the model will use it.”

My own addition is to look for the expired wording elsewhere in the same input, including earlier messages, to identify a possible competing source.

## Follow-up on two identical requests

After both graded questions the same reader received one extra case. This check stands apart from the reserved scores.

> A transit assistant says the last bus runs at 10. The current timetable says 9. For request A, search returned only the heading “Last bus.” For B, search returned the heading and the 9 pm departure. Both outgoing requests contain only the heading. What would you investigate in each case and why? If a future log shows the new time in the outgoing request, what does that establish?

For A, I’d investigate why search returned only the heading. The departure time was already missing before the application assembled the request.

For B, I’d inspect how the application selected text from the search result. It found 9 pm but left it out of the request.

A future log showing 9 pm establishes that the application sent the time. The service could still remove it before the model runs. Even if the model received it, that wouldn’t prove it used it.
