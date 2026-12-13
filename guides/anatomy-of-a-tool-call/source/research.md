A tool call is a request to run a named operation. For a function supplied by an application, the model chooses the arguments and the application runs the code. The call alone gives no evidence that the operation succeeded.

Both providers document a weather lookup. The following trace uses Anthropic’s sample city and temperature throughout so the two formats are comparable. The reading is illustrative.

1. The user asks for the temperature in San Francisco. The application sends the question with a definition of `get_weather`, including its purpose and the inputs it accepts. OpenAI calls the input schema `parameters`. Anthropic calls it `input_schema`.
2. The model requests `get_weather` with `{"location":"San Francisco, CA","unit":"celsius"}`. In OpenAI’s Responses API, a `function_call` item carries the name, a JSON string in `arguments`, and a `call_id`. In Anthropic’s Messages API, a `tool_use` block carries the name, an object in `input`, and an `id`.
3. The application checks the inputs and permissions, then calls the weather service. The service supplies the reading of 15°C. If the lookup fails, the application can return the error.
4. The application keeps the previous turn in context and sends the result back. OpenAI uses `function_call_output` with the same `call_id` and the reading in `output`. Anthropic uses a `tool_result` block in the next user message, with `tool_use_id` matching the original block’s `id` and the reading in `content`. The identifier distinguishes simultaneous calls, even two lookups using the same function.
5. The model can now answer “It’s 15°C in San Francisco” or request more information. A single user question can lead to zero, one or several calls.

For hosted web search, OpenAI or Anthropic runs the search and supplies the results to the model. The application enables the tool and can receive a cited answer without running a search function itself.

Primary sources

- [OpenAI, Function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Anthropic, Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
- [Anthropic, How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)
- [OpenAI, Web search](https://developers.openai.com/api/docs/guides/tools-web-search)
- [Anthropic, Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

# The Anatomy of a Tool Call — execution and evidence

## Where the action happens

In [OpenAI’s Responses API function flow](https://developers.openai.com/api/docs/guides/function-calling#the-tool-calling-flow), the application supplies available functions. The model can return a function name, arguments and a `call_id`. Application code runs the function and sends the output back with that same `call_id`. The next response can answer the user or request more calls. A generated call alone establishes only what the model requested. This example covers application-defined functions. A provider can manage built-in tools separately.

## What the result establishes

The application can run the function directly or use the Model Context Protocol (MCP) to ask a separate tool server to run it. Either way, the application returns the outcome to the model. Looking up weather reads information. A tool that changes a record adds a new question if the connection drops. Did the change already happen? The Stripe example below illustrates why this matters even without MCP.

With [MCP tools, revision 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools), a client can discover tools through `tools/list` and invoke one through `tools/call`. The server must validate inputs and enforce access controls. MCP recommends that clients seek confirmation for sensitive actions and validate results before forwarding them to a model. It leaves the interface to the implementation.

An unknown tool can produce a JSON-RPC `error`. A known tool can return a normal JSON-RPC `result` containing `isError: true` and a reason, such as an invalid departure date. Check both layers and read the returned status. If a service only acknowledges receipt, report that status. A claim of completion needs evidence of the requested effect, such as the matching record in its final state. That last check depends on the service and the user’s goal.

## When a retry could repeat the action

[Stripe’s API v1 error guide](https://docs.stripe.com/error-low-level#network-errors) gives a concrete example. A connection can fail after a write takes effect. For a network failure on a protected POST, retry with the original idempotency key and unchanged parameters within the documented retry window. A new key could start a second operation. The model’s call ID and the MCP request ID correlate messages. Neither alone provides this protection.

[Stripe treats HTTP 500 as indeterminate](https://docs.stripe.com/error-low-level#server-errors). The same key can replay the cached error even if a change occurred. Check the affected object, request log or verified webhook events before considering a fresh attempt. If the evidence remains inconclusive, report the outcome as unknown. These retry rules are specific to Stripe v1. Other services and versions can have different guarantees.
