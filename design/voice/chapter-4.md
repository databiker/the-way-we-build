# Chapter 4
# The workshop

When you install GitHub Copilot, what exactly are you installing?

You haven't downloaded a language model. The model you're using may have been developed by an entirely different company and may be running on infrastructure thousands of miles away.

You can even replace that model several times throughout the day without reinstalling anything.

So what is GitHub providing?

Much of what we've explored in the previous two chapters.

GitHub provides software that assembles context, communicates with language models, makes tools available, manages conversations and coordinates the execution of work.

Collectively, much of this software forms what we refer to as an **agent harness**.

Understanding the harness is particularly useful because many of the opportunities we have to improve the performance of an AI system exist within it and the environment in which it operates.

## The model, the harness and the environment

When we interact with an AI agent, we're generally working with several distinct components that have been integrated into a single experience.

Three of these are particularly useful to distinguish.

| Component | Responsibility |
|---|---|
| Model | Interprets the supplied information and generates a response |
| Harness | Coordinates the interaction between the model, its tools and the user |
| Execution environment | Provides the computing resources and software in which operations take place |

Consider what happens when you ask a coding agent to run a Python script.

The model may determine that executing the script is an appropriate next step and generate a request to use a terminal.

The harness receives that request, evaluates whether the operation is permitted and arranges for the command to be executed.

The execution environment provides the operating system, Python interpreter, installed libraries, filesystem and other resources necessary to run it.

The result is returned through the harness and incorporated into a subsequent model request.

Each component contributes something quite different to the outcome.

A more capable model may identify a problem in the script that another model overlooked. A better harness may provide more useful information about an execution failure. A correctly configured environment may prevent that failure from occurring in the first place.

We can improve each of these independently.

## Where does the model actually run?

It's easy to develop the impression that an AI assistant is operating entirely within the application in front of you.

In practice, the work may be distributed across several computers.

Consider a coding agent running in a terminal on your laptop and connected to a cloud-hosted language model.

The application may be running locally. Your repository is stored on your laptop. Commands execute using your installed software.

The language model, however, is running on remote computing infrastructure.

When the application needs a prediction, it prepares a request and sends it to a service responsible for running the model.

The process of executing a trained model against an input is known as **inference**.

The software responsible for performing this computation is commonly referred to as an **inference engine**.

A model-serving platform provides the infrastructure and services necessary to make that computation available to applications. This can include allocating computing resources, managing incoming requests, scheduling work and returning generated tokens.

A single interaction may therefore involve several distinct organizations.

| Role | Responsibility |
|---|---|
| Model developer | Develops and trains the language model |
| Model hosting provider | Operates the infrastructure that serves the model |
| Agent application provider | Develops the software through which you interact with the model |
| Environment provider | Supplies the computing environment in which tools execute |

One organization may perform several of these roles.

When you use GitHub Copilot with a model developed by Anthropic, for example, you're using an application provided by GitHub and a language model developed by Anthropic.

The infrastructure serving that particular model is another consideration.

This separation helps explain how an application can support models from several different organizations while retaining a consistent user experience.

It also introduces some important questions about where information is processed.

A file may be opened on your local computer while its contents are subsequently transmitted to a remote model as part of the context.

The location in which a tool executes and the location in which inference takes place can be entirely different.

## What does the harness control?

In Chapter 3, we examined a simplified implementation of an agent loop.

The application called a model, performed a requested operation, recorded the result and repeated the process.

A production harness manages considerably more of the interaction.

| Responsibility | Decisions made by the harness |
|---|---|
| Context management | What information is included in each request? |
| Model selection | Which model receives the request? |
| Tool management | Which operations are available to the model? |
| Execution | How are requested operations performed? |
| Permissions | Which operations require approval? |
| Conversation management | What information is retained between exchanges? |
| Error handling | What happens when an operation fails? |
| Resource management | How much time and computation are available? |
| Termination | Under what conditions should execution stop? |
| Observability | What information is recorded about the work? |

Different harnesses make different decisions about each of these responsibilities.

Some provide extensive configuration options. Others manage much of the behavior internally.

