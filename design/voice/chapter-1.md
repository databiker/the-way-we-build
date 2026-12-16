# Chapter 1
# A machine that predicts

One of the more interesting things about working with artificial intelligence today is how little we need to understand about it to begin doing useful work.

You can open an application, describe a problem in ordinary language and receive a remarkably sophisticated response.

Within a few minutes, you might have written a program, analyzed a dataset, investigated a technical problem or developed the beginnings of an entirely new application.

You can accomplish all of this without knowing how a language model works.

At some point, however, you may find yourself wanting to understand a little more about the technology you're working with.

Why does the same question sometimes produce different answers? Why can a model solve a remarkably complex problem and then make a seemingly elementary mistake? What changes when you select a different model? How much of your project can it actually see? When it modifies a file on your computer, what performed that operation?

These become particularly important questions when we begin to rely on AI to perform work on our behalf.

It's one thing to ask an AI assistant to help you write a piece of software while you're sitting in front of it. It's quite another to design a system that will perform similar work hundreds of times, across a large organization, with people and other systems depending on the results.

How do we establish that the work has been performed correctly? How do we improve the system when it hasn't? How much should it cost? How independently should it operate?

These are engineering questions.

They're also the subject of this book.

## What is a language model?

If you open GitHub Copilot, you'll find a selection of models available to you.

Some may have been developed by OpenAI, others by Anthropic, Google or Microsoft.

You can switch between them while continuing to work within the same application.

If you switch from a GPT model to a Claude model, are you still using GitHub Copilot?

Of course.

So what have you replaced?

You've replaced one of the computational components responsible for much of the intelligence you experience when using the application.

That component is a **large language model**, commonly abbreviated to **LLM**.

A language model is a mathematical model trained to assign probabilities to sequences of language.

Given a sequence of text, the type of language model we'll be exploring throughout this book can calculate a probability distribution over what might come next.

This relatively simple description accounts for a surprisingly wide range of capabilities.

To understand why, it's worth spending a little time examining what actually happens when a language model generates an answer.

## Tokens

Language models generally work with units of information called **tokens**.

A token may represent an entire word, part of a word, a punctuation mark, a number or a combination of characters.

Before a model can process a piece of text, that text is converted into a sequence of tokens by a component called a **tokenizer**.

Consider the following sentence.

> The customer returned the product.

A tokenizer might divide it into the following units.

| Token | Text |
|---|---|
| 1 | `The` |
| 2 | ` customer` |
| 3 | ` returned` |
| 4 | ` the` |
| 5 | ` product` |
| 6 | `.` |

Notice that some of the tokens include a leading space.

Each token corresponds to an entry in a vocabulary and is assigned a numerical identifier.

The exact vocabulary and the way text is divided depend on the tokenizer being used. Different models can represent the same sentence using different sequences of tokens.

A word that appears frequently may be represented by a single token. An unfamiliar technical term may require several.

Source code, mathematical expressions, structured data and different human languages also have different tokenization characteristics.

This becomes relevant quite quickly when working with AI systems.

The amount of information a model can process, the amount of text it can generate and much of the cost associated with using it are measured in tokens.

We'll return to each of these considerations throughout the book.

## How does a model learn?

Consider how we might go about developing a piece of software capable of completing a sentence.

We could begin by writing rules about grammar, maintaining a dictionary and establishing relationships between words.

We might introduce rules governing verb tense, sentence structure and the circumstances under which particular words are appropriate.

We would very quickly encounter an extraordinary number of exceptions.

Modern language models approach the problem differently.

We provide a neural network with large quantities of training material and use a mathematical optimization process to develop its ability to predict the tokens that appear in that material.

The training material may include books, articles, websites, documentation, source code and many other forms of information.

Consider a passage containing the following sentence.

> The capital of France is Paris.

During training, the model can be presented with the beginning of that sequence and evaluated on how much probability it assigns to the token that actually follows.

