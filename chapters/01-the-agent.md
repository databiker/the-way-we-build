# Chapter 1 · The agent

**Draft section outline.** A reader who has never opened VS Code meets our illustrated engineer. The engineer can explain a great many things. Can they help with one small change in *our* project? By the last page, the reader has asked GitHub Copilot to add a test and checked the result themselves.

## 1. Meet the model

### 01.01 · Meet the language model

Give the engineer two questions on their first morning. “What is a software test?” and “Where does our team keep its tests?” Their training helps with the first. To answer the second with confidence, they need to see something from this project. Ask the reader to name one piece of evidence they would accept.

### 01.02 · Choose the right model

Start with the recommended model. Give two models the same short task and show the reader how to compare the answers. Did each answer the question correctly? How long did it take? Was a follow-up needed? Compare usage or cost when it is visible. The reader should be able to explain why they would keep the default or try another model for this task.

### 01.03 · Giving the model time to think

“What does a door latch do?” is easy to answer. “The latch moves freely with the door open. Why might it stick when the door closes?” calls for investigation. On supported models, reasoning effort controls how much computation can go into an answer. Higher effort can take longer, and either answer needs checking. Use that second question twice with the same model, changing only the reasoning effort if the model supports it. Look for an explanation the reader could test at the door. What detail about *this particular door* would help the engineer decide? [Model and reasoning settings](https://code.visualstudio.com/docs/agent-customization/language-models)

## 2. Put the right information on the desk

### 01.04 · The size of the desk

Lay a blueprint, the assignment and a note on the engineer’s desk. Use the desk to introduce the *context window*, the amount of material the model can consider at once, measured in tokens. Connect the objects to a real conversation, where instructions, messages, file excerpts and tool results all take up room. Ask what a bigger desk lets the engineer look at together. [How context works](https://code.visualstudio.com/docs/agents/concepts/context)

### 01.05 · What belongs on the desk?

The assignment is to design a refrigerator. Offer the reader the current refrigerator specification, an old drawing with different dimensions and a set of air-compressor plans. Which would they put on the desk, and why? Ask them to point to the detail that could send the engineer down the wrong path.

### 01.06 · Managing the desk

The refrigerator dimensions have been settled and another assignment arrives. Have the reader write a two-sentence handoff giving the decision and where to find the current drawing. When the refrigerator work resumes, give the engineer the handoff and the current drawing in a fresh conversation. Ask what they can now pick up without reconstructing the earlier discussion. This makes a short illustrated sidebar in the book. The next question is practical. With the right drawing in hand, how does the engineer *do* something?

## 3. Watch the agent work

### 01.07 · Giving the model tools

Move from the drawing desk to a local project. Show three actions in order. Read a file. Edit a test. Run it. The model can request each action, the software around it invokes the permitted tool, and the learner can inspect what happened. Pause after the first action so the reader can point to the information the file actually supplied. [Tools available in VS Code](https://code.visualstudio.com/docs/agents/reference/tools-reference)

### 01.08 · From model to agent

Follow one test through the loop. The agent reads the function, adds a test and runs it. Pause at the output. If the test fails, what should the agent inspect next? If it passes, what should the learner check before accepting the edit? The reader traces how a result changes the next action and learns to ask for two pieces of evidence, the changed file and the test output.

## 4. Take your first turn with GitHub Copilot

### 01.09 · Meet GitHub Copilot

Orient someone opening VS Code for the first time. Open the practice folder, find its files, open Copilot Chat and locate the model selection. Revisit the previous example on screen. Where did the request go? Which file changed? Where can the reader see the test run? Once they can point to all three, hand them the next turn. [Setting up Copilot in VS Code](https://code.visualstudio.com/docs/setup/copilot)

### Your first assignment

The closing exercise belongs to lesson 01.09. Give the learner two identical copies of a small local project with an existing function, a working test suite and the command to run it. A proposed case is a function that joins a first and last name for display. The learner can judge its behavior without knowing a testing framework.

> Add one test for a person whose first name is Ada and whose last name is empty. The displayed name should be exactly “Ada” with no trailing space. Leave the function unchanged and run the test.

1. In the first copy, use the default settings. Inspect the added test to see which input and expected output it uses. Run the test and read the result.
2. In the second copy, start a fresh chat with the same prompt and files. Change one available setting, such as reasoning effort on the same model or the model choice. Submit the same request, inspect the new test and run it. If only one configuration is available, include a worked second run in the chapter so a reader studying alone can still compare the evidence.
3. Compare the actual edits, the test results, the time taken and any help you gave. Record credit use if shown. Finish the sentence “For this task I would choose ___ because I observed ___.” A passing test, a useful failure and two identical results are all worth discussing.

**Across formats.** The four sections draw on slides 1–3, 4–5, 6–7 and 8–9 respectively. The book gives the handoff in 01.06 room to breathe. In the live session, slide 9 gives learners that time to try the assignment and compare results.

**Bridge to Chapter 2.** Here the reader could open a local folder and see exactly what the agent worked on. Next, a business leader asks about customer churn. Where does the data needed to answer that question live?
