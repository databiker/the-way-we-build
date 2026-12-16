# [What is the difference between a model and a harness?](https://github.com/databiker/the-way-we-build/issues/556)

A language **model** predicts what comes next. Training adjusts the numbers in that calculation, called [parameters or weights](https://help.openai.com/en/articles/7842364-how-chatgpt-and-our-foundation-models-are-developed). During **inference**, software runs the model with those weights and the current input to estimate the probability of each possible next token. Choosing a token and repeating the calculation builds a response.

The [**harness**](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) is the software that prepares the input and acts on the response. It can describe a tool to the model, receive a request to use it, decide whether to run it and include the result in the next input. Different feedback can change the next prediction while every weight stays fixed.

In [SWE-agent’s 2024 study](https://arxiv.org/pdf/2405.15793v3#page=19), the model could request an edit by giving line numbers and replacement text. Figure 11 shows an edit that removed `orientation_strategy` from a function’s arguments while the function still used it. The editor ran a code checker, undid the change and returned `F821 undefined name 'orientation_strategy'`.

With the same GPT-4 Turbo version (`gpt-4-1106-preview`), the researchers reported that SWE-agent resolved [18% of 300 SWE-bench Lite tasks with the check and 15% without it](https://arxiv.org/pdf/2405.15793v3#page=6). The check can also block the first step of a valid two-step change. Record the editor settings alongside the model version when comparing success rates.

**To investigate a missing edit**, replay that request on two copies of the original file, changing only whether the editor checks the code. Before calling the model again, inspect both files and the feedback. Expect the unchecked copy to keep the edit and the checked copy to retain the original. That would locate the difference in the harness even with identical model output.
