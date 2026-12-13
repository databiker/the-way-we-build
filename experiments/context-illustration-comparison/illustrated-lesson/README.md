# What does a language model know right now?

You’re testing an AI assistant for a booking app. Yesterday you changed the limit to three guests per reservation. Today the assistant still says four guests are welcome.

You check the search results. The assistant found the new rule. How could it miss a sentence it just found?

A language model draws on what it learned during training and what it receives each time the application asks it to respond. The application can find a document and leave out the very sentence you care about.

To find out what happened, follow that sentence from the search result to the answer.

## Two ways a language model gets information

A language model draws on two broad sources of information when it generates a response.

### What it learned during training

During training, a language model processes large amounts of information and learns patterns in language, relationships between concepts, and ways of solving problems.

The model stores these patterns in numbers called **parameters**.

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

In the picture below, read “Tool finds requirements” as the name of a tool the model can request. In Call 1 the model knows how to ask. Only after the application runs the tool can Call 2 include what it found.

![Call 1 includes a booking question and a description of the lookup tool. The model requests a lookup. The application runs the tool and adds the revised requirements to the question for Call 2.](02-one-message-two-calls.png)

*On the first call, the model gets a description of the tool. The three-guest rule reaches the model on the second call, when the application includes the lookup result.*

## Having access to information is different from seeing it

In the illustration, the lookup succeeds and the application passes the three-guest limit along. Now imagine reading the records of three different attempts. In each one, the current rule is in the library and the assistant has permission to read it.

| What the lookup returned | What the application sent in Call 2 |
|---|---|
| Only the heading “Booking rules” | Only the heading |
| The heading and the three-guest limit | Only the heading |
| The heading and the three-guest limit | The heading and the three-guest limit |

**In the first two attempts, the application sends the same text in Call 2. Would you fix them the same way?**

In the first attempt, check why the search returned only the heading. In the second, search already found the limit. Follow the step that selected which parts of the result to send. A better search could still leave you with just the heading.

Even the outgoing request has a limit as evidence. Some services can [remove earlier tool results](https://platform.claude.com/docs/en/build-with-claude/context-editing#tool-result-clearing) before running the model. Check whether the service records which results it removed. If all you have is the outgoing request, that’s the last place you can confirm the rule appeared. What reached the model is still an open question.

## Seeing information doesn't guarantee the model will use it

Suppose you confirm that the model received the three-guest limit. It might still allow a fourth guest.

In [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), researchers gave models a question and a set of documents. One contained the answer. They moved that document within the set and measured how often the models answered correctly.

Several models answered more accurately when the relevant document appeared near the beginning or end than when it appeared in the middle. Results varied by model and task. The study gives you a reason to test placement. It cannot tell you why a particular booking went wrong.

The illustration uses five cards to make the change easy to follow. The researchers tested sets of 10, 20 and 30 documents.

![The same supporting page appears first, in the middle and last among five documents. The question and the order of the other four pages stay fixed. Several models performed worse in the middle, with variation by task and model.](03-evidence-position.png)

## Three questions worth asking

When an AI assistant produces an unexpected answer, it can be helpful to distinguish three things.

| Question | What you're investigating |
|---|---|
| **What could the system access?** | The information available through its files, databases, tools, memory and permissions. |
| **What did the model actually receive?** | Which version the lookup returned, which words the application sent, and what survived into the call that produced the answer. |
| **What did the model successfully use?** | How the answer compares with the exact rule in that call, and whether it changes when you change the rule. |

Start with the answer that went wrong. **Put the exact wording of the rule the model received beside the answer it gave on that same call.**

Suppose search found both versions of the booking rules. The assistant says “Four guests are welcome.” Which version did the model receive?

- If the call included only the old limit of four, the answer matches the outdated rule. Trace where the new version dropped out.
- If the call included only the new limit of three, the answer conflicts with what the model received. Check for competing instructions.

If all you have is the search result and the answer, either explanation still fits.

You can also try a small experiment. Keep the request for four guests the same. Change only the limit from three to five. The answer should change from “no” to “yes.” A request for two should still get a “yes” in both cases.

A consistent change across repeated trials is evidence that the rule matters. A single correct answer could be a lucky guess.

## Why this matters

When we use AI assistants, it's natural to think of them as individual entities with a continuous understanding of our work.

The experience of having a conversation encourages that impression.

Behind that experience is a system that repeatedly assembles information, invokes a model, processes the result, and decides what to carry forward.

Every one of those decisions can influence the outcome.

Once you understand that, a different engineering question begins to emerge.

**How do we ensure that a language model has the information it needs, in a form it can use, at the moment it needs it?**

That is the question at the heart of context engineering.