Initially, its predictions are likely to be quite poor.

We can measure the difference between the probability distribution it produces and the observed continuation using a mathematical function known as a **loss function**.

The training process then makes small adjustments to numerical values throughout the network in an effort to reduce that loss.

These numerical values are known as **parameters**.

The process is repeated across enormous quantities of training material.

Gradually, the model develops increasingly sophisticated representations of the relationships present in that material.

This initial stage of training is generally referred to as **pretraining**.

## What are learned parameters?

You may have encountered descriptions of language models containing billions or even hundreds of billions of parameters.

What are those parameters actually doing?

A neural network contains a collection of mathematical operations that transform numerical representations of information.

Many of these operations involve multiplying and combining numbers. The parameters determine much of how those transformations are performed.

During training, we adjust these values based on the model's performance.

By the time training is complete, the resulting collection of parameters encodes an extraordinary amount of learned information.

This includes patterns associated with language, relationships between concepts, factual associations, programming conventions and many other characteristics of the training material.

There generally isn't an individual parameter responsible for remembering the capital of France, another responsible for knowing how a Python function is written and another for understanding the relationship between revenue and expenditure.

Information is distributed across the network.

The same parameters may contribute to many different capabilities, and a single capability may depend on the interaction of an enormous number of parameters.

This is one of the characteristics that makes understanding the internal behavior of large neural networks such an interesting area of research.

We can describe the mathematical operations performed by the model in considerable detail.

Explaining precisely how those operations give rise to a particular capability or decision remains a much more difficult problem.

## How does the model represent meaning?

The numerical identifiers produced by a tokenizer tell us which tokens are present.

By themselves, they communicate very little about the relationships between those tokens.

To work with those relationships, language models make use of numerical representations known as **embeddings**.

An embedding represents information as a collection of numbers, commonly referred to as a vector.

For example, the initial representation of a token might contain several thousand numerical values.

These values are learned during training and provide a starting point from which the model can perform further calculations.

One of the useful properties of learned representations is that relationships between concepts can be reflected in the mathematical relationships between them.

We can use this property to compare documents, identify related information and develop systems capable of retrieving material based on meaning.

We'll explore those applications later.

Within a language model, however, there's an additional problem to solve.

The meaning of a word often depends on the words surrounding it.

Consider the word *table* in the following sentences.

> The customer reserved a table for dinner.

> The application created a table containing customer records.

The same word is being used to describe two quite different things.

The model needs a way to incorporate information from other parts of the sequence into its representation of the word.

One of the most influential developments in modern machine learning provides precisely this capability.

## Transformers and attention

In 2017, a group of researchers published a paper titled *Attention Is All You Need*, introducing a neural network architecture known as the **Transformer**.

Variations of this architecture underpin many of the language models we use today.

One of its central mechanisms is called **attention**.

Attention allows the model to calculate relationships between different positions in a sequence and use those relationships to combine information.

When processing a sentence, the representation of a particular token can be influenced by information associated with other tokens.

In a language model that predicts the next token, each position can generally draw on information from the preceding positions and itself.

As information moves through successive layers of the network, these representations are repeatedly transformed.

The model can develop increasingly sophisticated representations of the relationships within the supplied information.

This is particularly useful when working with material in which relevant information is distributed across considerable distances.

A function may depend on a variable declared much earlier in a program.

A paragraph may refer to a concept introduced several pages previously.

A question may depend on a decision made near the beginning of a conversation.

Attention provides a mechanism through which information at those earlier positions can influence subsequent computation.

How effectively a model uses that information is a separate and considerably more complicated question.

## Generating an answer

Once the model has processed the supplied sequence, it can produce a numerical score for each possible next token in its vocabulary.

These scores are commonly referred to as **logits**.

A mathematical function called *softmax* can convert them into a probability distribution.

Suppose we supply a model with the following incomplete sentence.

> The developer opened the

An illustrative probability distribution might look something like this.

