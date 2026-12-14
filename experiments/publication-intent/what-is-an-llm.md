# What is an LLM? — publication pilot

Status: draft; independent review and illustration pending.

## Commission
Question: What is an LLM?
Intent decision: establish the computational primitive behind our central investigation, not a product menu, model-selection lesson or encyclopedic taxonomy. Prior work: [#48](https://github.com/databiker/the-way-we-build/issues/48) and [#434](https://github.com/databiker/the-way-we-build/issues/434). Full artifact comparison is pending; this is a pilot, not another commissioned final guide.

## Research
One researcher consulted the sources below on 2026-12-14. External research skills and independent sessions were not executed.
- [Brown et al., Language Models are Few-Shot Learners (2020), abstract and §1](https://arxiv.org/abs/2005.14165): GPT-3 demonstrated multiple tasks specified in text with no weight updates, with uneven performance. Historical evidence, not a benchmark of current models.
- [Hugging Face, Generation strategies, v4.52.2](https://huggingface.co/docs/transformers/v4.52.2/generation_strategies): greedy selection differs from probability-based sampling. Documentation, not an executed trace.
- [OpenAI, Aligning language models to follow instructions (2022)](https://openai.com/index/instruction-following/): post-training improved instruction following and reduced some errors but did not eliminate them. One historical training approach.
- [OpenAI, Why language models hallucinate (2025)](https://openai.com/index/why-language-models-hallucinate/): training and evaluation incentives can encourage guessing; one explanation, not an exhaustive account of error.
- [Anthropic, Building effective agents (2024)](https://www.anthropic.com/research/building-effective-agents): tools, retrieval, memory and orchestration augment the model; complexity should serve a need. Practitioner guidance, not a universal comparative trial.

Intent decision: prioritize the relationship between learned parameters, supplied context, predicted tokens and correctness. Separate model from runtime and probabilistic prediction from sampling. Defer model brands, architecture details, pricing and exhaustive training methods.

## Synthesis
A generative autoregressive language model computes a conditional distribution over tokens. Training changes parameters; inference uses parameters and supplied context to compute continuations. Decoding selects tokens. The same learned machinery can support many tasks described in context. Post-training shapes behavior; external tools and runtime extend it. Correctness is not equivalent to likelihood or repeatability. Reliability is a property to establish for a defined task and system, not infer from fluent generation.
Intent decision: organize the explanation around capability and its limits without suggesting the model is merely random or incapable of reasoning. No measured experiment or proprietary internals claimed.

## Draft

### What is a large language model?

A large language model (LLM) is a machine learning model trained on large amounts of data to learn patterns in language. The generative models that power many AI assistants can take a sequence of tokens and predict how it might continue.

What makes this interesting is not simply that a computer can generate text. It is that one learned model can perform many different kinds of work without a programmer writing a separate procedure for each one. A question, a document, a request to write code and an instruction to compare two things can all be expressed as inputs to the same machinery.

### What does it actually do?

A tokenizer converts text into tokens: pieces of words, punctuation and other units. The model uses its learned numerical parameters and the tokens it can see to calculate scores for possible next tokens. These scores can be converted into probabilities. The generation software selects a token according to a decoding strategy, appends it to the sequence, and repeats the process until a stopping condition.

Training adjusts the model's parameters. Inference uses those parameters and the current input. Giving the model new instructions or evidence normally changes the input, not its weights.

Many assistants also undergo post-training that improves their ability to follow instructions. Next-token prediction describes the generation mechanism, not the entirety of training or the limits of what the model can learn.

### Why does context matter?

The model's predictions depend on the sequence it receives. Change that sequence and you can change the distribution of possible continuations. An instruction, demonstration or relevant source can change what the model does without modifying its parameters. This makes context an important engineering input.

### What does probabilistic mean?

The model scores multiple possible continuations. A decoding strategy can sample from them or choose the highest-scoring token. A probabilistic model is not necessarily random at every execution. Even identical, repeatable output can be wrong. A high token probability is not proof that a statement is true or a task was completed correctly.

### Why does this matter for engineering?

Conventional programs and models can both fail. But with an LLM, the engineer can express a task through context without specifying every operation that produces the answer. That flexibility is powerful; it also means supplying an instruction is not the same as implementing or verifying it.

A model may generate code that passes tests, or code that merely looks plausible. Tools can execute the code. Tests can establish specific properties of the result. The surrounding software can limit actions and decide whether to accept, retry or escalate the work.

The model is a component, not the complete system. Our central engineering question starts here: how do we use learned, probabilistic computation to build systems whose work we can depend on?

## Planning and review
Intent decision: one potential illustration should show context + learned parameters -> distribution -> token selection -> append/repeat, with a separate boundary for runtime and verification. No decorative example or artwork commissioned before independent review.
Self-review: direct answer and mechanism present; distinction between prediction and sampling present; production implication follows without promising reliability. Prior artifact comparison, independent source/editor and neutral reader reviews, and illustration are BLOCKED/pending. This is not an accepted publication.
