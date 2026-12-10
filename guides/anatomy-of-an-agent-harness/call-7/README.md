# Anatomy of an Agent Harness

**What happens between “I’ll edit the file” and “I changed one line”?** Follow the number 7 from the request to the receipt.

![A robot wears the harness as an apron. The model requests an edit to README.md. The harness pauses for approval, runs the tool and returns the matching result.](anatomy-of-an-agent-harness.png)

The whole robot is the agent. Its clockwork brain is the model. The apron represents the **harness**, the software that assembles each model request, handles tool calls and carries results into the next turn.

## Why the two tickets match

Imagine two edits are in flight. Both tools reply “1 line changed.” Which file did each one touch?

The harness can match each reply to the original request by its **call ID**. Here, #7 stands for the identifier attached to the proposed README edit. The return arrow carries that evidence into the next model request. It doesn't automatically run #7 again.

## Two pauses that look alike

**Waiting for approval.** The harness has the proposed edit and its arguments. It can save the pending call, wait for a person to review it and resume from that point. If the reviewer refuses, the harness can tell the model why the file stayed untouched.

**Waiting for a result.** The tool may already have written the file when the connection times out. A missing receipt leaves the outcome uncertain. Read the file and compare it with the intended change before retrying. An operation like appending a line could otherwise add it twice.

When you inspect a run, look for the last thing you can confirm. A request shows intent. Approval grants permission. A receipt records what the tool reported. The diff shows what actually changed.

[Back to the overview and troubleshooting table](../README.md)

## Sources

- [OpenAI · Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) covers request assembly and feedback.
- [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) shows how call IDs connect outputs to requests.
- [LangChain · Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) explains checkpointing and resuming a pending decision.
- [AWS · Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) explains why a timed-out operation may already have taken effect.
