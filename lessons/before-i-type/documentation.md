# Reading an empty Copilot window

GitHub Copilot is the product. In the GitHub Copilot app you can ask a question or start a session, a stretch of work on a task. In a session a coding agent can pursue the task across several steps, using tools to work with project files. A chat box is just a way to ask. Other assistants can have tools too. [B, D]

## What happens behind the box

The model is the trained software that generates a response from the information it receives. It can produce words or request an action. GitHub provides the app and agent software. A different company can supply the model. A menu may show a particular model or a choice that leaves selection to the service. A menu alone cannot identify every model used for a particular answer. [B, C, E]

The harness is the software around the model that manages the work. It prepares what goes to the model, applies permission rules and coordinates tools. A tool is a function the software can run, such as reading a file. If the model asks for a file and the read can go ahead, the harness runs the tool and can include the result in another request to the model. The tool might also be unavailable, need approval or return an error. The harness is involved before and after the model responds. This explains the roles without assuming they all run in one place. [B, D, E]

## Which choices have already been made?

The empty starting view shows a named model and Interactive. The location menu marks This computer. The screen tells us what is selected. A saved preference or product choice may already be in place. An organization may narrow what is available. We cannot identify who set a particular value from its label. [A, B, C]

This computer identifies where local work such as opening files can run. It does not tell us where the model runs or which folder is in use. Look for the project folder separately when starting work with files. If the wrong folder is selected, choose the intended one before asking the agent to work there. For a plain conversation you can leave the project aside. [A, B, E]

Interactive describes working back and forth. Tool permissions separately control when the app asks before using a tool. Check that setting to find out when approval is required. Reasoning effort is another selection, about how much time the model can give a problem. Changing modes, effort or context size is a later experiment. [A, B]

## What would count as a read?

A selection tells you how a task is set up. It leaves open whether a particular file has been read. Look for a successful file read with its path and the text returned. A request, an error or a filename on its own gives less evidence. Even a returned excerpt only establishes that much. Whether the model used the text to reach an answer is a further question. [A, D, F]

Evidence letters refer to [the research notes](research.md).
