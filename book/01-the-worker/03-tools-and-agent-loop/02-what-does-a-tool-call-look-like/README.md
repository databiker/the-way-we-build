# What does a tool call look like?

**Guide ID:** 01.26

**Status:** Illustrated draft

“When is the meeting? Read meeting.txt.” How does that request become something a file-reading tool can act on?

A **tool call** is a request naming an available operation and supplying its inputs. The model produces the request; the **runtime**, the coordinating software around it, applies permission rules, invokes the tool and returns its result to the model. [How a harness handles a turn](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness)

![Three paper panels show the model requesting read_file with path meeting.txt and call ID c1, the runtime checking permission and invoking the file reader, and a result with the same c1 returning Tuesday, 10:00 to the model.](01.26-tool-call.png)

The left slip opens up the call. Read `name: read_file` as “use the file-reading operation.” The **arguments** are its inputs: `path` labels which file to read, and `meeting.txt` is the value supplied. Structured inputs give each value a named place, rather than leaving the tool to interpret “read that note.” Tools define which inputs they accept. [Named tools and input structure](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)

Here is the same request as a small JSON object, a text format for labelled values. Braces group the values; quotes mark text. You only need to read it:

```json
{
  "call_id": "c1",
  "name": "read_file",
  "arguments": {
    "path": "meeting.txt"
  }
}
```

This is a simplified teaching representation, not a complete message to paste into a particular product. `read_file` is our example tool name. Field names and packaging vary: OpenAI function calls, for example, carry their arguments as JSON-encoded text, while an MCP call places the name and argument object inside `params`. [Function-call fields](https://developers.openai.com/api/docs/guides/function-calling#handling-function-calls) · [MCP call example](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#calling-tools)

Follow the first arrow into the middle panel. The runtime checks whether this action is permitted and invokes the file-reading tool. The pictured reading machine stands for software; it opens the file specified by `path`. The request slip contains no meeting time. Only after the read succeeds does the right slip report `Tuesday, 10:00`.

The repeated **call ID** `c1` identifies this call so its result can be paired with the request. It is separate from the tool name: another read could use the same `read_file` operation with a different ID and path. In this simplified result, `output` holds the returned text:

```json
{
  "call_id": "c1",
  "output": "Tuesday, 10:00"
}
```

The runtime sends that output back to the model, which can now answer the meeting question. Request and output are separate messages in a tool-calling flow; OpenAI's function-calling documentation shows this pairing through `call_id`. [Executing calls and returning results](https://developers.openai.com/api/docs/guides/function-calling#handling-function-calls)

A well-formed request is no guarantee that a read succeeds. The path might be wrong, access might be denied, or the tool might fail. An error is a result to inspect, not evidence of a meeting time. Tool results can contain error information and other kinds of content as well as ordinary text. [Tool results and errors](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#error-handling)

This is a constructed successful trace, not a recorded run. To check your understanding, change only the path to `agenda.txt`. Which operation stays the same? Which file would the tool try to read? Could you still conclude “Tuesday, 10:00” before seeing the new result? The name stays `read_file`; the target changes, so the old output cannot answer for the new file.

**Read the name to see what was requested, the arguments to see its target and inputs, and the matching result to see what came back.**

Next, [how does a worker discover available tools?](../03-how-does-a-worker-discover-available-tools/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
