# Chapter 3
# A machine that can act

When you ask an AI assistant to explain a piece of code, it's relatively easy to understand how a language model might produce an answer.

The application supplies the code as part of the model's context. The model uses the patterns it learned during training to generate an explanation.

What happens when you ask it to change the code?

Depending on the application you're using, the assistant may open several files, identify dependencies, modify an existing implementation, execute a series of tests and correct problems it encounters along the way.

It may even create a branch, commit its changes and open a pull request.

How does a language model accomplish any of this?

The underlying model is still performing essentially the same operation we explored in Chapter 1. It receives an input and generates a sequence of tokens.

The difference lies in what the surrounding software does with those tokens.

## Tools

One of the most significant developments in the practical application of language models has been the ability to connect them to existing software.

We generally refer to these connections as **tools**.

A tool is a capability that an application makes available to a model. It provides a way for the model to request an operation that the surrounding software can perform.

Some familiar examples include:

| Tool | Capability |
|---|---|
| File reader | Retrieve the contents of a file |
| File editor | Create or modify a file |
| Terminal | Execute commands |
| Web search | Retrieve information from the internet |
| Database connector | Execute a query |
| GitHub connector | Interact with repositories, issues and pull requests |
| Calendar connector | Retrieve or modify appointments |
| Image generator | Produce an image |

Many of these capabilities existed long before modern language models.

We've been writing software that reads files, queries databases and interacts with external applications for decades.

What's particularly interesting about tools is that we can now allow a language model to participate in deciding when and how to use those capabilities.

## How does a model know which tools are available?

In the previous chapter, we included something called *tool definitions* among the information an application might supply to a model.

A tool definition describes an operation the model can request.

It typically includes a name, a description of what the tool does and a specification of the information required to use it.

A simplified definition for a file reader might look something like this.

```json
{
  "name": "read_file",
  "description": "Read the contents of a file in the current workspace.",
  "parameters": {
    "type": "object",
    "properties": {
      "path": {
        "type": "string",
        "description": "The path to the file."
      }
    },
    "required": ["path"]
  }
}
```

There's very little complexity in this definition.

We've given the operation a name, explained its purpose and established that it requires a file path.

Somewhere in the application, a developer has also written the software responsible for performing the operation.

The model doesn't necessarily need to see that implementation. It needs enough information to understand what the operation does, when it might be useful and how to request it.

If you've worked with application programming interfaces, much of this will look familiar.

We're describing an interface between two pieces of software. One of those pieces of software happens to be a language model.

## Function calling

Suppose the model determines that it needs to inspect a file called `sales.py`.

Instead of producing a response intended for you to read, it can generate a structured request for the application.

A simplified version might look like this.

```json
{
  "name": "read_file",
  "arguments": {
    "path": "sales.py"
  }
}
```

This is commonly referred to as **function calling** or **tool calling**.

Many modern language models have been trained to recognize situations in which a tool might be useful and to generate requests that conform to the interfaces they're given.

Some model-serving systems can also constrain the structure of the generated output, helping ensure that a request conforms to the expected format.

The application receives the request and determines what to do with it.

It can check whether the tool exists, validate the supplied arguments, verify that the operation is permitted and, where appropriate, request your approval.

If those checks succeed, the application can execute the function.

At this point, an ordinary piece of software opens the file.

The contents of the file can then be returned to the model as part of a subsequent request.

This last step is particularly important to understanding how AI agents work.

## A single message can involve multiple model calls

When you submit a message to an AI assistant, it's natural to think of the interaction as a single exchange between you and the model.

You ask a question. The model produces an answer.

Once we introduce tools, a single message can result in a considerable number of exchanges between the application and the model.

Consider a relatively simple request.

> What happens to our revenue calculation when a customer returns a product?

An assistant with access to your codebase might need to locate the calculation, inspect its implementation and examine how product returns are recorded before it can provide a reliable answer.

The interaction could develop as follows.