| Possible next token | Probability |
|---|---:|
| ` file` | 31% |
| ` project` | 22% |
| ` terminal` | 16% |
| ` repository` | 12% |
| ` application` | 8% |
| All other possibilities | 11% |

These numbers are illustrative. An actual distribution would depend on the model, its vocabulary and the complete information supplied to it.

Several continuations are perfectly reasonable.

A separate process, commonly referred to as **decoding**, determines which token to select from the distribution.

Suppose we select ` terminal`.

The sequence now reads:

> The developer opened the terminal

The model can calculate a new distribution over the possible next tokens.

| Possible next token | Probability |
|---|---:|
| ` and` | 34% |
| ` to` | 29% |
| `.` | 14% |
| ` window` | 9% |
| All other possibilities | 14% |

Another token is selected and added to the sequence.

The process continues until a stopping condition is reached.

This approach to generation is known as **autoregressive generation**.

Each new token is generated using the sequence that precedes it, including the tokens the model has already produced.

It's the same fundamental process whether the model is generating a sentence, a computer program, a mathematical explanation or a proposal for a new data architecture.

## Why is predicting the next token so useful?

When people first encounter this explanation of language models, they often find it difficult to reconcile with their experience of using them.

How can a system trained to predict the next token develop the ability to write software, explain scientific concepts or solve a mathematical problem?

Part of the answer lies in the information required to make good predictions.

Consider the following Python function.

```python
def calculate_profit(revenue, expenses):
    return
```

What would you expect to follow the word `return`?

A reasonable continuation would be:

```python
revenue - expenses
```

Several different kinds of information contribute to that prediction.

- The syntax of the Python programming language.
- The relationship between a function's arguments and its implementation.
- The meaning of the word *profit*.
- The relationship between revenue and expenses.
- The mathematical operation required to calculate the result.

All of these relationships can be useful when predicting the continuation of a program.

Now consider the variety of relationships present across millions of books, technical documents, conversations and software implementations.

Improving the ability to predict language across such a broad collection of material creates considerable pressure during training to develop useful internal representations of the things that language describes.

These representations can subsequently support capabilities that extend well beyond completing individual sentences.

A model can apply learned patterns to unfamiliar combinations of information, follow examples supplied within a request and generate solutions to problems it hasn't encountered in precisely the same form.

We refer to this ability to apply learned behavior to new situations as **generalization**.

There is still considerable research into exactly how particular capabilities develop within language models and the circumstances under which they succeed or fail.

What's particularly useful from an engineering perspective is that we can take advantage of many of these capabilities without training a separate model for every task we want to perform.

## How does a model learn to follow instructions?

A model trained to predict the continuation of text isn't necessarily a particularly helpful assistant.

If you provide it with a question, a plausible continuation might be another question, a discussion of the question or an answer written from any number of perspectives.

We generally have more specific expectations of an AI assistant.

We want it to follow instructions, answer questions, produce useful work, acknowledge uncertainty and recognize situations in which it should request additional information.

Model developers use a variety of additional training techniques to encourage these behaviors.

Collectively, these techniques are commonly referred to as **post-training**.

One approach involves providing the model with examples of instructions accompanied by desirable responses.

This is known as **supervised fine-tuning**.

Other approaches make use of feedback about the relative quality of different responses or rewards associated with successful outcomes.

For some tasks, we can establish whether an answer is correct programmatically.

A generated computer program can be executed against a collection of tests. A mathematical solution may be checked by a verifier.

This creates opportunities to use the results of the work itself as a source of feedback during training.

Post-training can have a considerable influence on how a model behaves, even when the underlying architecture remains unchanged.

Two models with similar foundations may differ substantially in their ability to follow instructions, use tools, solve problems and communicate with people.

## Training and inference

There is an important distinction between developing a language model and using one.

During training, the model's parameters are adjusted.

When we use a trained model to generate an answer, we generally leave those parameters unchanged.

The process of running a trained model against an input is known as **inference**.

