# What is a model?

I open the GitHub Copilot app and there is the name of a model below the empty box. A language model is the part of this system that generates a response using patterns learned during training and information supplied now. GitHub provides the app and can offer models made by different companies. Changing models changes which trained system I ask to take on the work.

## What makes it a large language model?

LLM stands for large language model. The word large refers in part to the vast number of adjustable numerical values inside it, called parameters. During training, software repeatedly adjusts these values so the model gets better at predicting pieces of language from examples, including code. The resulting numbers and the calculations that use them are what let a model respond to a sentence it has never seen. [P, I, T, R]

When I use the trained model, it receives context, the material available for this particular response. My question may arrive along with instructions, earlier messages and results returned from files. Using a trained model to make a prediction is called inference. Supplying another line can change a reply without changing the learned parameters. [K, P, L]

For text generation, the model processes small pieces called tokens. A token might be a word, part of a word or punctuation. It estimates how likely different tokens are to come next given the input. A token is selected and added to the sequence. The next prediction can take account of that choice as well as the earlier material. Repeating the operation can generate paragraphs, code or a request for software to do something. A request to read a file and the successful result of that read are separate events. A plausible answer can be wrong. [I, T, J, E, R, V]

## Why are there so many names?

A family groups related models from one developer. OpenAI makes GPT, Anthropic makes Claude, and Google makes Gemini. Within each family, different releases and variants can serve different needs. A version number is meaningful within a developer's naming scheme. It offers no common measure of ability across families. Developers can make different choices about training and design. Even within one family, some options prioritize quick responses, some are meant for everyday work, and others for working through hard problems. [H, C]

A named selection requests that model. Where offered, Auto lets Copilot choose. Fusion can coordinate more than one model for a task. Check the details for the particular response before attributing it to a model. In the desktop app with Fusion, hover over the effort label below the answer. A menu alone cannot confirm which model produced a reply or what files it saw. Available choices vary with the app, plan and organization. [A, H, G, F]

## How do I choose?

First ask what makes the task difficult. For an everyday request, try a general model or let Copilot choose if that option is available. For routine work whose result is easy to check, try a quick, lightweight model. For a task that requires weighing competing explanations or following several interacting decisions, try one designed for deeper reasoning. Those descriptions are starting points. No family is uniformly best at a given kind of work. [C, F]

A missing fact and a hard inference call for different interventions. If the answer relies on a fact the model lacks, supply it or have the software retrieve it. A different model might be better at asking for it but can't reliably know the private fact from a name. If the facts are present and the model keeps missing a connection, trying another model is reasonable. Check what it produces against the actual evidence. [K, E, C]

The most expensive model is a poor universal default. The cost of the whole task depends on the rates and on how many tokens are used, including retries. An expensive model can justify the difference if it avoids enough corrections or gets difficult work right more reliably. For repeated work, set a success check, keep the request, input and other settings steady, and compare models on several familiar tasks. Look at correct results, time, corrections and usage to get to a result you can accept. The right choice may change with the work. [B, E, C, editorial recommendation]

All evidence labels refer to the [source report](research.md). Model lists change more quickly than these questions.
