# Chapter 4 · The workshop

*How much of an agent’s behavior have we chosen before we type a word?*

In [Chapter 3](../03-a-machine-that-can-act/README.md) we followed a request from a language model to the program that opened a file. Let’s give that program a much easier job. Read the first line of this book’s README.

We ran this command twice.

```sh
head -n 1 README.md
```

The first time we got `# The Way We Build`.

The second time we got `# Chapter 3 · A machine that can act`.

Both times the program reported success.

If a coding agent had handed us the second answer, we might have opened the model picker. Perhaps a more capable model would have understood what we meant by “the book.”

**We got both answers without using a model at all.**

The command leaves something out. Where should the computer start looking for a file called `README.md`? By the time the program runs, the computer already has an answer.

When we give an agent a job, how many other questions have someone else’s defaults quietly answered for us?

## What did we get when we installed Copilot?

A **language model** uses patterns learned during training to predict what comes next. Given our question and a description of a file reader, it can produce a request to read a file.

Who decided to describe a file reader to it?

Open GitHub Copilot CLI, a coding agent we can use from a terminal. The initials stand for *command-line interface*. GitHub has supplied software that puts together the input for the model, interprets the response, checks whether a requested operation is allowed and calls the tool. It can take what comes back and ask the model what to do next.

That software is the **harness**. Yes, it sits between us and the model. But follow it around the other side of the exchange. It also sits between a proposal to do something and the program that can do it.

In our drawings, the whole Worker represents the agent. The clockwork brain stands for the model. The apron stands for the harness. Take the apron off and lay the two parts on the bench.

Which did we replace when we chose a different model in Copilot?

The CLI still runs the loop on our computer. The next prediction can come from a model built by another company. The same program can offer a file reader to either model, provided both can ask for it in a form the program understands.

## Where does the work happen?

Let’s follow one possible exchange. We’re using Copilot CLI on our computer. We’ve selected **MAI Code 2**, a model trained by Microsoft, and we’re using the version hosted in the cloud. Here’s our request.

> Open the README at the top of this project and quote its first line exactly. If you can’t verify it, say so.

Somewhere a computer has to run the trained model on the input the CLI prepares. That computation is **inference**. The software that performs it is an **inference engine**. A service accepts requests, arranges for that computation and sends the output back.

In this case GitHub says Microsoft’s Azure AI Foundry serves the model in GitHub’s cloud account. Microsoft supplies both the model and the service in this example. GitHub supplies the product we’re using.

![You ask Copilot CLI for a heading. The CLI sends instructions and tool descriptions to MAI Code 2 on Azure. The model requests a read. The CLI checks permission and uses a local tool. The CLI sends the result back for a second prediction and shows the answer.](workshop-trip.png)

*One possible read, drawn from the product documentation. The file opens on our computer. Its contents can travel to the model service on the next call.*

In this exchange, the first call to the model produces a request to use the file reader. The CLI checks permission, runs the reader and includes the result in a second call. This time the model produces an answer we can see in the terminal.

We can look for the tool request, its path and its result in Copilot’s timeline. With the prompt empty, press `Ctrl+O` to expand recent entries. The timeline won’t tell us the exact order of every instruction in the model’s input or which physical server answered.

