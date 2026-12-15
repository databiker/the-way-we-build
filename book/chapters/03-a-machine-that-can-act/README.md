# Chapter 3 · A machine that can act

*How did a machine that predicts the next token get a file opened?*

In [Chapter 2](../02-what-the-machine-sees/README.md), the model asked to read a file. Let’s pause our reconstruction just there. The application has received the request. The file is still on the computer.

What if we take it away now?

When the application tries to carry out the request, the program that goes looking for the file can come back empty-handed. The next time we ask the model for a response, we can give it the error message.

There are two moments worth separating. **The model produced a request. Another program tried to carry it out.** Something changed in between, and the result gives the model new information for its next response.

A model can suggest a correction to this book in a conversation. Put the same model in an application that can find the passage, edit it and build the book, and we can ask it to make the correction. Now it matters which copy it finds, what it changes and whether the page still opens.

How much of that work can we set in motion with one sentence?

## How can a prediction ask for a tool?

When we press Go, our request reaches an application. In a coding assistant, the software coordinating the work, the **harness**, can send the model our question along with a description of an operation the application can perform. We call that capability a **tool**.

The description gives the operation a name and explains what information to supply. In one version of the open source coding agent [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L11-L27), the model is offered a single tool called `bash`. It takes a command, a line of text describing what to run.

The model can generate a response in a form the application knows how to read. Here are the important parts of one such **tool call**, with the arguments unpacked for us.

| Part | Value |
| --- | --- |
| Tool name | `bash` |
| Command | `cat input.md` |
| Identifier | `call_read` |

Here `cat` is a program that can print the contents of a file. The identifier will help us match the reply to this particular request. This way of asking for a named operation and supplying its arguments is often called **function calling**.

