# [What is an agent harness?](https://github.com/databiker/the-way-we-build/issues/554)

An **[agent harness](https://code.claude.com/docs/en/how-claude-code-works)** is the software around a model that carries a task from one decision to the next. **Model serving** runs inference, generating a response from the supplied input. That response can be a request to use a tool. **Agent execution** includes deciding whether to carry out the request and what to do with the result.

Here’s a minimal agent loop for one tool request at a time.

1. If the model call limit is reached, stop and report unfinished work. Otherwise send the instructions, tool descriptions, question and relevant history to the model.
2. Return a final answer if the model gives one. For a tool request, check the name, arguments and permissions. Run the function if allowed.
3. Add the request and its matching result, error or denial to the history. Repeat from step 1.

In [vLLM’s Chat Completions example](https://docs.vllm.ai/en/stable/features/tool_calling/), the server returns a request for `get_weather`. The client calls the function. Running that function locally with the published arguments produced “Getting the weather for San Francisco, CA in fahrenheit...” A successful call supplied no temperature. Check the result against the question before accepting an answer.

The division of work varies. As of December 15, 2026, [Claude’s Messages API](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) can run web searches on Anthropic’s servers. One response can include both the request and the search results.

**Check the harness.** In a local replay of the loop with scripted model replies, we replaced `get_weather` with a function returning `MARK-7`. With permission, it ran once and the next model input contained `MARK-7`. When we denied the same request, the function never ran and the next input contained the denial. Counting tool calls alone would miss a result lost from history.