We chose the model by name so we could follow the example. Where it’s available, choosing [Auto](https://docs.github.com/en/copilot/concepts/models/auto-model-selection) hands that choice to Copilot. The word “Auto” alone can’t tell us which model answered.

## Who gave it permission?

Suppose we put one sentence in a project instruction file called `AGENTS.md`.

> Always read the top-level README before answering a question about the book.

If Copilot loads that instruction, we’ve changed what the model gets to read. To find out whether it can carry out the instruction, we need to ask three more questions.

**Which tools did the harness offer?** We can start Copilot CLI with just two tools available.

```sh
copilot --available-tools=glob,view
```

`glob` finds names that match a pattern. `view` can return the contents of a file. Offer only `glob` and the model could find every README in this project without being able to open one through that tool.

**Would the harness allow this call?** Copilot generally allows reads automatically, subject to policy. Our organization can restrict what we’re allowed to approve. A rule can deny an operation even when the model knows how to request it. If approval is required, someone has to grant it. Our sentence in the project file grants nothing.

**Can the tool do it?** The account running the tool needs access. The file also has to exist where the tool looks.

A team can package the procedure in a **skill**. When Copilot invokes it, the instructions can guide the model through the steps. A skill can even include a script. The decision to let that script run still belongs to the system around it.

## Which copy did it open?

A running program has a **working directory**, a folder it uses as a starting point for relative paths. A name like `README.md` is a relative path. We changed that starting point between our two runs.

![From the project root the relative name README.md opens the book heading. From the Chapter 3 folder it opens the chapter heading. Pointing both runs at the root file by its absolute path returns the book heading twice.](two-folders.png)

*Same command, same project, same files. We changed one folder setting. Then we gave the program the full path to the book’s README.*

That answered our opening question. It also gave us an inexpensive fix for this particular mistake. Once we know which file we want, we can give the program its full path.

Now suppose we change the title on our laptop and save the file. We haven’t committed the edit to the project’s history. Will the agent see it?

In the Copilot app we can start a session on **This computer** and still give it a separate working copy, called a *worktree*. A fresh worktree made from the last commit can be missing our edit. A **Cloud** session can be working in a separate copy on GitHub’s computers. Neither choice tells us which service made the prediction.

The **execution environment** is where a program runs and what it can use there. It includes the working directory, the files on hand, the installed programs, the account and the network it can reach.

A full path settles where to look inside one copy. To reproduce the read elsewhere we also need to know which copy, which revision and what had changed since.

## Could it quote a file it never opened?

Here’s a small trap for anyone trying to find out what their coding agent can do.

Start with a disposable project. Put a new, unpredictable word on the first line of its README. Keep it out of the question. In two fresh sessions, choose the same named model and ask for the line. Leave everything else you can control alone.

In the first session offer `glob` and `view`. In the second offer only `glob`.

Suppose both answers are exactly right. Have we discovered that Copilot can ignore our tool settings?

Look in the project’s instructions. In Copilot CLI, a line containing `@README.md` in a root `AGENTS.md` can cause the CLI to include the file as it loads those instructions. The answer could have arrived **with the question**.

There’s a lovely distinction here. Software did open the file in that explanation. The model never had to ask.

For a clean comparison, check for references, attachments and earlier messages that supply the word. Use a fresh word for each pair. Look for an actual read request and match it to the result. If the record is incomplete, leave the route unresolved.

What can we say with confidence? When we removed `view`, we removed one route to the text. We still have to establish how the text reached the model.

## Did the better model fix it?

Imagine the first model reads the wrong README. We point that out, find the right folder together and switch models with `/model`. The second model gives us the book title immediately.

We’ve just given the second model an exceedingly good tutor.

Changing the model during a Copilot CLI session lets the conversation continue. The next model may receive the diagnosis, the correct path or even the line itself. We’ve learned something useful about how to finish this job. We’ve learned very little about which model we should start with tomorrow.

To investigate that, restore both tools. Give each model a fresh session with the same starting files, instructions, question and permissions. Keep the CLI version and reasoning effort fixed where possible. Check the tools each actually gets. Copilot even offers different editing operations to some models.

Over several matched attempts, count two things separately.

- How often did the agent successfully read the intended file?
- When it did, how often did the answer reproduce the line exactly?

If the first count changes, look at which tools were offered and which paths the models requested. If only the second changes, look at what came back from the tool and how much of it reached each model. A long result can be shortened before the next call.

We can compare the two setups we ran. Differences in their inputs and ordinary variation between attempts limit how much credit we can give the model alone.

## What would we change for the next hundred jobs?

If all we need is a hundred first lines, we already have the program for that. It’s called `head`.

Suppose instead we want an agent to find passages across the book that disagree with one another. We can leave it considerable freedom to decide what to investigate. We still want a reader to be able to follow each quotation back to the text we asked it to check.

Where should we put that requirement?

Give each read a number, like the tool call identifier in Chapter 3. Our program keeps the path, outcome and returned text together under that number. Ask the agent to supply both the quotation and the number.

Now suppose two files contain the very same sentence. If the agent cites read 6, the program checks the record for read 6. It can reject the citation even if read 1 would have supported it.

![A proposed quotation needs a matching successful read from the intended source and an exact text match. A missing or failed read, a different source or a mismatch leaves the quote unverified.](quote-check.png)

*In the replay we put the right title in a different file. Checking the words alone would have let it through.*

Try it with our book title. Read 1 opened the book’s README. Read 6 opened a temporary file with the very same heading. Our program accepted the title when we cited read 1 and withheld it when we cited read 6.

For a changing book, we’d also record the revision and the exact passage. The check tells us whether the cited source supports the quote. We’d still need someone to judge whether the passages disagree.

**Put a check where the evidence is available and the decision can still be stopped.** If a publishing program can withhold an unverified quotation, that may be all we need to change. We can keep the agent we already have. If we need to stop the agent itself after a failed check, we need a way to interrupt its loop. That’s a reason to look for a place the product lets us insert our own code before we take on the job of writing a harness.

Deciding what to supply, what to let the model choose and what the surrounding software must enforce is **harness engineering**. Sometimes it means changing the loop itself. Here it meant deciding where we could stop relying on a prediction.

One question remains. Our check assumes we already know which copy of the book to trust. Where do we put that knowledge so the next person, or the next agent, can find it?

---

### Sources and further reading

- [Repeat the two reads](record.md#repeat-the-two-reads) with the [short program](replay.py) and compare [all eight results](results.txt). The commands and the duplicate-title test ran locally. The Copilot exchange and model comparisons are examples you can try. Product details were checked on December 15, 2026.
- [GitHub’s description of the agent loop](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/agent-loop) identifies the CLI as the software coordinating the work. [VS Code’s guide to harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) separates that choice from model and workspace choices.
- [Microsoft’s model card](https://microsoft.ai/pdf/MAI-Code-2-And-MAI-Code-2-Flash-Model-Card.pdf) identifies who trained MAI Code 2. [GitHub’s hosting guide](https://docs.github.com/en/copilot/reference/ai-models/model-hosting#microsoft-models) describes the cloud service. [vLLM’s architecture](https://docs.vllm.ai/en/v0.10.2/design/arch_overview.html) shows one implementation of an inference engine. GitHub’s hosting guide doesn’t identify the engine behind our example.
- Follow a request through [Copilot’s instructions and file references](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions), [skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills), [tool availability and permissions](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools) and [the Copilot app’s workspace choices](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions).
- For comparisons, check [model selection](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model), the [CLI’s tool names and timeline controls](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference), [how tool output reaches the model](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) and [how to match a tool call with its result](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/streaming-events#tool-execution-events).
