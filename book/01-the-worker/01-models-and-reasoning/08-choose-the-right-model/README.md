# Choose the right model

**Guide ID:** 01.02

**Status:** Illustrated draft

![Task tiles match a quick edit to fast responses, a hard investigation to reasoning capability and a screenshot to image input. A shared table task branches to two constructed model answers: A includes the Closed customer Ben and fails; B returns Ava and Mia and passes. A decision panel puts correctness before time including repairs and reported usage cost.](01.02-choose-the-right-model.png)

Which model should you use? Start with what the job needs. Models differ in capability, response time, input capacity and cost. A quick edit may suit a fast model; an investigation with several dependent steps may benefit from stronger reasoning. These are starting points for a choice, not permanent rankings. [Model trade-offs](https://code.visualstudio.com/docs/agents/concepts/language-models#choose-the-right-model)

The three tiles show the first filter. Explaining a screenshot needs image input; writing a reply needs text output. The supplied material and room for the answer must fit the model's **context window**, the amount it can process in one request. A bigger window makes room; it does not find missing project facts for you. Check the model's current capabilities and what your application exposes. [Input capacity and limits](https://code.visualstudio.com/docs/agents/concepts/language-models#context-window)

Then compare results you can check. In the picture, both candidates receive the same instruction and the same three rows. You can establish the expected answer yourself: Ava and Mia are Active; Ben is Closed. Model A's answer includes Ben, so it fails the rule. Model B's answer passes this check. The answers are constructed illustrations, not results from real models. Neither letter stands for a fast, expensive or reasoning model.

A useful comparison keeps the prompt, supplied information and starting state the same. Use fresh conversations without another candidate's answer, and keep the surrounding application, instructions, tools and permissions equivalent. Record the exact models and settings. This isolates the model choice more fairly; changing the whole setup tests that whole setup. [Preparing a comparison](https://code.visualstudio.com/docs/agents/guides/choose-a-model#prepare-a-small-task)

Read the right-hand panel in order. Correctness comes first. If both results meet your requirements, compare the time to a usable answer—including your review and repairs—and the reported usage cost including follow-ups. A quick first reply can lose its advantage after corrections. Treat unavailable cost information as unknown. For recurring work, try more than one representative task before adopting a default; one successful answer is limited evidence. [Evaluating the results](https://code.visualstudio.com/docs/agents/guides/choose-a-model#review-the-results-and-choose)

If you have no reason to override your application's recommended default, start there. In VS Code, the chat model picker offers the models available to your account and organization. Automatic selection can change the model, so use explicit individual models when you want to compare particular candidates. Setup and interface practice come later. [Choosing an available model](https://code.visualstudio.com/docs/agent-customization/language-models#options-for-choosing-a-model)

A more capable model still needs the relevant information and a checked result. If it misses a requirement, inspect what you supplied before changing models. Choosing a model is also distinct from adjusting how much reasoning a supported model can spend on the task—the next guide's question.

**Choose a model that does this job well within your time and cost budget.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next: Giving the model time to think](../09-giving-the-model-time-to-think/README.md)
