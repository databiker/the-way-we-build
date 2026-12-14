# What is context engineering, and how do I do it?

When you give a coding agent a work order, the software running the agent assembles a request for the language model. That software is called the **harness**. It can call the model many times while completing one work order.

**Context** is the information the model has available on a particular call. The first call can include standing instructions, the work order, selected history, tool descriptions and code the harness has already gathered. Later calls can include the contents of files the agent opened, the changes it made and the results of tests it ran.

**Context engineering** is designing what goes into each of those calls, when it gets there and what stays out. **Harness engineering** is building the software that assembles those inputs, runs tools and checks the work.

## What loads first?

There’s a sequence of events you can follow. The exact arrangement of the request depends on the coding agent, its settings and the model it uses.

| When | What can enter context |
| --- | --- |
| Session setup | The harness discovers standing instructions, available tools and skills. It may initially load just a skill’s name and description. |
| Before the first call | It combines applicable instructions with your work order, selected history, attached files, any code it retrieved in advance and the tools it offers the model. |
| After a tool runs | The model can ask to read a file, search the repository or run tests. The harness executes the request and selects what to return for the next call. |
| Before later calls | It carries forward relevant messages and results, adds new evidence and may shorten or drop older material to make room. |

A repository can be indexed and available to search while **none of its source code is in the current request**. A file path tells the model where to look. A tool description tells it how to ask. The returned code becomes usable evidence when the harness puts it into a later call. That is also when the code consumes space in the window.

## Does the order matter?

**Timing matters.** A rule that arrives after the model proposes an edit couldn’t inform that proposal. Make constraints available before the decision they govern. Bring in test output after the test runs, when it can guide the next change.

**Position can matter.** Within one long input, moving the same evidence can change how well a model uses it. In [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), several models did worse when the relevant passage was near the middle. Test placement with your own model and tasks. There’s no single best position for every instruction.

**Priority is a separate question.** The last file loaded doesn’t automatically override earlier instructions. The rules for combining instructions [vary by harness](https://code.visualstudio.com/docs/agent-customization/custom-instructions). Resolve conflicting rules at their source. The order in which files were discovered also needn’t match their positions in the assembled request.

## How does the context window work?

The **context window** is the capacity available for a single call, measured in **tokens**. A token is a unit the model processes, often a word or part of a word. The input and the generated response share that capacity. Some models also count internal reasoning. A separate output limit can further restrict the reply. As the window fills, software may shorten the input or generation may stop before the answer is complete.

Unnecessary material has two costs. First, a long test log uses space you could spend on relevant code or the response. Second, stale instructions or a similar piece of code can point the model toward the wrong solution even when everything fits. In a transformer, the model uses **attention** to weigh relationships among earlier tokens as it generates each new token. Fitting a fact into the window gives the model a chance to use it. It can still overlook it.

![A robot at a green desk with instructions, a message, history, tool descriptions and evidence. A gold flower connects a page to the file it came from. A tool can bring a new result to the next call.](01-context.png)

*The desk’s size is the window. Its contents can change with every call. The ruler shows one possible split. The model can answer directly or ask for a tool.*

## Where should I put instructions?

When you design an agent for recurring work, separate the material that stays the same from the material the harness must assemble afresh.

| Input | What you control |
| --- | --- |
| Repository instructions | Keep rules that apply across the repository short. In Copilot, the shared file is `.github/copilot-instructions.md`. |
| Current work order | The goal, scope, target and acceptance criteria for this run. |
| History and saved state | Which earlier messages, decisions and open questions still matter. |
| Scoped guidance and skills | Attach local conventions to the paths they govern. Load a specialized procedure when the task calls for it. |
| Code and tool results | Retrieve the relevant code, the current diff and specific failures. Keep a way to reopen the full source. |

The harness can keep a whole conversation in storage while sending only selected messages to the model. The history on your screen can therefore differ from the context of the current call.

## What should survive the next call?

The agent can answer directly or ask to use another tool. With each step, decide what earlier information still affects the work. **Compaction** replaces earlier material with a shorter representation, often a summary. That can save thousands of tokens and lose a single constraint that mattered. Preserve the exact work order, boundaries, decisions still in force and references to the current files. Summarize completed attempts and remove superseded output.

## How do I engineer the context?

1. **Identify the next decision.** List what the agent must know before it can act. Decide what belongs in every run, what comes from the work order and what it should fetch when needed. Start each order with its own state.
2. **Write the instruction.** Specify the goal, the material to read, the boundaries, how to verify the result and when to stop and ask for missing information. Give the agent an available tool or a direct source for anything it must look up.
3. **Budget the window.** Count instructions, history, tool descriptions and evidence together. Subtract the input from the window size to find the upper bound on generation. Recalculate after new tool results. Keep the smallest useful excerpt that preserves the meaning.
4. **Inspect a run.** Compare the first request with the one just before the edit. Was the decisive instruction present? Which files had actually been read? What occupied space without affecting the decision?
5. **Change one thing.** Remove a redundant input, move a rule earlier or change one relevant fact. Predict the effect. Rerun from a clean session and compare the actual change and test results against the work order.

In VS Code, use [Agent Debug Logs and Chat Debug](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view) where available. The logs show the sequence of events. The request view shows the instructions, context and tool information exposed for a particular call. A discovery event alone cannot establish inclusion. Even a complete request record cannot establish which facts the model used.

## How do I know it works reliably?

An instruction can tell the model what counts as success. The harness needs a way to check the actual result. Automate checks with a clear pass condition. When a decision requires judgment, route the evidence to a reviewer. If a required input is missing, stop and identify the gap.

Test the same setup in two ways.

- **Repeat the same work order.** Does it meet the acceptance criteria consistently? Does a retry leave you with a single correct result?
- **Vary the work orders.** Include ordinary requests, edge cases and requests with missing information. Check whether the right facts change with each order and whether the rules stay in force.

For valid orders, measure how many passed every required check on the first attempt without human correction. For incomplete orders, track how often the agent stopped correctly. Keep the input sources, instructions, tool results and check outcomes for failed runs so you can find which part to repair.

## One short example

We gave three reviewers the same lesson opening and the same instruction. We [changed only the brief](https://github.com/databiker/the-way-we-build/tree/218d4555624e29aacffb19af27c9ab4f311b1c74/lessons/context-window/inputs). Without it, the reviewer asked for it. With a brief about teaching context engineering, the verdict was “Partly.” With a brief about explaining search, it was “Yes.”

The brief belongs in each review’s context. The harness can check that the brief is present before review begins. The reviewer still has to judge whether the lesson answers it.
