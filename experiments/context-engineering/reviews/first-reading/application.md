# A support bot quotes an expired policy

The same AI reader answered both questions after [the unaided reading](lesson-reader.md). Each question arrived separately with a request to cite the lesson and identify outside knowledge. The reader received no feedback between answers. The responses below are verbatim.

## A. A support bot quotes an expired return policy. What would you inspect before blaming memory?

I’d check whether the bot could access the current policy, which version the lookup returned, and whether the updated wording reached the call that produced the answer. A successful search can still leave the model without the relevant sentence. If the wording reached the model, I’d check for conflicting instructions and test whether changing the rule consistently changes the answer.

I used “Having access to information is different from seeing it” and “Three questions worth asking.”

My own application of the lesson would be to compare the quoted wording against both policy versions to see where the expired text first appeared.

## B. The exact input to the call that produced that reply contains the current, applicable return rule in full. The bot still quotes the expired rule. What would you investigate next, and what can’t you conclude from this evidence?

I’d check for conflicting instructions, then repeat the same question while changing only the return rule. If the answer consistently tracks the change, that’s evidence the model uses the rule. I’d also test whether moving the rule earlier or later affects accuracy.

The full input confirms the model received the rule. It doesn’t establish whether the model used it, why it quoted the expired policy, or whether memory or placement caused the error.

I used “Seeing information doesn't guarantee the model will use it” and “Three questions worth asking.”

My own suggestion is to search the input for the expired wording too, including in earlier replies.
