# Anatomy of an Agent Harness with four references

| With guide-specific art direction | Without guide-specific art direction |
|---|---|
| ![Apron cutaway, hook socket and seven-step trace](./directed.png) | ![Workshop, components and worked example](./undirected.png) |

[Previous pair with five references and source links](../comparison.md)

Both image requests omitted the original Anatomy of an Agent Harness guide and retained the other four references in the same order. The shared prompt changed only “five attached” to “four attached.” Each condition received one independent render without a controlled seed. Who Controls the Harness? remained a reference, so both still had a worked example of the ownership boundary.

## Comparison

With five references, both images centered an apron cutaway. With four, the directed image retains the large cutaway and project hook socket. The undirected image splits its explanation among a smaller robot, ownership list, wide workshop, worked example and loop. The composition gap grew. Both explain who supplies which parts, but only the directed image physically connects the project hook to the runtime.

The directed seven-step sequence explicitly places the failed assertion in the next model request. The undirected four-panel example moves directly from output to the next edit, with request assembly explained elsewhere. The directed introduction incorrectly says the harness selects tools, contradicting its own decision panel. The undirected sequence more consistently assigns tool choice to the model and permission checks to the harness.

The stronger effect in this pair is on composition. These four renders do not establish a general improvement in correctness or reader comprehension.

## Shared prompt

Create an original finished portrait illustrated guide for The Way We Build titled “Anatomy of an Agent Harness”. Use the four attached designs for visual language, recognizable objects, warm parchment, watercolor and ink, dark serif headings, blue lettering. Choose a readable composition that teaches the subject itself. Audience: engineers using GitHub Copilot in VS Code. Research: the model chooses a reply or requests a tool with arguments. The harness runs the session: it assembles each model request from relevant instructions, conversation state, available tool descriptions and selected results; the model sees what fits in that request. The harness tracks history and may summarize older rounds as the window fills. A tool being listed makes it selectable; the harness checks whether a requested call may execute, and obtains approval if required. An allowed tool runs in its execution environment. Its output or error is recorded and can become evidence in the next model request. The loop continues or finishes; cancellation and limits can end a run. Copilot supplies the runtime, loop and extension points. A project team can supply instructions, skills, hook scripts and external tools via MCP subject to user or organization settings. Concrete case: the model requests a test run, the terminal returns a failing assertion, and the model can use it to choose the next edit. Sources: VS Code, Understand agent harnesses; Use tools with agents; The Coding Harness Behind GitHub Copilot in VS Code. Use accurate, economical labels and no fictional UI.

## Added only in the directed condition

Creative direction for this guide: Open up the worker’s apron as a cutaway. Trace one gold-flower test ticket through the permission gate to the terminal, then trace the returned failing assertion into the next model request. Use the edge of the cutaway to show where one project-owned hook plugs into the provider-owned runtime. Let the reader follow the mechanism with a finger.
