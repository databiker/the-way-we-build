# Chapter 5
# What changes when you change the settings?

When you change the model in GitHub Copilot, what actually changes?

The answer depends on what you've selected. You may have replaced the model, increased its reasoning budget, changed the amount of information available to it, or delegated those decisions to another system.

Each has different consequences. Understanding those differences is the subject of this chapter.

## Choosing a model

A language model is the product of a particular training process. Its architecture, training data and training methods all influence its capabilities.

Some models are particularly good at writing software. Others excel at mathematics, interpreting images or following complex instructions. They also differ in how quickly they respond and how much they cost to operate.

When you select a different model in Copilot, much of the surrounding system may remain unchanged.

You still have the same application, the same repository, the same conversation and many of the same tools. What changes is the model responsible for interpreting the information it receives and deciding what to produce next.

This distinction becomes particularly important when working with agents.

Given the same task, two models may take considerably different approaches. One may begin writing code immediately. Another may inspect the existing implementation, examine related files and run tests before making a change.

Both models may have access to exactly the same tools.

The difference is in how they choose to use them.

## Reasoning effort

Some models allow you to influence how much computation they devote to a problem before producing an answer.

This is generally referred to as **reasoning effort**.

During inference, a reasoning model can generate intermediate reasoning tokens as it works through a problem. These allow it to explore possible solutions, reconsider assumptions and evaluate intermediate results.

Increasing the reasoning effort gives the model greater opportunity to perform this work.

The underlying model remains the same. Its learned parameters haven't changed. It has simply been given more computational resources to apply to the problem.

This can be particularly useful for tasks that involve multiple dependencies, competing constraints or several possible solutions.

Consider the difference between these two requests.

> Explain what this function does.

> Determine whether this function can be safely removed from our codebase.

The second request may require identifying dependencies, understanding how the function is used, considering indirect references and evaluating the consequences of its removal.

There is considerably more to reason about.

Higher reasoning effort can improve performance on tasks like these, although it can also increase latency and cost. The improvement varies considerably by model and task.

For many routine operations, the additional computation provides little benefit.

## Context window

The context window determines how much information a model can work with during a single invocation.

As we saw in Chapter 2, this information can include instructions, conversation history, source code, documentation and the results of tool calls.

A larger context window allows more of that information to be included at once.

It doesn't determine which information the application selects.

This is an important distinction when working with large codebases. Increasing the context window from 128,000 tokens to one million tokens creates additional capacity. The application still has to discover, retrieve and include the relevant information.

There are three separate questions to consider.

- Is the information available to the application?
- Has the information been included in the model's context?
- Can the model make effective use of it?

Increasing the context window addresses a capacity constraint in the second question.

The other two remain.

Research into long-context models has also demonstrated that the location of information within a context window can influence how effectively a model uses it. In some experiments, models performed considerably better when relevant information appeared near the beginning or end of the input.

The extent of this effect varies across models and tasks. It illustrates why context engineering involves decisions about selection, organization and placement, even as context windows become larger.

## Agent modes

So far, we've considered changes to the model and the information it receives.

Other settings influence the software operating around it.

An application may allow you to choose how independently an agent works, whether it can modify files, when it should request approval and how long it should continue pursuing a task.

These decisions are largely implemented in the harness.

A model can propose an operation. The surrounding software determines whether that operation is available, whether it requires approval and whether execution should continue afterward.

This means that a relatively small change to an application's settings can produce a substantial change in what an agent accomplishes.

The model itself may be identical.

This is also why it's useful to distinguish between **capability and autonomy**.

Capability describes what a system is able to accomplish. Autonomy describes how independently it is permitted to pursue that work.

You can increase either without necessarily increasing the other.

## When the application chooses

Increasingly, AI applications allow the software itself to decide which models to use and how to organize the work.

Copilot Fusion is one example.

Depending on the task and configuration, the system may select a model, distribute work across models or introduce an additional review step.

In these systems, a setting such as *High* can influence more than the reasoning effort of an individual model. It can influence how the application allocates resources across the entire task.

This makes the familiar model picker an increasingly imperfect description of what we're configuring.

We may be choosing an execution strategy.

## Asking the same question twice

Even if we leave every setting unchanged, asking the same question twice can produce different results.

There are several reasons for this.

The first is the probabilistic nature of language models. As we explored in Chapter 1, a model generates a probability distribution over possible next tokens. The process used to select from that distribution can introduce variation.

The second is that repeating a request within a conversation usually changes the context.

The model may now have access to its previous answer, additional instructions, newly discovered information and the results of earlier tool calls.

An agent may also have modified the environment in which it is working.

A second attempt can therefore begin with considerably more information than the first, even when the words you type are identical.

This makes it surprisingly difficult to determine whether a change to a setting improved the result.

If you increase reasoning effort after an unsuccessful attempt and the next attempt succeeds, there are several plausible explanations. Additional reasoning may have helped. The previous attempt may have uncovered something useful. The model may simply have taken a different approach.

A single successful attempt provides very little evidence about which explanation is correct.

## How do we know what works?

Suppose you're responsible for migrating several hundred data engineering notebooks to a new set of standards.

You've developed instructions for the work, provided examples of the expected implementation and given an agent access to the necessary tools.

You now have a practical engineering question.

Which model and configuration should you use?

The most capable model available is a reasonable starting point. Whether it is the right choice for several hundred migrations depends on how well other configurations perform the same work.

You could begin by selecting a representative sample of notebooks. Include straightforward migrations, unusual implementations and a few examples that have previously caused problems.

Before running the comparison, establish what constitutes a successful migration.

- The notebook executes successfully.
- The resulting data agrees with the original implementation.
- The new implementation follows the required conventions.
- Unrelated behavior remains unchanged.

Then run each configuration against the same starting conditions, repeating the work enough times to understand how consistently it succeeds.

Record the cost, execution time and amount of human intervention required.

You may discover that a smaller model performs routine migrations just as reliably as a more expensive one. You may find that increasing reasoning effort has a meaningful impact on complex migrations. You may also discover that both models consistently fail whenever a particular dependency is missing from their context.

Each finding suggests a different improvement to the system.

This is the beginning of **evaluation** in AI engineering.

It allows us to make decisions about models, context and execution based on observed performance against the work we actually intend to do.

## Choosing where to intervene

By now, we've encountered several different ways to influence the behavior of an AI system.

| What you change | What you influence |
|---|---|
| Model | The learned capabilities applied to the task |
| Reasoning effort | The computation devoted to reasoning |
| Context window | The capacity available for information |
| Prompt | The instructions and information you provide directly |
| Context engineering | The information assembled for the model |
| Tools | The operations available to the model |
| Harness | How the system coordinates and executes work |
| Agent mode | How independently the agent proceeds |

These mechanisms interact with one another.

A more capable model may make better use of an existing tool. A better retrieval system may allow a smaller model to complete a task. A deterministic validation step may eliminate an entire class of errors that previously required human review.

Understanding these relationships gives us considerably more control over the systems we build.

It also changes the question we ask when something goes wrong.

Instead of immediately reaching for a more powerful model, we can investigate which part of the system is responsible for the behavior we're observing.

That's where engineering begins.
