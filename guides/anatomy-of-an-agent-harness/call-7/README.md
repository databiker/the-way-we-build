# Anatomy of an Agent Harness

**What happens between “I’ll edit the file” and “I changed one line”?** Follow the number 7 from the request to the receipt.

![The harness selects context from a session ledger, routes a response, validates a tool call, checks permission and includes the matching result in the next request.](anatomy-of-an-agent-harness-cutaway.png)

## What survives between calls?

The ledger and the green desk hold different things. In this design the ledger keeps the conversation. The desk holds what fits in one model request. If an early instruction survives only in the ledger, the model can miss it even when the session saved it correctly. To investigate, compare the original instruction with the exact input the model received.

The switch routes a final answer back to the user. A tool call takes a different path. Read the illustrated checklist as two checks. The harness reads the tool name and call ID from the request, then checks the **arguments** against that tool’s schema. The ticket abbreviates the edit to its path. A real edit also needs the proposed change.

Permission determines whether the harness can dispatch the call. If review is required, a checkpoint preserves the pending operation. On approval, the harness can look up the implementation registered under `edit_file` and invoke it. On refusal, it can return the decision without touching the file.

[Compare the original illustration of the approval sequence](anatomy-of-an-agent-harness.png)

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

- [LangGraph · Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) describes how checkpoints preserve the state of a run.

- [OpenAI · Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/) covers request assembly and feedback.
- [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) shows how call IDs connect outputs to requests.
- [LangChain · Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) explains checkpointing and resuming a pending decision.
- [AWS · Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) explains why a timed-out operation may already have taken effect.
