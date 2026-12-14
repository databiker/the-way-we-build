## Application

GitHub provides Copilot and can offer models developed by other companies. Anthropic develops Claude. Choosing Claude asks Copilot to use that model. Choosing Auto leaves the decision to Copilot. I’d look for model details attached to the original 14-day reply. If they’re missing, I can’t tell which model gave that answer from Auto alone.

I’d treat 14 days as unverified. I’d open the local file, copy the exact returns rule into my question or have a tool retrieve it, then ask what deadline the rule gives and check the answer against the text. Switching to Claude alone wouldn’t supply the missing rule. Giving the same model the rule changes the context it uses to generate its answer, without retraining it.

The relevant passages are under “Whose name is under the box?” The first two paragraphs explain who provides Copilot, who develops Claude and how to check which model answered. The June report example shows how to supply a missing rule and check the reply against it.

I used no outside knowledge. Applying the June example to returns is my inference. The shop’s actual deadline is still unknown.

## Changed condition

The 14-day answer contradicts the shop’s written rule. The deadline is 30 days. The rule was already in the original input, so its absence can’t explain the error. The reply alone doesn’t tell me why the model got it wrong.

Training gives the model patterns it uses to predict each piece of text. It also uses the context of the current turn and the pieces it has already generated. Adding a rule changes the information available for those predictions, so the answer can change even when the training stays the same. Supplying the rule doesn’t guarantee the model will follow it.

The opening paragraphs of “What is a model?” explain how the model uses training and context to predict tokens. The June example under “Whose name is under the box?” says, “You can check the answer against that line.” Comparing 14 days with the supplied 30-day rule is that check.

I used no outside knowledge. The conclusion that a supplied rule can still be mishandled follows from this example.
