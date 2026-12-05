# Meet the model

**Status:** Draft outline

Compare language models, model choice and reasoning effort.

### 01.01 · Meet the language model

Give the engineer two questions on their first morning. “What is a software test?” and “Where does our team keep its tests?” Their training helps with the first. To answer the second with confidence, they need to see something from this project. Ask the reader to name one piece of evidence they would accept.

The model is trained to process and generate information; that training does not automatically include our private files, requirements or current environment. The reader should distinguish general knowledge from a project-specific claim backed by evidence.

### 01.02 · Choose the right model

Start with the recommended model. Give two models the same short task and show the reader how to compare the answers. Did each answer the question correctly? How long did it take? Was a follow-up needed? Compare usage or cost when it is visible. The reader should be able to explain why they would keep the default or try another model for this task.

A quick explanation, a code edit and an ambiguous architecture decision can call for different capabilities. A faster model may be sufficient for routine work; a stronger model may be worth trying for difficult reasoning. Compare correctness, elapsed time, credit use where visible and the intervention needed, rather than assuming the costlier choice wins.

### 01.03 · Giving the model time to think

“What does a door latch do?” is easy to answer. “The latch moves freely with the door open. Why might it stick when the door closes?” calls for investigation. On supported models, reasoning effort controls how much computation can go into an answer. Higher effort can take longer, and either answer needs checking. Use that second question twice with the same model, changing only the reasoning effort if the model supports it. Look for an explanation the reader could test at the door. What detail about *this particular door* would help the engineer decide? [Model and reasoning settings](https://code.visualstudio.com/docs/agent-customization/language-models)

More effort may help with difficult problems, but can consume more time and resources. Start with the recommended setting and change it for a reason.

[Chapter overview](../README.md) · [Next section](../02-from-the-file-drawer-to-the-desk/manuscript.md)
