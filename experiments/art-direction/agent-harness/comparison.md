# Does art direction help explain an agent harness?

| With the added art direction | Without the added art direction |
|---|---|
| ![Apron cutaway showing the failing assertion returning to the next request](./directed.png) | ![Labeled components, agent loop and worked example](./undirected.png) |

## What changed

Same title, renderer, sources, facts, concrete example, visual standards and five reference files in design/README.md order at 934126f38cf5a536a7073fd8649fca9d279fefaa. Two independent calls, one render per condition, no controlled seed. The sole prompt difference was the final paragraph below. One reference is the existing guide on this very topic, so both runs already had a subject-specific composition to draw from. This is an illustration comparison, not a test with readers.

## Reading the results

The directed illustration physically connects a project hook to Copilot's runtime. Its failed assertion travels from the terminal through recorded evidence to the next request. Its upper routing arrows are ambiguous, and its introductory paragraph incorrectly says the harness chooses between a reply and a tool. The model makes that choice.

The undirected illustration separates the tool registry from the permission gate more clearly. The four panels make the test, failure, edit and rerun easy to follow. Its ownership table names each contributor but leaves the connection between hook and runtime implicit. Its subtitle also misattributes tool choice to the harness. Both illustrations need a technical edit before publication.

In the hooks trial the extra paragraph mainly clarified two outcomes. Here it also made the interface between two owners visible, at the cost of a busier control-flow drawing. This pair supports giving art direction when a particular connection is essential; it does not establish that complex subjects generally benefit more.

## Shared prompt

Create an original finished portrait illustrated guide for The Way We Build titled “Anatomy of an Agent Harness”. Use the five attached designs for visual language, recognizable objects, warm parchment, watercolor and ink, dark serif headings, blue lettering. Choose a readable composition that teaches the subject itself. Audience: engineers using GitHub Copilot in VS Code. Research: the model chooses a reply or requests a tool with arguments. The harness runs the session: it assembles each model request from relevant instructions, conversation state, available tool descriptions and selected results; the model sees what fits in that request. The harness tracks history and may summarize older rounds as the window fills. A tool being listed makes it selectable; the harness checks whether a requested call may execute, and obtains approval if required. An allowed tool runs in its execution environment. Its output or error is recorded and can become evidence in the next model request. The loop continues or finishes; cancellation and limits can end a run. Copilot supplies the runtime, loop and extension points. A project team can supply instructions, skills, hook scripts and external tools via MCP subject to user or organization settings. Concrete case: the model requests a test run, the terminal returns a failing assertion, and the model can use it to choose the next edit. Sources: VS Code, Understand agent harnesses; Use tools with agents; The Coding Harness Behind GitHub Copilot in VS Code. Use accurate, economical labels and no fictional UI.

## Extra paragraph in the directed run

Creative direction for this guide: Open up the worker’s apron as a cutaway. Trace one gold-flower test ticket through the permission gate to the terminal, then trace the returned failing assertion into the next model request. Use the edge of the cutaway to show where one project-owned hook plugs into the provider-owned runtime. Let the reader follow the mechanism with a finger.

## Research

- [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- [Use tools with agents](https://code.visualstudio.com/docs/agents/run/tools?select-tools-by-harness=copilot-harness)
- [The Coding Harness Behind GitHub Copilot in VS Code](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode/)