| Model call | What the model requests or produces |
|---|---|
| 1 | Search the repository for the revenue calculation |
| 2 | Open the file containing the calculation |
| 3 | Locate the logic responsible for product returns |
| 4 | Inspect the relevant implementation |
| 5 | Explain how returns affect reported revenue |

Between each of these calls, the application performs the requested operation and makes the result available to the model.

By the fifth call, the model has access to information that wasn't present when you submitted your original question.

You wrote one message.

The application made five model calls, performed four operations and assembled several different contexts.

The exact sequence will vary. A model may request several operations at once, discover that additional investigation is necessary or determine that it already has enough information to answer.

This ability to gather information as the work progresses makes language models considerably more useful.

It also introduces a new way of organizing software.

## The agent loop

At its simplest, an AI agent can be built around a relatively small piece of software.

That software repeatedly supplies information to a model, interprets its response and performs any operations the model requests.

We refer to this process as an **agent loop**.

```mermaid
flowchart TD
    A["Receive a task"] --> B["Assemble context"]
    B --> C["Call the model"]
    C --> D{"Tool requested?"}
    D -->|Yes| E["Check and execute the request"]
    E --> F["Record the result"]
    F --> B
    D -->|No| G["Return the response"]
```

A simplified implementation might look like this.

```python
while True:
    response = call_model(messages, tools)

    messages.append(response)

    if not response.tool_calls:
        return response.content

    for request in response.tool_calls:
        result = execute_tool(request)
        messages.append(result)
```

Even if you're unfamiliar with Python, the structure is worth examining.

The application calls the model.

If the model produces a final response, the application returns it. If the model requests a tool, the application performs the operation, records the result and calls the model again.

Each iteration provides an opportunity for the model to make a new decision based on what happened during the previous one.

A production implementation would need to account for permissions, errors, execution limits, resource consumption and a number of other considerations.

The fundamental mechanism can remain remarkably simple.

Much of the behavior we associate with sophisticated AI agents emerges from repeatedly applying this relatively simple process to increasingly capable models.

## How does an agent decide what to do next?

In traditional software development, we spend a considerable amount of time specifying the sequence of operations required to accomplish a task.

Consider a data pipeline.

We might establish that the pipeline should retrieve a source file, validate its contents, transform the data, execute a series of quality checks and publish the result.

We also establish what should happen if any of those operations fail.

The execution path is largely determined when we design the pipeline.

An AI agent gives us the option of deferring some of those decisions until the work is underway.

We can provide the objective, make a collection of tools available and allow the model to select an appropriate sequence of operations based on the information it encounters.

This is particularly useful when the work involves uncertainty.

Investigating a failed data pipeline is a good example.

Before beginning the investigation, we may have very little information about the underlying problem.

The source system may have changed. A credential may have expired. An upstream process may have failed. A recent deployment may have introduced a defect.

The result of the first investigation determines which questions are worth asking next.

An agent can inspect the failure, retrieve relevant logs, examine recent changes and adjust its investigation as new information becomes available.

Each decision is influenced by the model's learned capabilities, the instructions it has received, the tools available to it and the results of its previous actions.

This is one of the most useful properties of an agent loop.

It allows the execution path to develop alongside the system's understanding of the problem.

## Workflows and agents

There is considerable overlap in how people use the terms *workflow*, *automation* and *agent*.

A useful distinction is to consider where the decisions about execution are being made.

In a conventional workflow, the developer determines much of the execution path in advance.

In an agent, the model is given some responsibility for determining that path while the system is running.

We can combine these approaches in a variety of ways.

| Task | One possible approach |
|---|---|
| Refresh a collection of tables in dependency order | Predefined workflow |
| Determine why a refresh failed | Agent-led investigation |
| Validate a table against a known schema | Deterministic software |
| Investigate the consequences of a schema change | Agent-assisted analysis |
| Deploy an approved change | Predefined workflow |
| Develop a proposed solution to a new requirement | Agent-led implementation |

There is no particular advantage to having a language model repeatedly decide something we've already established with sufficient confidence.

If we know the required execution order of a data pipeline, we can express that order directly in software.