This is one of the reasons comparisons between AI applications can be difficult to interpret.

Suppose two coding agents use the same underlying language model to implement a change in a repository.

One agent discovers the project's engineering standards, retrieves relevant examples, executes the existing test suite and corrects a regression before returning its work.

The other produces an implementation without performing any of those operations.

There are several possible explanations for the difference.

The agents may have received different instructions. They may have been given different tools. One may have had access to an execution environment in which the tests could run. Their respective harnesses may have managed the work differently.

Knowing which model each application used tells us relatively little about these differences.

To understand the performance of an agent, we need to understand the system in which the model is operating.

## The execution environment

If you've spent any time developing software, you've probably encountered a situation in which something works on one computer and fails on another.

The source code may be identical.

The two computers may have different versions of Python installed, different libraries, different environment variables or different permissions.

AI agents inherit all of these difficulties.

An **execution environment** comprises the resources and conditions under which software operates.

Depending on the work being performed, this can include:

- The operating system.
- Installed programming languages and their versions.
- Libraries and dependencies.
- Files and directories.
- Environment variables.
- Network connectivity.
- Available computing resources.
- Identities and permissions.
- Connections to external services.

Even the directory from which a command is executed can influence its behavior.

While researching this chapter, we ran the same command from two different locations within the book's repository.

```bash
head -n 1 README.md
```

The command retrieves the first line of a file.

From the root of the repository, it returned:

```text
# The Way We Build
```

From the directory containing Chapter 3, it returned:

```text
# Chapter 3 · A machine that can act
```

Both operations completed successfully.

We then repeated the experiment using the absolute path to the file at the root of the repository. Both executions returned the title of the book.

The original command contained a relative path. Its meaning depended on a piece of information that wasn't expressed in the command itself.

The current working directory.

There was no language model involved in this experiment.

We were able to produce two different outcomes simply by changing the environment in which an otherwise identical operation took place.

When an agent executes hundreds of operations across a large repository, there can be a considerable number of these implicit dependencies.

## Local and cloud agents

The execution environment is also one of the most significant differences between local and cloud-based agents.

A local coding agent can operate within an environment you've spent months or years configuring.

You may already have the necessary development tools installed, access to internal systems, authenticated connections, local configuration files and working copies of several related repositories.

A cloud agent may begin with a newly provisioned environment containing little more than a checkout of the repository and a collection of standard development tools.

Which environment is better suited to the work depends on what the task requires.

| Consideration | Local environment | Cloud environment |
|---|---|---|
| Software dependencies | May already be installed | May require explicit installation |
| Authentication | May use existing local sessions | Typically requires separately configured access |
| Repository state | May include uncommitted changes | Often begins from a specified revision |
| Isolation | Depends on local configuration | Can be provisioned separately for each task |
| Reproducibility | Depends on the individual environment | Can be established through repeatable configuration |
| Parallel execution | Limited by available local resources | Can use independently provisioned environments |

There's a particularly useful opportunity in the preparation of cloud environments.

In order for a newly provisioned agent to work effectively, we may need to establish exactly what is required to build, execute and validate our software.

Which version of the runtime should it use?

Which dependencies need to be installed?

How does it authenticate?

How do we establish that the environment is functioning correctly before beginning the work?

These are familiar questions in software engineering. They're also questions we encounter when onboarding a new developer or configuring a continuous integration pipeline.

An environment that can be reliably reproduced for an AI agent will often be considerably easier for another engineer to work in as well.

## Where do instructions come from?

When you begin working with a coding agent, the message you type is one of several places from which the system may receive instructions.

The application provider may have supplied instructions governing the general behavior of the assistant.

Your organization may have established policies about which models, tools and services can be used.

You may have configured personal preferences that apply across projects.

The repository itself may contain instructions describing how work should be performed.

Individual directories may contain additional guidance relevant to particular components.

And finally, there is the task you've asked the agent to complete.

These instructions can have different scopes, different origins and different levels of authority.