| Training | Inference |
|---|---|
| Develops or modifies the model's learned capabilities | Applies those capabilities |
| Adjusts learned parameters | Generally uses existing parameters |
| Uses training examples and feedback | Uses information supplied with the request |
| May require substantial computing infrastructure and extended training periods | Takes place whenever we request a prediction |

This distinction helps explain something you may already have observed when working with AI assistants.

You can teach an assistant a new convention, provide several examples and watch it begin applying that convention successfully within the same conversation.

You may even provide corrections and observe a considerable improvement in subsequent responses.

During an ordinary interaction, the model's underlying parameters generally haven't changed.

You've changed the information available to it.

The ability of a model to apply patterns demonstrated within its input is commonly referred to as **in-context learning**.

This is an extraordinarily useful capability.

It means we can influence the behavior of a trained model without going through the considerably more expensive process of modifying its parameters.

Much of the engineering we'll explore throughout this book takes advantage of precisely this distinction.

## What does probabilistic mean?

We've established that a language model produces a probability distribution over possible next tokens.

There are several ways we can use that distribution.

One approach is to select the token with the highest probability at every step.

This is known as **greedy decoding**.

Another approach is to sample from the distribution, giving more probable tokens a greater chance of being selected while retaining the possibility of selecting other tokens.

This is known as **sampling**.

If you've worked directly with a language model through an API, you may have encountered a setting called **temperature**.

Temperature influences the distribution used during token selection.

Lower temperatures concentrate more of the probability on the highest-scoring tokens. Higher temperatures distribute probability more broadly.

Consider an illustrative distribution containing four possible tokens.

| Token | Lower temperature | Higher temperature |
|---|---:|---:|
| A | 78% | 42% |
| B | 16% | 27% |
| C | 5% | 19% |
| D | 1% | 12% |

At a lower temperature, successive generations are more likely to follow similar paths.

At a higher temperature, a wider variety of continuations becomes more likely.

Where a temperature setting of zero is supported, it is commonly implemented by selecting the highest-scoring token.

You might reasonably expect this to make the result completely deterministic.

In practice, even with greedy decoding, differences in numerical computation, serving infrastructure, model versions and the information supplied to the model can affect the result.

A temperature of zero is therefore an insufficient guarantee of reproducibility across a production system.

There is also a more fundamental consideration.

A model can produce the same incorrect answer every time.

Consistency and correctness are separate properties.

## What do the probabilities actually tell us?

Suppose a language model generates the name of a research paper in response to a question.

The sequence of words may be entirely plausible. The title may conform to the conventions of the discipline. The authors may be researchers who have published extensively on the subject.

The paper may never have existed.

This type of behavior is commonly referred to as a **hallucination**.

One of the difficulties in working with language models is that the probabilities involved in generating a response describe the likelihood of particular continuations given the model and its input.

They don't directly establish the probability that a claim about the world is true.

These two things are related. A model's learned knowledge can make a correct answer considerably more likely.

The distinction remains important.

A model may generate an entirely valid SQL query against a table that doesn't exist in your database.

It may accurately describe the behavior of a function from an earlier version of a software library.

It may produce a perfectly reasonable interpretation of a business metric that differs from the definition adopted by your organization.

Each of these problems may require a different solution.

The model may need access to the database schema, the documentation associated with a particular software version or the organization's approved business definitions.

In some circumstances, we can improve the response by supplying better information.

In others, we can establish whether the response is correct by executing a query, inspecting a source or performing an independent calculation.

This is where our attention begins to move beyond the language model itself.

## Probabilistic and deterministic systems

Much of the software we've traditionally developed is designed around deterministic operations.

Given the same inputs and the same relevant starting conditions, we expect an operation to produce the same result.

If we calculate the sum of a column of financial transactions using a precisely defined procedure, we generally expect that calculation to be repeatable.

If we check whether a file exists, we expect the result to reflect the state of the filesystem at the time of the check.

