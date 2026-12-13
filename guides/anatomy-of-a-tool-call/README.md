# Anatomy of a Tool Call

![A model requests a weather lookup. The application checks the inputs and permissions, calls the weather service and returns 15°C with the original identifier call_1.](anatomy-of-a-tool-call.png)

The model can ask for an operation. In this example the application runs it and returns the outcome. The same call ID travels with the request and its result, so even two calls to the same tool can be told apart.

A tool can report an error or acknowledge work that is still pending. Before telling someone a change succeeded, check the affected record. If a reply goes missing, check what happened before retrying. A call ID can match messages without protecting against duplicate actions.

The return path in the lower diagram is optional. The model can finish once it has enough information. A provider can also run hosted tools on the application's behalf.

[Full research and sources](source/research.md) · [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) · [Anthropic tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls) · [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [Stripe retry behavior](https://docs.stripe.com/error-low-level)
