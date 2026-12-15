# Chapter 1 · A machine that predicts

*Why we are writing The Way We Build.*

We have machines that can write software, interpret documents, investigate problems and produce things that previously required a person to do the work. We can describe what we want in language, give the machine access to information and tools, and watch it attempt the task.

Sometimes the result is extraordinary. Sometimes it is wrong.

That would be a manageable limitation if all we wanted was a helpful conversation. But what happens when we want to make these machines part of the way we actually do work? When the output is something another person or system depends on? When there are hundreds of tasks to complete, rather than one interesting interaction?

A demonstration that a machine **can** do something is not evidence that we can **depend** on it to do that thing.

That is the problem this publication exists to explore.

![The workshop, with a worker, tools, instructions and an inspection press.](../../../design/places/workshop.png)

## A different kind of machine

A large language model, or LLM, is a machine learning model trained on large amounts of data to learn patterns in language and other represented material, such as code. In this book, we focus primarily on the generative language models used by AI assistants and agents.

With conventional software, we write instructions that specify a computation. We can write a program to sort a list, count records or enforce a rule.

With a language model, we have another way to obtain a computation. We can describe a task to a model whose behavior was learned during training. We can give it instructions, examples and evidence without writing every operation it will perform.

This is not a clean division between predictable old software and unpredictable new software. Conventional software can fail, incorporate uncertainty or learn from data. A language model is itself implemented in software. What differs is how we obtain much of its behavior: through learned numerical parameters and the information supplied at execution time, rather than a task-specific procedure we wrote ourselves.

It is worth understanding what that actually means.

## What is an LLM doing?

Before a model can respond, text is converted into small units called **tokens**. A token can be a word, part of a word, punctuation or another unit in the model's vocabulary. Each token is represented by an integer ID; inside the model, those IDs are mapped to numerical vectors.

In a common architecture called a **transformer**, layers of learned mathematical operations transform those representations. A mechanism called attention lets the representation of one token incorporate information from other tokens it is allowed to attend to. Other operations transform those representations further. The result at the current position is a set of scores, one for each possible next token in the vocabulary.

These scores, called logits, can be converted into a probability distribution: probabilities that sum to one over the vocabulary. A generation procedure selects a token, adds it to the sequence and repeats until it stops. That is why earlier generated tokens can influence later ones, and why changing the supplied context can change the output even when the model's weights stay the same.

![The model uses fixed weights to score next tokens for “The sky is”. In this example softmax assigns blue 50%, gray 30% and clear 20%. Choosing blue adds it to the sequence. Predict again using the longer context unless generation stops.](generation.png)

This is the basic generation mechanism of an autoregressive language model. It does not describe every form of language model, the entire training pipeline or every feature of a modern AI product.

**Training** is the process that adjusts the numerical parameters, also called weights. In next-token pretraining, the training data supplies a target token. The model predicts a distribution, a mathematical loss measures how poorly that distribution predicts the target, and an optimization procedure adjusts the weights to reduce that loss over many examples. Additional training can shape a model's instruction following, reasoning behavior and other capabilities.

**Inference** is using the trained model to compute an output. Ordinary instructions do not change the weights. They change what the model receives and, potentially, what it produces.

The distinction matters because it gives us a new way to influence a computation. We can change the information supplied to a model without retraining it.