| Source | Potential scope |
|---|---|
| Application instructions | General behavior of the assistant |
| Organizational policies | Permitted capabilities and operational boundaries |
| Personal instructions | Preferences across projects |
| Repository instructions | Conventions shared by contributors |
| Directory-specific instructions | Requirements for a particular component |
| Skills | Specialized knowledge and procedures |
| User request | The immediate objective |

The exact mechanisms and priorities depend on the application.

Some of these instructions become part of the model's context. Others are enforced directly by the surrounding software.

Understanding the difference between these two mechanisms is particularly important when designing dependable systems.

## Instructions and enforcement

Suppose we want to establish that an agent should never deploy changes directly to a production environment.

We could include the following instruction in our repository.

> All production deployments must be performed through the approved deployment pipeline.

This is useful information.

It communicates an engineering requirement that the model can take into account when deciding how to accomplish a task.

We could also configure the identity used by the agent so that it has no permission to deploy directly to production.

The two approaches accomplish different things.

The instruction influences the model's behavior.

The permission determines whether the operation can succeed.

We may choose to implement both.

The distinction applies to considerably more than security.

Consider a requirement that every new table must have a unique primary key.

We could document that requirement in our engineering standards, include it in a skill responsible for creating tables and provide examples demonstrating the expected implementation.

We could also write a validation function that checks for duplicate values and prevents publication when the requirement is violated.

Each of these mechanisms contributes to the quality of the system.

| Mechanism | Contribution |
|---|---|
| Documentation | Explains the engineering requirement |
| Instructions | Makes the requirement available during the work |
| Examples | Demonstrates an acceptable implementation |
| Templates | Provides a consistent starting point |
| Validation | Establishes whether the requirement was satisfied |
| Enforcement | Determines what happens when it wasn't |

There is an important principle here that we'll return to throughout this book.

**When a requirement can be expressed precisely and checked reliably in software, we have an opportunity to remove some of our dependence on the model's judgment.**

This allows us to concentrate the model's capabilities on the parts of the work that genuinely benefit from them.

## Configuring an agent

As you become more familiar with AI development tools, you'll encounter a growing collection of mechanisms for influencing their behavior.

Instruction files, custom agents, skills, hooks, templates, tools and configuration files are among the more common examples.

It can be difficult to understand how these relate to one another, particularly because different products use different terminology.

One way to approach them is to consider which part of the system you're trying to influence.

| Mechanism | What it typically influences |
|---|---|
| Instruction file | Information supplied to the model |
| Custom agent definition | A combination of instructions, capabilities and configuration |
| Skill | Specialized knowledge, procedures and supporting resources |
| Tool | An operation the model can request |
| Template | The starting structure of an artifact |
| Hook | Software executed in response to a particular event |
| Environment configuration | The conditions under which operations take place |
| Validation script | How the results of the work are checked |

These mechanisms frequently overlap.

A skill might include a template and a validation script. A custom agent might reference several skills while restricting which tools are available. A hook might invoke a script whenever a particular operation occurs.

There is no requirement to use all of them.

In fact, one of the more useful questions to ask before introducing another component is what you expect it to accomplish.

Suppose your agent repeatedly creates notebooks with an incorrect file structure.

You could write additional instructions explaining the required structure.

You could provide an existing notebook as a reference.

You could supply a template containing the correct structure.

You could write a small program that generates the required files.

You could even create a specialized agent responsible for notebook development.

All of these are technically possible.

If the required structure is already known and changes infrequently, a small program may solve the problem completely.

The model can concentrate on determining what belongs inside the notebook.

This is a relatively simple example of a much broader engineering decision.

Which parts of the work require intelligence, and which parts have we already figured out?

## The repository as a working environment

Traditionally, we tend to think of a source code repository as a place to store and manage the software we're developing.

It contains the implementation, its history, supporting documentation and the resources necessary to build and maintain it.

When we introduce AI agents into the development process, the repository assumes an additional role.

It becomes part of the environment through which we communicate how the software should be developed.

Consider two repositories containing functionally equivalent applications.

The first contains several years of implementation work. Its conventions have evolved over time. Several approaches to solving the same problem coexist. Much of the reasoning behind the current architecture resides in the experience of the engineers who maintain it.

