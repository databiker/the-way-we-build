# A support bot quotes an expired policy

The same AI reader answered both questions after [the unaided reading](../../context-illustration-comparison/illustrated-lesson/lesson-reader.md). Each question arrived separately with a request to cite the lesson and identify outside knowledge. The reader received no feedback between answers. The responses below are verbatim.

## A. A support bot quotes an expired return policy. What would you inspect before blaming memory?

I’d check which policies the bot could access, which version the lookup returned, and the exact wording that reached the model on the call that produced the answer. The current policy could have dropped out during search, selection, or processing. If it reached the model, I’d check for conflicting instructions and test whether changing the deadline consistently changes the answer. These checks help distinguish missing information from a failure to use it.

I drew on “Having access to information is different from seeing it,” “Seeing information doesn’t guarantee the model will use it,” and “Three questions worth asking.”

My addition was adapting the booking-limit experiment to a return deadline.

## B. The exact input to the call that produced that reply contains the current, applicable return rule in full. The bot still quotes the expired rule. What would you investigate next, and what can’t you conclude from this evidence?

I’d check whether the expired rule or competing instructions also appeared in that call. I’d repeat the same question while changing only the current deadline, then separately test whether moving the rule changes the answer.

The evidence confirms that the model received the current rule and answered inconsistently with it. It doesn’t establish why, whether the expired rule came from memory, or whether document placement caused the error.

I used “Seeing information doesn’t guarantee the model will use it” and “Three questions worth asking.” My additions were applying the experiment to return deadlines and checking whether both versions appeared together.

## Follow-up outside the score

After the two application questions the same reader received this case. The assessor used only the original responses for the seven grades.

> A shop's search returned an older 30-day policy and a current 14-day policy for the same product. In incident X the model received only the older wording. In Y it received only the current wording. Both replies said “You have 30 days.” In Z you have the same search results and reply but no record of what the model received. Where would you investigate first for each, and what can you conclude?

X. The reply matches the old policy. I’d trace where the application or service dropped the current wording after retrieval. Search found both versions.

Y. The model received the current policy but contradicted it. I’d check for competing instructions, then test whether changing the deadline consistently changes the reply. The evidence doesn’t establish why it answered incorrectly.

Z. I’d look for records of the exact input to the call that produced the reply. Both X and Y remain possible. Search results and the reply alone cannot distinguish them.

This follows “Three questions worth asking” and “Having access to information is different from seeing it.”
