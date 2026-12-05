# Take your first turn with GitHub Copilot

**Status:** Draft outline

Try a small local assignment and compare the evidence from two runs.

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

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)
