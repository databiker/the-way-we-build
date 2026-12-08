# How do we give feedback without losing the goal?

**Guide ID:** 01.38

**Status:** Illustrated draft

The result is close, but one check still fails. What should you say next?

Keep the original outcome in view. Describe the actual mismatch, ask for a correction within the same boundary, and check the result against the same expectations. Feedback should help the agent reach the goal you agreed, rather than quietly replace it.

![A blue cord ties the original name-display goal to evidence of an unwanted space, a focused correction note and a ledger holding the same two expected names. A separate nickname request waits behind a closed decision gate.](01.38-feedback-goal.png)

The pinned request stays attached to every step: remove the extra space when the last name is empty, and keep full names working. The red bracket labelled “extra space” points to the unwanted gap after `Ada`; it is an annotation below the output, not part of the returned text. The correction note asks for that case to be fixed. The ledger still holds `"Ada"` and `"Ada Lovelace"`; its empty boxes mean those checks must run again, not that they have passed.

This is a constructed example, not a recorded Copilot conversation. Suppose you inspect a proposed repair and then find:

| Case | Expected | Actual |
| --- | --- | --- |
| Empty last name | `"Ada"` | `"Ada "` |
| Full name | `"Ada Lovelace"` | `"Ada Lovelace"` |

Quotation marks show the text boundaries. The first actual result contains a space before the closing quote. The full-name result is useful work to preserve; the empty-name result still misses the request.

“Try again” leaves the agent to guess which part is wrong. “Start over” can discard useful work without identifying the problem. A focused follow-up gives it evidence and a boundary:

> The goal is still to display Ada with no extra space when the last name is empty, while preserving Ada Lovelace for a full name. The empty-name check returned `"Ada "`, but expected `"Ada"`; the full-name check passed. Correct the empty-name behavior within names.py and its tests. Keep both expected answers unchanged, run both checks again, and report the results. Do not add features or dependencies.

The file boundary here is our recommendation for this small example. Microsoft's recovery guidance likewise recommends follow-ups that identify the observed mismatch, expected result, correction boundary and verification. A prompt directs the agent; it does not guarantee compliance. [Focused follow-ups](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track#send-a-focused-follow-up)

After the next attempt, [inspect the changes](../05-how-do-we-inspect-what-the-agent-changed/README.md) and [run the checks yourself](../06-how-do-we-know-the-result-is-correct/README.md). Check the test inputs and expected answers too. Changing the expected empty-name result to `"Ada "` would make the test accept the defect. A passing summary would then mean something different from the original goal.

The nickname request sits outside the cord for a reason. Adding nicknames raises a new question: when should a nickname replace a given name? The original request does not answer it. Pause for a decision about the new behavior, boundary and checks before asking the agent to implement it. You can finish or set aside the original repair explicitly; do not smuggle a new requirement into its acceptance test.

If corrections keep failing, stop repeating the same request. Ask what failed and which assumption needs checking. A fresh conversation can help when old instructions conflict, but carry forward the goal, current files, useful decisions and actual failure evidence. Starting a new chat does not undo saved changes. [Diagnose repeated failures](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track#diagnose-repeated-failures) · [Reset conversation context](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track#reset-conversation-context)

If the agent is still running and starts an unwanted action, stop the turn before sending the correction. Stopping does not undo completed actions; inspect what already happened. [Redirect a running request](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track#redirect-a-running-request)

You can now carry a small task through a correction without changing what success means. Next, [try your first assignment](../08-your-first-assignment/README.md).

**Keep the goal. Correct with evidence. Recheck.**

[Topic overview](../README.md) · [Supporting research](research.md)