Doing so is generally faster, less expensive and easier to verify.

We may, however, find considerable value in allowing an agent to investigate an unfamiliar failure or determine how a new requirement should be incorporated into the existing pipeline.

Some of the most interesting opportunities in AI engineering involve deciding where to draw this boundary.

We can give a model considerable freedom to investigate a problem while retaining precise control over how a proposed change is validated, approved and deployed.

## What happens when an operation fails?

One of the advantages of returning tool results to a model is that an unsuccessful operation can provide useful information.

Suppose an agent attempts to open a file that no longer exists.

The application might return an error indicating that the specified path could not be found.

On the next invocation, the model has access to both its original request and the resulting error.

It may decide to search the repository, inspect the directory structure or look for references to the missing file.

The same mechanism allows an agent to respond to compilation errors, unsuccessful tests and unexpected query results.

In each case, the system receives feedback from the environment in which it's working.

This is particularly valuable in software engineering because we already have a considerable number of tools capable of providing relatively precise feedback.

Compilers can identify invalid code. Test suites can detect changes in behavior. Database engines can report invalid queries. Version control systems can show exactly which files have changed.

An agent that can access these tools has opportunities to examine the consequences of its own work.

This introduces an important consideration when designing tools for AI systems.

The usefulness of a tool depends partly on the quality of the information it returns.

Consider these two responses to an unsuccessful operation.

```
Validation failed.
```

```
Validation failed.

Table: Customer
Column: CustomerId
Expected: Unique values
Observed: 143 duplicate values
```

Both communicate that the operation failed.

The second provides considerably more information with which to investigate the problem.

As we saw in Chapter 2, the information returned by a tool becomes part of the model's context. The design of that tool therefore influences the quality of subsequent decisions.

Tool engineering and context engineering are closely related.

## Can an agent correct its own mistakes?

An agent that can inspect the results of its actions can sometimes identify and correct problems without further assistance.

This is one of the reasons coding agents can be particularly effective.

They can implement a change, execute a test, examine the failure, modify the implementation and run the test again.

We can observe a similar mechanism by extending the experiment from the previous chapter.

In that experiment, we demonstrated how a file containing 10,674 characters could be successfully read while an important instruction was omitted from the result supplied to the model.

What would happen if we allowed the system to request additional information?

We constructed a small program using selected components from an open-source coding agent called *mini-SWE-agent*.

For this experiment, we replaced the language model with a scripted decision-making function. This allowed us to control precisely which operations the system requested and examine the consequences of each one.

We supplied the system with two versions of the research document.

One instructed it to move a rule earlier. The other instructed it to supply the rule later.

The task was to identify the direction specified in the document and write it to a file.

We compared two approaches.

In the first, the system read the entire document and produced an answer based on the incomplete result.

In the second, the system performed an additional operation to retrieve the specific section containing the instruction.

| Approach | First document | Second document |
|---|---|---|
| Read the entire document and use the same guess | Correct | Incorrect |
| Retrieve the relevant section before answering | Correct | Correct |

The additional operation recovered the information that had been lost during the original read.

The model, had we used one, would have received materially different information on which to base its decision.

There is an important limitation to this experiment. We had already established where the missing information was located. The scripted function knew which section to request.

A language model would need to recognize that additional information might be necessary and determine how to obtain it.

Whether it would consistently do so is a separate question requiring a different experiment.

What we established was that the design of the system allowed the original information loss to be corrected.

## When does an agent stop?

An agent loop introduces a problem that doesn't ordinarily arise when generating a single response.

How long should the system continue working?

A model may determine that it has accomplished the task and produce a final response. It may conclude that it needs additional information from the user. It may encounter a problem that it cannot resolve with the tools available to it.

The surrounding application can also establish its own conditions for terminating execution.

Common examples include:

- A maximum number of model calls.
- A limit on execution time.
- A maximum expenditure.
- A limit on repeated failures.
- A requirement for human approval.
- The successful completion of a predefined check.

These conditions are particularly important when an agent is operating independently.