The open [GPT-2 reference implementation in llm.c](https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/train_gpt2.py#L162-L190) makes the distinction visible: its forward function computes vocabulary scores, while the separate [generation function](https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/train_gpt2.py#L273-L296) selects and appends tokens. This is implementation evidence, not an executed trace of a proprietary assistant.

## Why can prediction become useful work?

Predicting a continuation sounds like a surprisingly modest mechanism for a machine that can generate software or analyze a document. Predicting varied training text rewards learning patterns in the relationships and procedures expressed in it. When a prompt describes a task, a continuation can itself be a useful artifact, such as code or an analysis. Neither the training objective nor a plausible continuation guarantees understanding or successful execution.

In 2020, the researchers behind GPT-3 demonstrated that the same trained model could perform a range of tasks by receiving instructions or examples as text, without updating its weights for each task. Results varied: some tasks worked well, others did not. Later work on instruction following demonstrated that additional training could make models better at responding to human requests.

Those results help explain why the LLM is interesting as an engineering component. The same learned system can respond to many kinds of requests. It does not need a separately programmed procedure for each new task. The information it receives can change which behavior it exhibits.

This is also why describing a model as a random word generator is misleading. Its predictions are structured by learned relationships and the supplied context. It can exhibit sophisticated behavior, including reasoning and problem solving. How capable it is at a particular task remains an empirical question.

## What does probabilistic mean?

A probabilistic prediction is not the same thing as a random execution.

A model assigns scores to possible continuations. The generation procedure may select the most likely next token or sample from the distribution. Different sampling choices can produce different outputs. Changing the context can also change the distribution itself.

We can sometimes make generation more repeatable by choosing a suitable decoding procedure. But repeatability and correctness are not the same property. A model could produce the same incorrect answer every time.

![Three runs start with “The sky is” and the same illustrative probabilities. Taking the highest probability gives blue every time. Sampling might give gray, blue, blue. The sky outside is gray. The 50% chance of drawing blue says how the token is chosen, not how likely the answer is to be true.](probability.png)

And the probability of a token is not the probability that a complete answer is true. A plausible continuation can contain an error, a missing requirement or a statement unsupported by the available evidence.

That distinction is at the heart of our engineering problem. An instruction can influence a model's behavior. It does not, by itself, establish that the instruction was followed.

## The difference between a model and a system

The model is not the whole machine we interact with.

An application can assemble information for the model to use. It can expose tools that read files, run programs and make changes. It can preserve the state of a task between calls. It can check what actually happened, decide whether to continue and stop when something is wrong.

![The system supplies a goal and context. The model can answer directly or request a tool. The system checks permission before acting and records the result or denial. Check the answer, result or denial against the criteria. Accept when met, hold or escalate on failure or doubt, or safely retry with new evidence.](system.png)

A model might propose a change to a piece of software. A tool can apply that change. A test can check specified behavior. The application can prevent deployment when the test fails.

The model's statement that the work is finished is not equivalent to the evidence produced by the test. Even passing tests is only evidence about what those tests cover. Some work has no decisive automated check: code, another model or a person might examine the evidence, and any of them can miss errors. Where a check is incomplete or shares the producing model's blind spots, a dependable system may need to limit use, seek further review or record the result as unresolved.

This is where the engineer has leverage. We can influence how the model approaches work, provide the capabilities it needs, constrain the actions it can take and independently check the consequences.

Not every task needs an autonomous agent, memory store or elaborate workflow. Sometimes one model call with a well-chosen input is sufficient. Complexity should follow the problem, not the other way around.

## Why this matters now

The question is not hypothetical. Organizations developing and deploying these systems are encountering it themselves.

OpenAI's February 2026 [harness engineering report](https://openai.com/index/harness-engineering/) describes an internal software project in which engineers concentrated on the environment, tools, constraints and feedback needed to enable coding agents. The case is useful evidence that model capability alone did not supply everything required for the work. It is one project's experience, not a universal claim about productivity.

In November 2026, OpenAI [reported internal measurements](https://openai.com/index/research-acceleration-jagged-frontier/) of autonomous agent success across research tasks. The report estimates successful completion without human intervention for delegated tasks observed from August 1 to October 18, 2026, and finds substantially higher success for monitoring training runs than for writing inference and serving code. These are estimates from a specific internal setting; the kinds of tasks researchers choose to delegate can also affect the measurements. A single claim about agent capability would conceal the variation an engineer needs to understand.

Dependability must therefore be defined against the work and its conditions. We need to define success, operating conditions, acceptable failure and when the system must decline or escalate. We also need evidence about how often success occurs and what consequences a mistake can have. A system might tolerate imperfect first attempts if it reliably detects and corrects them. But the checks, recovery steps and stopping rules themselves need evidence of effectiveness, especially against failures they might miss. Conversely, a high average success rate can be inadequate for a task where undetected failure has serious consequences.

Researchers at [METR](https://metr.org/time-horizons/) estimate task-completion time horizons by fitting success probability against the duration a human expert would need for the task. Their 50% and 80% horizons describe different reliability thresholds over a suite of mainly software, machine learning and cybersecurity tasks, not general production reliability.

These investigations point toward a change in engineering attention: from what models are capable of, toward what systems we can build with them and what evidence would justify relying on those systems.

## What are we trying to understand?

This publication is an investigation into that engineering discipline.

How do we decide what the model gets to see? How do we give it capabilities without handing over uncontrolled authority? How do we preserve the progress of work, recover from interruptions and tell whether a result is correct? What evidence lets us improve the system without confusing a successful demonstration with dependable production?

These questions lead us into context engineering, harness engineering, tools, state, memory, evaluation and observability. The terminology will evolve. Some techniques will become unnecessary as models improve. Others may become more important.

We are not trying to assemble the most complicated agent. Nor are we trying to memorize every new framework. We are trying to understand what makes a system worth depending on.

The experiments behind this publication are part of that investigation. We use AI to help produce it, and our failures and evidence are material for learning, not proof that we have solved the problem.

**How do we turn machines that predict into systems that produce work we can depend on?**

That is where we begin.

One immediate engineering question is what information we supply to the model. Its weights are largely outside the application engineer's control at inference time, but its input is not. What does a particular task require the model to know? Who selects that information, and how would we know that missing or misleading context affected the result?

That is the question of context. We will investigate it next, not because it happens to be a term in an AI glossary, but because it is one of the first engineering levers available to us.

---

### Sources and further reading

- Karpathy and contributors, [llm.c GPT-2 reference implementation, pinned revision](https://github.com/karpathy/llm.c/blob/f1e2ace651495b74ae22d45d1723443fd00ecd3a/train_gpt2.py), attention and transformer block (lines 65–115), forward pass (162–190) and generation (273–296). Inspected source, not an executed model trace.
- Brown et al. (2020), [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165), abstract: in-context task performance with unchanged weights, including limitations.
- Hugging Face, [Generation with LLMs, v4.34.0](https://huggingface.co/docs/transformers/v4.34.0/llm_tutorial), “Generate text”: conditional next-token distribution and generation loop; [Generation strategies, v4.52.2](https://huggingface.co/docs/transformers/v4.52.2/generation_strategies): greedy selection and sampling.
- OpenAI (2022), [Aligning language models to follow instructions](https://openai.com/index/instruction-following/), results and limitations.
- OpenAI (2025), [Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/), training and evaluation incentives for guessing.
- Anthropic (2024), [Building effective agents](https://www.anthropic.com/research/building-effective-agents), system components and simplicity; the page notes that its tooling has since evolved (see its introductory note).
- OpenAI (2026), [Harness engineering](https://openai.com/index/harness-engineering/), and [Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/), specific internal cases.
- METR (September 8, 2026 snapshot), [Task-completion time horizons](https://metr.org/time-horizons/), methodological details and limitations. The snapshot is no longer actively updated.

[Research and production record](record.md)