The second contains a small collection of clearly established patterns, reusable components, documented architectural decisions, repeatable development procedures and automated validation.

An experienced engineer may be able to work effectively in either repository.

An AI agent entering the first repository has to discover considerably more of the organization's intentions through inference.

It may find five different implementations of the same pattern and have very little information about which one represents current engineering practice.

A more capable model might be better at navigating that ambiguity.

We can also remove much of the ambiguity ourselves.

This is particularly valuable when we're responsible for maintaining a large collection of related components.

If several hundred notebooks follow the same architectural conventions, we can express those conventions in shared libraries, reusable functions, templates and automated checks.

We can maintain the knowledge required to work with those components alongside the components themselves.

The value of that investment extends to every subsequent task performed within the repository.

## Harness engineering

The practice of deliberately designing and improving the systems surrounding a language model is increasingly referred to as **harness engineering**.

It encompasses many of the decisions we've explored throughout this chapter.

- How should the agent discover relevant information?
- Which tools should be available?
- How should the execution environment be prepared?
- Which operations should require approval?
- How should the system respond to unsuccessful operations?
- How can the agent evaluate its own work?
- Which requirements can we enforce independently?
- What information should we retain about an execution?

You don't need to develop your own coding agent to participate in harness engineering.

When you use an existing application, much of the underlying harness has already been implemented.

Your opportunities to influence it depend on the configuration options and extension mechanisms the application provides.

You may have relatively little control over how the application manages inference or compacts a conversation. You may have considerable control over the tools it can access, the information it discovers, the environment in which it operates and the checks its work must satisfy.

This makes harness engineering accessible to people working considerably further up the technology stack than the developers responsible for training language models.

A data engineer improving the feedback provided by a validation function is contributing to the effectiveness of an AI system.

So is an analyst establishing authoritative business definitions that an agent can retrieve.

So is a software engineer reducing the number of steps required to build and test an application.

Much of the work will be familiar.

What has changed is that we're now designing an environment in which a probabilistic system participates in the engineering process.

## Building the workshop

Imagine you're responsible for migrating several hundred data engineering notebooks to a new architecture.

You have access to a capable language model and an agent that can inspect and modify your repository.

You could begin by opening the first notebook and working with the agent until you're satisfied with the result.

You could then move on to the second.

As you progress, you'll begin to encounter recurring decisions.

How should the notebook be structured? Which existing functions should it reuse? How should dependencies be resolved? How should data be published? What constitutes a successful migration?

Initially, you'll probably answer many of these questions yourself.

An interesting opportunity emerges when you find yourself answering the same question repeatedly.

You can begin to incorporate those answers into the environment.

| Recurring decision | Potential improvement |
|---|---|
| How should a notebook be structured? | A reusable template |
| How should data be published? | A shared publishing function |
| Which dependencies already exist? | A searchable inventory |
| Which architectural conventions apply? | A specialized skill |
| Does the implementation meet our standards? | Automated validation |
| Does the migrated notebook produce equivalent results? | Repeatable comparison tests |

Over time, the nature of your work begins to change.

You're still responsible for delivering the migration. Increasingly, you're also responsible for improving the system through which migrations are performed.

A decision you make today can influence the next hundred implementations.

A defect discovered in one notebook can lead to a validation check that protects every subsequent notebook.

An improvement to a shared function can benefit components that haven't yet been written.

This is what I mean by **building the workshop**.

The workshop consists of the tools, knowledge, conventions, infrastructure and feedback mechanisms that make dependable work possible.

The agent is one of the things operating within it.

## What should we improve?

We've now examined several different parts of an AI system.

We understand something about how a language model generates an answer, how information reaches it, how it requests operations and how the surrounding software coordinates the work.

We also have a growing number of ways to influence the outcome.

We can select a different model. We can improve the context. We can introduce a tool, simplify a procedure, modify the execution environment or establish an additional validation check.

Several of these changes may appear to solve the same problem.

How do we determine which one is responsible for an improvement?

And how do we decide whether that improvement justifies the additional complexity, computation and expense?

Those are the questions we'll begin to explore in the next chapter.