How does a model learn when a request like this might help? In [Toolformer](https://arxiv.org/pdf/2302.04761#page=3), researchers tried inserting calls to tools into text. They ran the calls and kept examples where the results helped predict the words that followed. They then trained the model further on that material.

We can also show a trained model examples of useful actions and their results in the current request, as researchers did in [ReAct](https://arxiv.org/pdf/2210.03629#page=3). That changes what the model has to work with while its weights stay fixed.

Neither approach gives the model a copy of our file. So far, all we have is a request.

## What actually opens the file?

In our earlier drawing we gave the application a convenient file reader. Look inside this particular coding agent and we find a much more general tool.

The part of the harness that reads the response, the **parser**, checks that it names `bash` and looks for the `command` argument. The [interactive version of the agent](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/interactive.py#L124-L182) can then ask a person to confirm the command. We could understand the request perfectly well and still decline to run it.

Suppose we allow it. The harness passes the command to the **execution environment**, the place where the work runs. In the [local version](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/environments/local.py#L24-L43), a command interpreter called a shell starts `cat`. That program asks the operating system to open `input.md` in the current working directory.

![A model requests bash with the command cat input.md. The harness interprets the request and the local environment runs it. The cat program opens the file. The harness prepares the output and return code for another model call, carrying the same call_read identifier.](file-request.png)

The environment returns the output and a number called a **return code**. For this command, zero indicates success. If the file has disappeared, we would expect an error and a nonzero code.

The harness prepares a message with the result and the identifier `call_read`. We can now tell which request the message belongs to. We still have to read what it says. This implementation can even [prepare a reply for an action that never ran](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L79-L113).

Suppose an assistant says “I checked the file.” **What did the model ask for? What did the application actually run?** Look for the command in the execution environment’s own record. Check which copy of the file it opened and what it returned. Then compare that with the message the harness gave the model.

## How many times did we ask?

We asked once. The application may have asked the model several times.

On the first call the model asks to read `input.md`. For the second, the harness keeps our question and the tool description, then adds the model’s request and the reply marked `call_read`. This time the reply says the file wasn’t found at that path.

Did we get the name wrong? The model can ask for a list of files in the directory. When the harness includes that list in the third call, the model might spot a promising name and ask to read that file.

A result supplied for the next decision is often called an **observation**. The repeated process of asking the model what to do, handling its response and supplying fresh observations is an **agent loop**.

![One request starts a run. In this example the harness can accept an answer, handle a tool request and return an observation to the next model call, or end the run at a limit. A separate check evaluates the result.](agent-loop.png)

In the loop pictured here, a direct answer can end the run. The coding agent we inspected has a different rule. Its [instructions](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L21-L41) ask for a tool call on every step. If the model simply says “Finished,” the parser reports a formatting error and the harness can ask again.

Think of a **run** as one attempt by the system to carry out a task, from the moment it starts until it stops. Each trip around this loop is a step. A step can involve several tool calls. Some systems handle part of the loop inside a service, so we may see only a fraction of the activity.

Here we’ll count a message from us and the work of responding to it as one conversational **turn**. If we follow up with “Now check the other version,” that starts a second turn. The application has to preserve enough of the first exchange for *the other version* to mean anything.

This is why we can watch a long list of actions appear after a single question. It’s also where the problem we found in Chapter 2 gets interesting. If an observation leaves out the very words we need, can the next step recover them?

## What can a second look change?

We wanted to know whether a second read could recover the missing words from Chapter 2. To control the choice of what to read, **we put a script in the model’s place**. We even gave it the line numbers of the exercise, 67 through 80.

We kept the coding agent’s request parser, loop and result formatter. Each time the loop asked for a decision, our script supplied the next tool call. A small set of Python operations carried out the requests on real temporary files in place of a shell.

The task was the same for both versions of our research brief. Did the exercise under #398 ask the reader to supply a rule *earlier* or *later*? Write that one word to `answer.txt`.

Both whole-file reads succeeded. Once again, the two prepared results were identical. The formatter had removed the 674 characters in the middle that included the decisive phrase. It had also left us a clue.

```json
{
  "returncode": 0,
  "elided_chars": 674,
  "warning": "Output too long."
}
```

These are three fields from the result. We tried two ways of responding. The first always wrote *earlier*. The second used the warning to request just the exercise, then wrote the word it found there.

| After the first read | Brief A | Brief B |
| --- | --- | --- |
| Always write *earlier* | Correct | Wrong |
| Read the exercise first | Correct | Correct |

The first approach could have looked convincing if we had tried only A. Changing the instruction exposed the guess.

The second approach showed that the loop could carry the warning back and that another action could recover the words. Whether a model would notice the warning, find the right section and use it remains an open question.

We also tried two ways of getting the first request wrong. When we asked for `missing.md`, the program tried to read it and returned code 1. When we left out the command itself, the parser rejected the request. Three attempts, zero file operations. Which problem could a directory listing help us solve?

[Reproduce the comparison and inspect all seven runs](record.md#reproduce-the-comparison)

## Who chooses the next step?

Suppose we find two entries in an activity log. First the system read the whole file. Then it read just the exercise.

Did the model figure out what to do?

We could write a **workflow** with a rule that fetches the exercise whenever the first result carries that warning. Or we could give the model the warning and let it propose the next operation. It might request the very same lines.

![Two designs read the same file and receive the same warning. In one a rule selects the narrower read. In the other a model proposes it and the harness decides whether to run it. The two commands in the activity log can match.](next-move.png)

We’ll use **agent** for a system in which a model can direct how the work proceeds in pursuit of a goal. This [distinction](https://www.anthropic.com/research/building-effective-agents) helps us ask a more precise question about any particular step. **Which choices did the programmer settle in advance, and which were left to the model?**

Consider the choice to use a tool. An application can [let the model answer directly, require a tool call or specify a particular function](https://developers.openai.com/api/docs/guides/function-calling#tool-choice). Even if the only choice is `bash`, the command could read a file or change one. A single tool can leave considerable freedom.

In our replay, we wrote the rule that chose the second read. To investigate another system, we’d look at the rule that handles the warning, the request sent to the model and the response that came back. Was the second read already underway before the model received the warning?

A chat window can be the front door to either design. The same model might explain a patch in one mode and, in another, choose files to inspect, propose edits and decide which tests to run. That second arrangement is what we mean by a **coding agent**.

## When is the work done?

For brief B, we knew the answer should be *later*. After each run ended, a separate check in our program opened the answer file and compared its contents with the answer key.

| Run on B | Why it stopped | Word on disk |
| --- | --- | --- |
| Guess | Submitted | earlier |
| Second look | Submitted | later |
| Second look with a three-step limit | Limit reached | later |

Look at the last two rows. The first three steps were identical. The script requested the whole file, requested the exercise and wrote *later*.

In the second row the script asked to submit on the fourth call. In the last row we set a limit of three calls. The harness checked the limit before asking again. It stopped with the correct word already on disk.

In the local environment we examined, the [completion check](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/environments/local.py#L45-L56) looks for a special line of output and a successful return code. It has no idea which word belongs in our file. We supplied that knowledge in our check.

**What ended the run? Did the work meet the requirement?** The answers can vary independently. If our requirement had included submitting the answer to someone else, the last row would tell a different story.

This matters when work is interrupted. If a request to make a change times out, the change may already have taken effect. Before asking for it again, check the system that would have recorded it.

## What would you let it decide?

There’s an odd lesson in our experiment. Now that we know exactly which lines to read, why would we ask a model to find them?

For a document we control, we might write a short program that locates the heading and returns the section. We can test what happens when the heading moves, is missing or appears twice.

Now change the question. Which passages elsewhere in the book give advice that contradicts this section? We may have little idea which words to search for until we’ve read a few passages. A model can propose a line of inquiry, examine what comes back and change its plan. We can let it choose what to read next while the application limits the search to this book.

What if the disagreement is about how our book gets built? Searching the project files can show us which template the book uses. A separate lookup in the documentation can tell us what a setting means in the version we use. We need both pieces of evidence to explain why a particular page looks the way it does.

Freedom to choose what to investigate is one dimension of **autonomy**. Permission to edit the book is a separate decision. We might let the agent prepare a proposed correction, require a build to succeed and leave the decision to publish with a person. A successful build still leaves someone to judge whether the correction makes the explanation true.

When we design an agent, we’re deciding where to give it room to investigate, what evidence it can get back and which decisions we want to keep.

But suppose we’re using a coding agent someone else built. We can choose a model from a menu, open a project and start work. Who has already chosen the tools, the rules and the place where those commands run? Which of those choices can we change?

That takes us into the workshop.

---

### Sources and further reading

- [The experiment and its production record](record.md) includes the runnable replay, original inputs, results and limits. The file-request diagram follows the local implementation. The replay substitutes six fixed file and completion operations.
- [mini-SWE-agent, pinned revision](https://github.com/SWE-agent/mini-swe-agent/tree/04d809ceab9df28f9adaed044884180159172930/src/minisweagent) gives us one implementation we can inspect. Follow the [model request](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/litellm_model.py#L64-L102), [loop and stopping rules](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/agents/default.py#L88-L157) and [command execution](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/environments/local.py#L72-L92).
- [OpenAI’s function calling guide](https://developers.openai.com/api/docs/guides/function-calling) shows how an application can describe tools, match calls with results and constrain the choice of function.
- Schick and colleagues, [Toolformer](https://arxiv.org/abs/2302.04761), and Yao and colleagues, [ReAct](https://arxiv.org/abs/2210.03629), explore ways to teach or elicit tool use. Each describes a particular research system.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) discusses the choice between predefined paths and model-directed work. [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) explains why an evaluator might inspect the final state of the world alongside the record of an attempt.
