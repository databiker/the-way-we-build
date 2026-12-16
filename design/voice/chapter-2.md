# Chapter 2
# Understanding context

Every time you send a message to an AI assistant, the application assembles a collection of information to send to the model.

Your message is only one part of that collection.

Depending on the application, it may also include previous messages, system instructions, documentation, descriptions of available tools, the contents of files and information retrieved from external systems.

Collectively, this information is referred to as **context**.

Understanding how context is assembled is one of the most useful things you can learn about working with language models. It explains a great deal about their behavior and introduces one of the most important disciplines in AI engineering.

## What does the model actually know?

A language model has two primary sources of information.

The first is encoded in its parameters during training. This is where much of its general knowledge, understanding of language and ability to recognize patterns originates.

The second is the information supplied to it during inference.

When you open GitHub Copilot in a repository you've been working on for six months, the underlying model doesn't automatically acquire six months of knowledge about your project.

It doesn't inherently know why you chose a particular architecture, which conventions your team has adopted or what you discussed with a colleague yesterday.

Some of that information may be available to the application. Some may even be documented in the repository.

Whether it reaches the model is an entirely separate question.

This distinction is particularly important because the information supplied during inference is something we have considerable influence over.

We can change what the model knows about our work without making any changes to the model itself.

## How context is assembled

Consider what happens when you open Copilot, select a model and type your first message.

Before you've written a single word, the application may already have prepared thousands of tokens of context.

The developers of the application have provided instructions governing how the assistant should behave. The application may have identified the operating system you're using, the directory you're working in and the tools available to it. It may also have discovered instructions specific to your repository.

By the time you submit your message, the request sent to the model might contain something like the following.

| Information | Purpose |
|---|---|
| System instructions | Establish how the assistant should behave |
| Environment information | Describe where the work is taking place |
| Tool definitions | Describe the operations the model can request |
| Repository instructions | Establish project-specific conventions |
| Editor context | Supply information about the code you're working on |
| Your message | Describe what you want to accomplish |

The exact contents vary considerably between applications.

Some information is supplied automatically. Some is selected according to the task. Other information becomes available only after the model requests it.

This is also why two applications using exactly the same language model can produce considerably different results.

They may be giving it very different information.

## The context window

There is a limit to how much information a language model can work with at once.

This limit is known as the **context window** and is measured in tokens.

You may have encountered models advertising context windows of 128,000, 200,000 or even one million tokens.

To put that into perspective, 200,000 tokens could accommodate approximately 150,000 words of ordinary English prose. That's enough to accommodate a substantial novel.

Source code, structured data and other forms of information can have considerably different token densities.

The context window is shared across the information involved in a model invocation, subject to the particular limits of the model and the application.

Instructions, conversation history, documentation, tool definitions and retrieved information all consume some of the available capacity. The system must also account for the tokens required to produce a response.

This means that selecting a model with a 200,000-token context window doesn't necessarily give you 200,000 tokens of space for your own work.

A portion of that capacity may already be occupied before you begin.

## What happens during a conversation?

When you have a conversation with an AI assistant, it feels as though you're interacting with something that is gradually developing an understanding of your work.

In many respects, you are.

Each exchange provides additional information about what you're trying to accomplish, the decisions you've made and the assumptions that have already been established.

The underlying mechanism is relatively straightforward.

A language model doesn't ordinarily retain an independent memory of your previous requests between invocations. The application maintains the conversation and makes relevant information from earlier exchanges available to subsequent model calls.

In a simplified conversation, the information available to the model might develop like this.

**First request**

- Application instructions
- Your first message

**Second request**

- Application instructions
- Your first message
- The model's first response
- Your second message

**Third request**

- Application instructions
- Your first message
- The model's first response
- Your second message
- The model's second response
- Your third message

As the conversation progresses, the amount of information involved in each request can grow considerably.

This becomes particularly apparent when working with agents.

An agent might read several files, search a repository, execute a command, inspect the results and make a second attempt. Each of these operations can introduce additional information into the conversation.

You may have written only a few sentences while the application has accumulated tens of thousands of tokens on your behalf.

This has implications for both the performance and the economics of AI systems. Even a relatively short conversation can involve a substantial amount of computation across successive model calls.

## What happens when the window fills up?

Applications have several ways of managing a growing context.

They can remove older messages, shorten tool results, retrieve relevant portions of earlier conversations or summarize the work that has taken place so far.

You may have encountered a message indicating that your conversation is being *compacted*.

Compaction generally involves replacing some portion of the existing context with a more concise representation of it.

