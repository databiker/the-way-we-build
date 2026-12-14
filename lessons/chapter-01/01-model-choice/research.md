# From the name on the screen to a choice of model

Checked 13 December 2026. The photographed desktop app supplied the observation. Public sources support the explanation. The earlier [model report](../04-model/research.md) informed the search. The links below identify the evidence used here.

## Inside a language model

- **P** · [How OpenAI develops models](https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/), section on learning. The training procedure changes numerical parameters, often called weights. Running the model uses the resulting values. This is an account of a general mechanism, with no claims about a named model’s size or private training data.
- **I** · [Google, language models](https://developers.google.com/machine-learning/crash-course/llm), definitions of tokens and probability. A word or part of one can be a token. Several continuations may be plausible.
- **T** · [Google, large language models](https://developers.google.com/machine-learning/crash-course/llm/transformers), opening and self-attention. Scale includes the number of parameters. Relationships across the input can affect a prediction. Avoid a universal parameter threshold.
- **J** · [Hugging Face, text generation](https://huggingface.co/docs/transformers/llm_tutorial), generation. A generated token extends the sequence for the next prediction. This is a conceptual description of ordinary autoregressive generation. Displayed words need not match token boundaries.
- **K** · [GitHub, context management](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management), what counts toward context. Instructions, messages and returned results can contribute to the input on one call. Their presence doesn't guarantee their use.
- **E** · [GitHub, the agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop), model and tool interactions. A response can request an operation. The software around the model handles execution. The SDK illustrates the relationship without disclosing private app internals.
- **R** · [GitHub Chat application card](https://docs.github.com/en/copilot/responsible-use/chat), training data and limitations. GitHub describes training on text and code, as well as the possibility of incorrect suggestions. This supports the general explanation without revealing any particular model’s training corpus.
- **L** · [Google ML glossary, inference](https://developers.google.com/machine-learning/glossary#inference), LLM definition. Applying the trained model to produce a response is inference.
- **V** · [Earlier view of activity details](../../before-i-type/research.md), observation F. A view can expose returned text. The conditional advice covers the case where a label is all the reader sees.

## Reading names and making choices

- **O** · Observed desktop controls. A model name appeared below a blank message box. No private screen capture, identifiers or inference log are reproduced. The screen establishes a selection at that moment.
- **A** · [GitHub, app sessions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions), choosing a model. See the picker below the prompt. With Fusion the list of participating models may be inspected by hovering over the effort below the response.
- **G** · [GitHub, model overview](https://docs.github.com/en/copilot/concepts/models/overview), model choice and utility models. Auto can delegate choice. A separate model can supply a chat title.
- **H** · [GitHub, supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models), model and provider table. OpenAI develops GPT models, Anthropic develops Claude, Google develops Gemini. The catalog includes several variants within each family. Availability can depend on the app, plan and policies.
- **F** · [GitHub, Auto](https://docs.github.com/en/copilot/concepts/models/auto-model-selection), availability and routing. Auto and Fusion have distinct product descriptions. Neither is a fourth family. Avoid promising either control on every screen.
- **C** · [GitHub, AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison), sections on general work, quick responses and deeper reasoning. GitHub lists different intended uses within a family. For example, it suggests Claude Haiku for lighter tasks, Sonnet for general tasks and Opus for harder reasoning. These groupings can change and don't predict the winner on a specific task.
- **B** · [GitHub, model prices](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing), how pricing works and rate tables. Input, cached data and output can have different rates. More than one turn can contribute to usage. Plans differ. No price or credit allowance is assumed here.

## Limits

The sources explain the distinctions and offer starting points. None establishes the best model for this reader's jobs. No benchmark or paid session was run. No public evidence identified the model that served a private reply, all information it received or why it produced particular words. An illustration can explain the logic without pretending to reproduce a private session.
