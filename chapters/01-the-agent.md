# Chapter 1 · The agent

**Draft section outline.** A reader who has never opened VS Code meets our illustrated engineer. The engineer can explain a great many things. Can they help with one small change in *our* project? By the last page, the reader has asked GitHub Copilot to add a test and checked the result themselves.

## 1. Meet the model

### 01.01 · Meet the language model

Give the engineer two questions on their first morning. “What is a software test?” and “Where does our team keep its tests?” Their training helps with the first. To answer the second with confidence, they need to see something from this project. Ask the reader to name one piece of evidence they would accept.

The model is trained to process and generate information; that training does not automatically include our private files, requirements or current environment. The reader should distinguish general knowledge from a project-specific claim backed by evidence.

### 01.02 · Choose the right model

Start with the recommended model. Give two models the same short task and show the reader how to compare the answers. Did each answer the question correctly? How long did it take? Was a follow-up needed? Compare usage or cost when it is visible. The reader should be able to explain why they would keep the default or try another model for this task.

A quick explanation, a code edit and an ambiguous architecture decision can call for different capabilities. A faster model may be sufficient for routine work; a stronger model may be worth trying for difficult reasoning. Compare correctness, elapsed time, credit use where visible and the intervention needed, rather than assuming the costlier choice wins.

### 01.03 · Giving the model time to think

“What does a door latch do?” is easy to answer. “The latch moves freely with the door open. Why might it stick when the door closes?” calls for investigation. On supported models, reasoning effort controls how much computation can go into an answer. Higher effort can take longer, and either answer needs checking. Use that second question twice with the same model, changing only the reasoning effort if the model supports it. Look for an explanation the reader could test at the door. What detail about *this particular door* would help the engineer decide? [Model and reasoning settings](https://code.visualstudio.com/docs/agent-customization/language-models)

More effort may help with difficult problems, but can consume more time and resources. Start with the recommended setting and change it for a reason.

## 2. From the file drawer to the desk

### 01.04 · The size of the desk

Draw the engineer at a desk beside a file drawer. The drawer holds the project records the agent can search. The desk has a limited surface, just as the model’s *context window* has a limit, measured in tokens, on how much it can consider in one request. The question and project instructions already take up room. When the agent searches the drawer, a matching line from the index or an excerpt from a drawing can join them on the desk. Ask the reader where a newly filed drawing is before anyone has looked it up. [How context works](https://code.visualstudio.com/docs/agents/concepts/context)

Tokens are units used to represent text or code. Retrieved files, tool results and conversation messages also occupy context. A larger desk does not change the engineer's training. If the interface exposes context usage, compare a short question with a task requiring several files.

### 01.05 · What belongs on the desk?

Ask the engineer, “What width was approved for the refrigerator?” Leave the drawings in the drawer. A card at the front reads, “For approved dimensions, start with the drawing index. It lists the current revision for each appliance.” In a Copilot project, a root `AGENTS.md` can serve as that card. It gives standing directions across assignments. The question about width gives the engineer a reason to use them. [Project instruction files](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)

Follow the engineer from the index to the named drawing. An older revision in the drawer shows a different width. Have the reader verify the answer in two places. Which revision does the index mark current? What width does that drawing show? The learner can check the work even though they never supplied a filename.

For an optional comparison, run the same refrigerator question in three fresh conversations: one with the current refrigerator specification, one with an unrelated air-compressor specification, and one with a pile of mixed blueprints. Notice unsupported answers, misunderstandings and requests for clarification. Relevant, current information matters more than its volume.

### 01.06 · Managing the desk

Suppose the team approves a revised width during the conversation. Put the revised drawing in the project and update the index to point to it. Show a fresh conversation starting with the same standing directions. Could the engineer now find the new width and show the reader where it came from? This makes a short illustrated sidebar in the book. It also leads into tools. How did the agent actually search the index and open the drawing?

Conversations accumulate working context; long sessions may summarize earlier material to make room. A fresh conversation starts without the old chat history in its active context, although configured instructions or retrieved memory can still apply. Have the learner record durable decisions in the project, then verify that the next session can recover them.

## 3. Watch the agent work

### 01.07 · Giving the model tools

Return to the opening question, “Where does our team keep its tests?” Show the agent searching the practice project and reading one existing test. Pause so the reader can open the file and check what the agent found. Then show how an edit tool can add a test and a command can run it. The model requests each action and the software around it invokes the permitted tool. [Tools available in VS Code](https://code.visualstudio.com/docs/agents/reference/tools-reference)

The harness can expose file operations, terminal commands, search and external APIs. Observe which tools are available and which actions need approval. Capability and permission are different things.

### 01.08 · From model to agent

Follow one test through the loop. The agent reads the function, adds a test and runs it. Pause at the output. If the test fails, what should the agent inspect next? If it passes, what should the learner check before accepting the edit? The reader traces how a result changes the next action and learns to ask for two pieces of evidence, the changed file and the test output.

The runtime supports a reason, act, observe and adapt loop, until the task is complete or the agent needs help. In a safe local exercise, use a failing test to show how the actual result informs the next action. Do not accept a completion summary in place of verification.

## 4. Take your first turn with GitHub Copilot

### 01.09 · Meet GitHub Copilot

Orient someone opening VS Code for the first time. Open the practice folder, find its files, open Copilot Chat and locate the model selection. Revisit the previous example on screen. Where did the request go? Which file changed? Where can the reader see the test run? Once they can point to all three, hand them the next turn. [Setting up Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot)

Start with the available default agent configuration, selecting exploration, planning or implementation capabilities when the assignment calls for them. Change one setting for a reason and check its effect.

### Your first assignment

The closing exercise belongs to lesson 01.09. Give the learner two identical copies of a small local project with an existing function, a working test suite and the command to run it. A proposed case is a function that joins a first and last name for display. The learner can judge its behavior without knowing a testing framework.

> Add one test for a person whose first name is Ada and whose last name is empty. The displayed name should be exactly “Ada” with no trailing space. Leave the function unchanged and run the test.

1. In the first copy, use the default settings. Inspect the added test to see which input and expected output it uses. Run the test and read the result.
2. In the second copy, start a fresh chat with the same prompt and files. Change one available setting, such as reasoning effort on the same model or the model choice. Submit the same request, inspect the new test and run it. If only one configuration is available, include a worked second run in the chapter so a reader studying alone can still compare the evidence.
3. Compare the actual edits, the test results, the time taken and any help you gave. Record credit use if shown. Finish the sentence “For this task I would choose ___ because I observed ___.” A passing test, a useful failure and two identical results are all worth discussing.

**Across formats.** The four sections draw on slides 1–3, 4–5, 6–7 and 8–9 respectively. The book gives the handoff in 01.06 room to breathe. In the live session, slide 9 gives learners that time to try the assignment and compare results. The handbook and the existing illustrated deck each have nine entries, but their numbering diverges after the fifth: the handbook expands context management in 01.06, while the deck moves directly to tools and ends with Your First Assignment. Match by title and stable lesson ID, not slide number. The local test exercise prepares the reader for the first formal work order in Chapter 3.

**Bridge to [Chapter 2](02-the-fabric-world.md).** Here the reader could open a local folder and see exactly what the agent worked on. Next, a business leader asks about customer churn. Where does the data needed to answer that question live?