A conversation containing several hours of work might be reduced to a summary of the original objective, decisions made, files modified, outstanding issues and the next steps.

This allows the work to continue within the available context window.

It also introduces an interesting engineering problem.

How do we determine which information will be important later?

A decision that appeared relatively insignificant when the summary was produced may become essential several requests later. An unsuccessful approach may have been abandoned for a very specific reason. A requirement may depend on the precise wording of an earlier conversation.

Summarization is inherently selective.

For this reason, information that needs to survive across long-running work is often worth maintaining outside the conversation.

Architecture decisions, specifications, implementation plans, test results and work items can all provide durable records that an application can retrieve when needed.

This is one of the reasons an existing engineering environment can be so valuable when working with AI.

Much of the information required to make good decisions may already exist within it.

## Available information and active context

Imagine a repository containing several thousand files.

Within it are application code, documentation, tests, configuration files, architectural decisions and instructions written specifically for AI assistants.

An agent working in this repository may have permission to read every one of those files.

What does that tell us about the information currently available to the model?

Very little.

There are several distinct stages between information existing somewhere in an environment and that information influencing a model's response.

| Stage | Question |
|---|---|
| Availability | Does the information exist somewhere the application can access? |
| Discovery | Does the system know where to find it? |
| Retrieval | Has the relevant information been obtained? |
| Inclusion | Has it been incorporated into the model's context? |
| Utilization | Has the model made effective use of it? |

A failure at any one of these stages can affect the result.

We encountered a particularly useful example of this while researching this chapter.

We took a research document containing 10,674 characters and passed it through the formatting template used by an open-source coding agent to prepare command results for a model.

The template preserved the first 5,000 characters and the last 5,000 characters, replacing the material in between with a notice indicating how much had been omitted.

We then changed an instruction in the middle of the document.

The original instruction read:

> Move the rule earlier

We replaced it with:

> Supply the rule later

The two phrases were deliberately chosen to have the same length.

When we processed both versions of the document, the resulting messages were identical, down to the last byte.

The instruction fell entirely within the portion of the document that the application removed.

When we repeated the experiment using only the relevant section of the document, both versions of the instruction survived intact.

The experiment stopped before either message was sent to a model. We were interested in establishing what information the application had made available through that particular operation.

The file had been successfully read. The information existed. The application had access to it.

The model would have had no way of distinguishing between the two versions from that tool result alone.

Increasing the model's context window would have made no difference to this particular outcome. The information had already been removed.

## Is more context always better?

There is an intuitive appeal to giving a model as much information as possible.

If the model has access to everything, surely it can decide for itself what's relevant.

In practice, the relationship between the amount of information supplied and the quality of the result is more complicated.

Additional context can introduce competing instructions, irrelevant implementation details, outdated documentation and alternative approaches that have since been abandoned.

It can also make it more difficult for a model to identify the information that matters.

In a study titled *Lost in the Middle*, researchers investigated how effectively language models used information at different positions within a long input.

They supplied models with collections of documents and asked questions that could be answered using information contained in one of them.

By changing the position of the relevant document, they could examine the influence of its location while keeping the underlying question and evidence substantially the same.

Several of the models performed better when the relevant information appeared near the beginning or end of the input. Performance declined when the same information appeared in the middle.

The extent of this effect varies across models and tasks. Subsequent models have continued to improve their ability to work with long contexts.

The broader engineering question remains relevant.

How much information should we supply to accomplish a particular task?

The researchers behind SWE-agent explored a related question when designing a tool that allowed an agent to inspect source code.

They compared three configurations of the file viewer.

| Amount of code displayed at once | Issues resolved |
|---|---:|
| 30 lines | 14.3% |
| 100 lines | 18.0% |
| Entire file | 12.7% |

In this experiment, the agent performed best when it could inspect 100 lines at a time.

Thirty lines provided too little information for some tasks. Displaying the entire file introduced considerably more information than the agent necessarily needed.

There is no reason to assume that 100 lines is the ideal configuration for another model or another task.

What's particularly interesting about this experiment is that the researchers improved the performance of an AI system by changing the design of a file viewer.

The underlying language model remained the same.

## When information is introduced

We've looked at how much information a model receives and where that information appears within its context.

There's another consideration that becomes increasingly important as we move from individual requests to more autonomous systems.

When does the model need to know something?

Consider an agent responsible for implementing a change to an existing application.

There are several points at which we might supply information about the project's engineering standards.

We could include them at the beginning of every conversation. We could retrieve the relevant standards when the agent identifies which files it needs to modify. We could introduce them during a review after the implementation is complete.

Each approach influences a different part of the work.

