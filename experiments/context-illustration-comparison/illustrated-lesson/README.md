# What does a language model know right now?

Imagine asking an AI assistant a question about a project you've been working on for several months.

Yesterday, you discussed a change to the project. You updated the documentation, revised the requirements, and agreed on a new direction.

Today, you ask the assistant to continue where you left off.

It confidently starts working toward the old requirements.

What happened? Did it forget? Did it misunderstand you? Did it read the wrong document?

Before you can answer those questions, you need to understand what a language model knows at the moment you ask it to do something.

## Two ways a language model gets information

A language model draws on two broad sources of information when it generates a response.

### What it learned during training

During training, a language model processes large amounts of information and learns patterns in language, relationships between concepts, and ways of solving problems.

These patterns are encoded in the model's parameters.

This is why you can ask a language model to explain photosynthesis, write a SQL query, or describe how a bicycle works without first providing it with a textbook.

Researchers sometimes call this **parametric knowledge**.

This knowledge has limitations. It can be incomplete, inaccurate, or outdated. It also generally doesn't include the private details of your project or a decision you made yesterday.

### What it receives when it runs

When an application asks a language model to generate a response, it supplies information for the model to work with.

That information might include:

- Your question.
- Instructions about how the assistant should behave.
- Previous messages in your conversation.
- Documents retrieved from a knowledge base.
- Results from a database query.
- Descriptions of tools the model can use.
- Information saved from previous sessions.

Together, these form the model's **context**.

Context allows a model to work with information it may never have encountered during training. It can also change from one request to the next, even when the underlying model stays exactly the same.

![A clockwork brain represents the learned ability to interpret a limit. A note on the desk sets a maximum of three guests per booking. The reply applies the rule by allowing a third guest and blocking a fourth.](01-training-and-context-revised.png)

*Suppose yesterday’s project change was a new booking limit. Training helps the model interpret “at most.” The context for this call supplies the number three.*

## What happens when you send a message?

When you interact with an AI assistant, you're interacting with an application that uses a language model.

That application has responsibilities of its own.

It may maintain your conversation history, search your files, manage permissions, retrieve memories, and decide which tools are available.

Before it calls the model, it assembles the information the model will receive.

A single call to the model is often called an **inference request** or **model invocation**.

During that invocation, the model generates its response using its learned parameters and the context available to it.

An AI assistant may make several model invocations while completing a single task. Each invocation can receive a different collection of information.

![Call 1 includes a booking question and a description of the lookup tool. The model requests a lookup. The application runs the tool and adds the revised requirements to the question for Call 2.](02-one-message-two-calls.png)

*On the first call, the model gets a description of the tool. The three-guest rule reaches the model on the second call, when the application includes the lookup result.*

## Having access to information is different from seeing it

Suppose an AI assistant has access to your company's entire documentation library.

The library contains thousands of documents, including the updated requirements for your project.

Does the model know about the change?

That depends on what happens between your request and the model invocation.

Consider three different situations.

| Situation | What the model receives |
|---|---|
| The application retrieves the updated requirements. | The current requirements. |
| The application retrieves an older version. | The previous requirements. |
| The application retrieves neither document. | Whatever other information is available in its context. |

The same model, responding to the same question, can produce very different answers in each situation.

The documentation library hasn't changed. Your permissions haven't changed. The model hasn't changed.

The information supplied to the model has.

## Seeing information doesn't guarantee the model will use it

There is another complication.

Even when the application supplies the correct information, the model may fail to use it.

In a study called [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), researchers investigated how language models use information within long inputs.

They gave models a question and a collection of documents containing the answer. They then changed the position of the relevant document.

Several of the models performed better when the relevant information appeared near the beginning or end of the input. Their performance declined when that same information appeared in the middle.

The information was available in every case.

Its position influenced how effectively the model used it.

The results varied across models and tasks, but they illustrate an important distinction. Supplying information and successfully reasoning with that information are separate problems.

![The same supporting page appears first, in the middle and last among five documents. The question and the order of the other four pages stay fixed. Several models performed worse in the middle, with variation by task and model.](03-evidence-position.png)

## Three questions worth asking

When an AI assistant produces an unexpected answer, it can be helpful to distinguish three things.

| Question | What you're investigating |
|---|---|
| **What could the system access?** | The information available through its files, databases, tools, memory and permissions. |
| **What did the model actually receive?** | The information assembled for this particular invocation. |
| **What did the model successfully use?** | The information reflected in its reasoning and resulting behavior, to the extent you can establish that through observation and testing. |

Each question leads you toward a different part of the system.

If the updated requirements were inaccessible, you might investigate permissions.

If they were accessible but never supplied, you might investigate retrieval.

If they were supplied but overlooked, you might investigate how the information was organized, what other instructions were present, or whether the model could perform the task reliably.

The answer alone rarely tells you which problem occurred.

## Why this matters

When we use AI assistants, it's natural to think of them as individual entities with a continuous understanding of our work.

The experience of having a conversation encourages that impression.

Behind that experience is a system that repeatedly assembles information, invokes a model, processes the result, and decides what to carry forward.

Every one of those decisions can influence the outcome.

Once you understand that, a different engineering question begins to emerge.

**How do we ensure that a language model has the information it needs, in a form it can use, at the moment it needs it?**

That is the question at the heart of context engineering.