If we evaluate a date against a defined range, we expect the same date and range to produce the same answer.

These properties are extraordinarily useful when building dependable systems.

Language models introduce a computational component with a different set of characteristics.

They can interpret ambiguous instructions, work with unfamiliar material, generate alternative solutions and apply learned patterns to problems for which we haven't explicitly written a procedure.

Their behavior can also be considerably more difficult to predict in advance.

We can take advantage of both approaches within the same system.

| Responsibility | Appropriate mechanism |
|---|---|
| Interpret a request written in ordinary language | Language model |
| Calculate the total value of a set of transactions | Defined calculation |
| Investigate an unfamiliar software failure | Language model with access to relevant tools |
| Check whether a file exists | Filesystem operation |
| Propose a solution to a new requirement | Language model |
| Verify that a table contains no duplicate keys | Defined validation procedure |
| Explain the consequences of a proposed change | Language model informed by relevant evidence |
| Enforce a user's access permissions | Authorization system |

The boundary between these responsibilities is one of the most important design decisions we'll encounter.

A model may be capable of performing a calculation that we can execute more reliably with a few lines of conventional software.

It may also be capable of interpreting a request that would have required an extraordinary amount of conventional software to accommodate.

Understanding where each approach is useful allows us to build systems that take advantage of their respective strengths.

## The difference between a model and a system

Let's return to the application we opened at the beginning of this chapter.

When you use GitHub Copilot, you're interacting with a considerable amount of software in addition to the language model.

Some of that software determines what information the model receives.

Some of it manages the conversation.

Some of it provides access to your development environment, executes commands, modifies files and communicates with external services.

Other components establish permissions, manage resources and determine how the system responds when something goes wrong.

The language model is one component within this larger system.

This distinction becomes particularly useful when something doesn't work as expected.

Suppose you ask an AI assistant to modify an existing implementation and discover that the resulting code violates one of your organization's engineering standards.

There are several possible explanations.

The model may have been incapable of applying the standard correctly.

It may never have received the standard.

It may have received several conflicting versions of it.

The application may have retrieved an outdated implementation as an example.

The system may have had no mechanism for establishing whether the resulting code complied with the requirement.

Replacing the model could improve the outcome.

So could changing the information supplied to it, improving the organization of the repository or introducing an automated validation check.

Each of these represents a different engineering intervention.

As we develop a better understanding of the complete system, we begin to acquire considerably more options for improving it.

## What are we trying to build?

Imagine you've discovered that an AI assistant can successfully migrate an existing data engineering notebook to a new architecture.

You've worked through the implementation together, examined the resulting code and verified that it produces the expected result.

You're satisfied with the work.

You now have another three hundred notebooks to migrate.

What would you need to establish before allowing the system to undertake the remaining work?

You would probably want to understand which information it requires, how it identifies existing dependencies, whether it follows the intended architecture and how it responds to unfamiliar implementations.

You would need a way to establish that the migrated notebooks produce equivalent results.

You would want to understand how often human intervention is required, how long the work takes and how much it costs.

You might also want to identify which parts of the migration can be performed using conventional software, leaving the model to concentrate on the decisions that require interpretation and judgment.

The original successful migration demonstrated a capability.

The remaining work presents an engineering problem.

Throughout this book, we'll explore the principles, practices and emerging disciplines involved in solving problems of this kind.

We'll examine how information is assembled, how language models interact with external systems, how agents operate, how we evaluate their performance and how we design environments in which they can perform useful work.

We'll also examine the economics of these systems, the limits of their capabilities and the decisions we may prefer to retain ourselves.

The technologies involved will continue to change. Models will improve. New tools will become available. Many of the techniques we use today will eventually be replaced.

The underlying engineering question is likely to remain relevant for a considerable time.

**How do we build dependable systems around machines that predict?**

We can begin with one of the most influential aspects of a language model's behavior, and one over which we already have a considerable degree of control.

The information we give it.