Every additional iteration may consume tokens, incur costs, introduce new information and produce changes to the environment.

An unsuccessful strategy can become quite expensive if the system continues to pursue it indefinitely.

There is also a subtle distinction between an agent stopping and an agent completing its work.

We observed this in the same experiment.

When we gave the system sufficient iterations, it retrieved the relevant information, wrote the correct answer and submitted its work.

When we reduced the available number of iterations, the system wrote the correct answer but stopped before it could submit.

The contents of the resulting file were identical.

The reason the system stopped was different.

We also observed the opposite situation. The system could successfully submit an incorrect answer.

This leaves us with three separate questions.

- Has the agent stopped working?
- Does the agent believe it has completed the task?
- Has the task actually been completed successfully?

A dependable system may need to answer all three independently.

## Verifying the result

One of the most useful principles in agent engineering is to examine the state of the environment after the agent has finished working.

If an agent was asked to create a file, we can establish whether the file exists and inspect its contents.

If it was asked to modify a calculation, we can execute the calculation against known inputs and compare the results with our expectations.

If it was asked to migrate a data pipeline, we can run the original and revised implementations and compare their outputs.

Many of these checks can be performed using conventional software.

The distinction becomes increasingly important as we begin to rely on agents to perform work at scale.

Imagine an agent responsible for making the same category of change across several hundred notebooks.

Reading several hundred summaries of what the agent believes it accomplished would be a considerable undertaking. It would also provide relatively weak evidence that the changes were correct.

A repeatable set of validation checks could establish many of the same facts directly.

We can then devote human attention to the exceptions, ambiguous results and decisions that require judgment.

This is one of the advantages of introducing AI into an established engineering discipline.

We already know quite a lot about verifying the behavior of software. Much of that knowledge remains useful when the software is being written or operated by an AI agent.

## How much autonomy should we give an agent?

Once we've established that a model can participate in decisions about execution, we can begin to consider which decisions we want it to make.

These decisions can be made independently of one another.

We might allow an agent to:

- Read any file within a repository.
- Search documentation without requesting approval.
- Modify files within an isolated development environment.
- Execute an approved collection of tests.
- Create a branch and propose changes for review.

We might retain responsibility for approving those changes, modifying production systems or granting additional permissions.

There is considerable flexibility between an assistant that can only offer suggestions and an agent that can independently complete an entire body of work.

We can also change those boundaries as we develop a better understanding of the system's capabilities.

A task that initially requires close supervision may eventually become suitable for largely independent execution once we've established reliable validation, appropriate permissions and a clear understanding of the failure modes.

This is a particularly useful way to think about autonomy when building systems for other people to depend on.

The amount of autonomy we provide can grow alongside our ability to establish that the work has been performed correctly.

## What are we actually building?

Over the course of the first three chapters, we've introduced several of the fundamental components of an AI system.

| Component | Responsibility |
|---|---|
| Model | Generate predictions using learned patterns and supplied information |
| Context | Provide information relevant to the current task |
| Tools | Perform operations within an environment |
| Agent loop | Coordinate successive model calls and actions |
| Validation | Establish whether the work meets our requirements |

Each of these components can be designed, selected and improved somewhat independently.

We can replace a model while retaining the same tools.

We can improve the information returned by a tool without changing the model.

We can introduce additional validation without changing either.

We can even take a decision previously made by the model and express it directly in software once we understand it well enough.

This is where the subject of AI engineering begins to extend considerably beyond the use of language models.

We're designing systems in which language models perform some of the work. The remaining responsibilities are distributed across the software, information, infrastructure and people involved in the process.

When you install an application such as GitHub Copilot, many of these engineering decisions have already been made on your behalf.

Someone has decided which tools are available, how context is assembled, how operations are executed, how permissions are enforced and when the agent should stop.

The collection of software responsible for coordinating much of this behavior is commonly referred to as the **agent harness**.

Understanding how that harness works gives us an opportunity to influence nearly everything we've explored so far.

And, as we'll see in the next chapter, a considerable amount of that influence begins before we type our first message.