| When the information is supplied | What it can influence |
|---|---|
| Before planning | The approach the agent proposes |
| Before implementation | The changes the agent makes |
| During review | The problems the agent identifies |
| After validation | How the agent interprets and responds to failures |

The same information can have considerably different value depending on when it becomes available.

An engineering convention supplied during review may help an agent correct an implementation. Supplying it before implementation may have prevented the problem in the first place.

On the other hand, loading every engineering standard into every conversation would consume context regardless of whether those standards were relevant to the work.

This creates an opportunity to be considerably more deliberate about how we organize information.

## Progressive disclosure

A familiar example of this approach is the way many AI applications implement **skills**.

A skill can contain specialized instructions, reference material, scripts and other resources that help an agent perform a particular kind of work.

An application may have dozens or even hundreds of skills available to it.

Including the complete contents of every skill in the initial context would be expensive and, in most circumstances, unnecessary.

Instead, the application can make a small amount of information about each skill available to the model, typically a name and description.

This allows the model to discover that a capability exists.

When a relevant task arises, the application can make the full instructions available. Additional reference material can then be retrieved as the work progresses.

This approach is known as **progressive disclosure**.

It allows us to maintain a large collection of specialized knowledge while keeping the information supplied for an individual task relatively focused.

It also helps answer a question that often arises when people first begin working with these systems.

*Is a skill context?*

The description of a skill becomes context when it's included in a model request. Its instructions become context when they're loaded. The results produced by its scripts may subsequently become context as well.

The skill itself can exist in the environment throughout the entire conversation without all of its contents ever reaching the model.

The same principle applies to documentation, agent instruction files, templates and much of the information we maintain in a repository.

## Context engineering

We've now encountered several decisions that influence the information a model receives.

- What information is available?
- How does the system discover it?
- Which information should be retrieved?
- How much should be included?
- How should it be organized?
- When should it be introduced?
- What should be retained as the work progresses?

The discipline concerned with these decisions is known as **context engineering**.

You may already be familiar with **prompt engineering**, the practice of designing instructions that help a model produce a desired result.

A prompt is itself a form of context.

Context engineering extends our attention to the broader system responsible for assembling the information presented to the model.

Consider the different ways we might improve an agent's ability to follow an organization's development standards.

We could write a clearer prompt explaining the standards.

We could maintain those standards in a shared instruction file.

We could create specialized skills for different types of development.

We could design a retrieval system that identifies relevant standards based on the files being modified.

We could change the information returned by our tools to include the conventions associated with a particular component.

Each of these approaches changes what the model has to work with.

They differ in how the information is maintained, discovered and delivered, and in how consistently we can expect it to be available across different tasks.

These are engineering decisions.

## How do we know what information matters?

One of the difficulties in context engineering is that supplying information and improving an outcome are two different accomplishments.

We can establish that a document was retrieved. We may even be able to inspect the exact request sent to a model and confirm that the document was included.

Neither observation establishes how much the document contributed to the result.

To understand that, we need to examine the work itself.

Suppose we've developed a set of instructions intended to improve the consistency of code produced by an agent.

We could select a representative collection of development tasks and run them under several conditions.

- Without the additional instructions.
- With the instructions included at the beginning of the session.
- With relevant instructions retrieved as needed.
- With the same instructions supplied during a separate review.

We could then examine how frequently the resulting implementations follow our conventions, how often they require correction, how much they cost to produce and how long they take to complete.

We may discover that a few carefully selected instructions account for most of the improvement. We may find that an existing example is more useful than several pages of documentation. We may discover that some requirements are better enforced by an automated check.

Over time, we can develop an understanding of which information contributes to the quality of the work and under what circumstances.

This is particularly valuable when designing systems that will perform the same kinds of work hundreds or thousands of times.

## Designing the information environment

In the previous chapter, we explored how a language model uses patterns learned during training to generate an answer.

In this chapter, we've examined something considerably easier for us to change.

The information it receives.

Every document we maintain, every instruction we write, every tool we design and every decision we make about how information is organized has the potential to influence the work these systems produce.

Much of what we already know about organizing knowledge for people is useful here.

Clear documentation, consistent terminology, well-defined interfaces, reliable sources of information and an accessible record of important decisions all contribute to an environment in which an AI system can operate more effectively.

There is, however, one important question we haven't yet explored.

Throughout this chapter, we've described applications that retrieve documents, inspect files, execute commands and supply the results to a model.

A language model, as we established in Chapter 1, generates tokens.

**How does a system that generates tokens actually get anything done?**

That's the subject of the next chapter.
