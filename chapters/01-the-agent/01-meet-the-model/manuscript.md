# Meet the model

**Status:** Draft manuscript

It is the engineer's first morning on the team. Before we ask them to change anything, let's find out what they bring to the job.

### 01.01 · Meet the language model

We have two questions for our new colleague.

> What is a software test?
>
> Where does our team keep its tests?

The first is a question about software in general. A test checks whether software behaves as expected. For example, if a program adds two numbers, we might check that adding 2 and 3 produces 5. We do not need to know anything about this team's project to explain that idea.

The second question sounds just as simple. But it is about a particular project, and our new colleague has not seen it. Some teams put tests in a separate folder. Others keep them next to the code they check. Which arrangement did this team choose?

Our illustrated engineer represents a **language model**. The models we use for coding have learned patterns from large collections of training material. During training, many of the model's internal numerical values are adjusted to improve its predictions. One common way to train a generative language model is to ask it to predict the next piece of text, called a token, from the preceding text. Further training can help it follow instructions and perform useful tasks. [A model training example: The Llama 3 Herd of Models, section 2](https://arxiv.org/html/2407.21783v3#S2)

Those learned patterns help a model explain software tests, suggest code and respond to questions. When we give it a question, it generates a response using what it learned and the information supplied for that request. The engineer is our way of picturing that capability; a model is not a person with a career or firsthand experience of our project. Nor does a model's training automatically give it access to the team's current files. [How language models work](https://code.visualstudio.com/docs/agents/concepts/language-models#how-language-models-work)

Imagine the response to the second question is “Your tests are in a folder named `tests`.” What would you need before accepting that answer? A current project file listing showing the relevant tests would be a useful start. Opening one of those files would help establish that it actually contains a test. A folder name guessed from common practice is not the same evidence.

You can make that distinction without opening any software. The first answer can be checked against a known definition and example. The second needs information from our project. Even an answer about a familiar subject can be wrong; the confidence of its wording does not establish its accuracy.

Now we know what the engineer brings on their first morning. But not every model brings the same capabilities.

### 01.02 · Choose the right model

Suppose we need help with a small assignment: explain what a test should expect when a program joins a person's first and last names. Later, we might need help deciding how to change an entire application without breaking its existing behavior. Should we choose the same model for both?

Different language models have different strengths and resource requirements. Some respond quickly and are useful for routine questions and edits. Others are designed to spend more computation on difficult problems, such as investigating a failure or comparing approaches to a large change. The most capable model for one task may not be the best use of time and resources for another. [Choosing a model in VS Code](https://code.visualstudio.com/docs/agents/guides/choose-a-model)

In GitHub Copilot inside VS Code, the chat interface has a model picker. Start with the recommended or default option for your environment. When you want to compare two particular models, select them explicitly from the choices available to your account. Model availability and settings can differ by account and organization. We will open VS Code together later in this chapter. [Model selection in VS Code](https://code.visualstudio.com/docs/agent-customization/language-models)

For now, here is a question whose answer you can check yourself:

> A function joins a first name and a last name with one space between them. For first name Ada and last name Lovelace, give the two test inputs, the exact expected output, and one sentence describing what the test should check. Do not write code.

The expected inputs are “Ada” and “Lovelace”; the expected output is exactly “Ada Lovelace”, with one space between the names. The test should check that the function produces that output.

When you have a chat environment available, try the question in two new conversations with two explicitly selected models. Keep the prompt, application, starting information and other available settings the same wherever possible. Use a practice environment that does not require project files or external actions. If the models offer different recommended settings that cannot be matched, record them: you are comparing two model configurations, not isolating model choice alone. If only one model is available, use the expected answer above to practice checking its response and return to the comparison later.

Record what you observe. You can use a small table like this:

| What to compare | First model | Second model |
| --- | --- | --- |
| Model and relevant settings | — | — |
| Exact inputs and output correct? | — | — |
| Explanation checks the intended behavior? | — | — |
| Time to a usable answer, including corrections | — | — |
| Follow-up prompts or corrections needed | — | — |
| AI credit use, if displayed | — | — |

Do not choose a winner just because one answer is longer, arrives sooner, or comes from a more expensive model. Check correctness first. If both answers meet the requirement, consider the time, usage and help each needed. If one does not, its speed is not much consolation. Copilot uses AI credits to account for usage; consumption depends on the model and the work performed. [Comparing results and usage](https://code.visualstudio.com/docs/agents/guides/choose-a-model#review-the-results-and-choose)

Finish the comparison with a decision: “For this task I would choose ___ because I observed ___.” This exercise has not been run in a live Copilot session for the book. Repeat it if you can; two responses do not establish a general model ranking.

There is another choice we can make without necessarily changing the model. How much work should it do before answering?

### 01.03 · Giving the model time to think

The engineer is standing beside a door. We ask, “What does a door latch do?”

A latch holds a closed door in place by engaging with a fitting in the frame. That is a straightforward explanation. Now we ask a different question:

> The latch moves freely with the door open. Why might it stick when the door closes? Give two possible causes, one simple observation that would help distinguish them, and what you cannot determine from the description alone.

The second question requires more than recalling what a latch is. Perhaps the strike plate, the metal fitting on the frame, was installed too high for the latch. Or perhaps a loose hinge has allowed a previously aligned door to sag. An engineer might look at the gap above the door and check for visible movement at the hinges as the door is gently opened and closed. A sagging door or a moving hinge would support the second explanation; an evenly aligned door with a misplaced plate would support the first. Neither observation is proof on its own. We have described possible explanations, not diagnosed an actual door.

Some models can use additional computation to work through a problem before producing an answer. On models that support it, **reasoning effort** is a setting that influences how much of that computation the model applies. A higher setting can help with difficult tasks, but it can also take longer and consume more resources. It does not guarantee a better answer. Supported settings differ between models, and some models adapt their computation to the task rather than using a fixed amount. [Thinking and reasoning](https://code.visualstudio.com/docs/agents/concepts/language-models#thinking-and-reasoning)

If your selected model supports thinking effort in VS Code, its model configuration menu lets you change the setting. Start with its recommended level. [Model and reasoning settings](https://code.visualstudio.com/docs/agent-customization/language-models#configure-thinking-effort-and-context-size)

Try the sticking-door question twice, when you have access to a model with two available effort levels. Start two fresh conversations with the same model, use the same question and information, and hold the other settings constant. Use the recommended effort for one and a different available level for the other. Compare the usefulness of the proposed causes, the observation that would distinguish them, any unsupported certainty, elapsed time and usage if available. If the effort control is unavailable, do not simulate it by switching models; inspect the example on this page and try the controlled comparison later.

An answer that identifies a plausible cause, suggests how to check it and acknowledges missing information is useful. An answer that confidently declares one cause without evidence is not yet a diagnosis. A longer response may add nothing. These are criteria for the proposed exercise, not reported model results.

The engineer may spend more time thinking about the latch, but there is one question they still cannot settle from our description: what is actually happening at *our* door? A photograph showing the latch and the frame, or an observation of where the two meet, could help.

More effort and more relevant information are different things. To help our engineer do useful work, we need to give them somewhere to work with that information. Let's find the desk.

[Chapter overview](../README.md) · [Next section](../02-from-the-file-drawer-to-the-desk/manuscript.md)
