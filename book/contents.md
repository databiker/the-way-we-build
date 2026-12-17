# The Way We Build · Working table of contents

**How do we turn machines that predict into systems that produce work we can depend on?**

[Read Chapter 1](https://databiker.github.io/the-way-we-build/#lesson) · [Explore the issue map](issue-map.md) · [Why this book exists](../README.md#why-this-book-exists)

This is our working order for the book. Each chapter title opens the questions behind it. The investigation can change the outline as we learn what readers need.

## Part I — Understanding the machine

*What exactly are we working with?*

| Chapter | What we investigate |
| --- | --- |
| 1. [A machine that predicts](issue-map.md#1-a-machine-that-predicts) | Language models, tokens, probability, inference and the gap between a remarkable result and dependable work. |
| 2. [What the machine sees](issue-map.md#2-what-the-machine-sees) | Context engineering, the context window, selection, ordering, timing and attention. |
| 3. [A machine that can act](issue-map.md#3-a-machine-that-can-act) | Tools, structured outputs, agent loops, reasoning, planning and autonomy. |

Once a prediction can lead to action, who decides what the machine can see, use and change?

## Part II — Building the workshop

*How do we engineer the environment in which work happens?*

| Chapter | What we investigate |
| --- | --- |
| 4. [The workshop](issue-map.md#4-the-workshop) | Harness engineering, execution environments, runtimes and the architecture surrounding a model. |
| 5. [A place for knowledge](issue-map.md#5-a-place-for-knowledge) | Repository design, documentation, discoverability, instructions and sources of truth. |
| 6. [Finding what matters](issue-map.md#6-finding-what-matters) | Retrieval, embeddings, semantic search, indexing, retrieval-augmented generation and agent-directed exploration. |
| 7. [Teaching the machine how we work](issue-map.md#7-teaching-the-machine-how-we-work) | Skills, reusable procedures, progressive disclosure and when to adopt or build a capability. |
| 8. [Designing the tools](issue-map.md#8-designing-the-tools) | Tool engineering, interfaces, the Model Context Protocol, feedback, errors and how agents discover what a tool can do. |
| 9. [Drawing the boundaries](issue-map.md#9-drawing-the-boundaries) | Permissions, identity, isolation, hooks, constraints and what software can enforce. |

Even a well-equipped agent working within its permissions can produce the wrong result. How would we know?

## Part III — Engineering dependable work

*How do we establish that the machine is doing the right thing?*

| Chapter | What we investigate |
| --- | --- |
| 10. [The work order](issue-map.md#10-the-work-order) | Intent, specifications, requirements, decomposition, acceptance criteria and ambiguity. |
| 11. [What does good look like?](issue-map.md#11-what-does-good-look-like) | Ground truth, correctness, quality, invariants and the limits of automated verification. |
| 12. [Seeing what happened](issue-map.md#12-seeing-what-happened) | Observability, traces, intermediate decisions, tool calls, evidence and failure investigation. |
| 13. [Can we depend on it?](issue-map.md#13-can-we-depend-on-it) | Evaluations, test suites, trials, graders, experimental design, statistical confidence and regression testing. |
| 14. [Designing for failure](issue-map.md#14-designing-for-failure) | Uncertainty, error propagation, retries, recovery, abstention, escalation and human intervention. |

What changes when the next work order arrives before the first one finishes, or when the person who guided the first run steps away?

## Part IV — Building the factory

*What changes when we want to perform the work hundreds or thousands of times?*

| Chapter | What we investigate |
| --- | --- |
| 15. [Work that outlives a conversation](issue-map.md#15-work-that-outlives-a-conversation) | State, memory, persistence, checkpoints, handoffs and resuming interrupted work. |
| 16. [Organizing the work](issue-map.md#16-organizing-the-work) | Workflows, orchestration, dependencies, parallel execution, delegation and multi-agent systems. |
| 17. [From one task to hundreds](issue-map.md#17-from-one-task-to-hundreds) | Agent factories, queues, dispatch, scheduling, automation, concurrency and repeatable execution. |
| 18. [The economics of intelligence](issue-map.md#18-the-economics-of-intelligence) | Model selection, routing, token consumption, latency, throughput, capacity and cost per verified outcome. |

Once the work is running, how do we decide what to change and who should make that decision?

## Part V — Operating and improving the system

*What happens after we build it?*

| Chapter | What we investigate |
| --- | --- |
| 19. [A system that improves](issue-map.md#19-a-system-that-improves) | Feedback loops, experimentation, optimization, learning from production, regression prevention and controlled self-improvement. |
| 20. [The operator](issue-map.md#20-the-operator) | Human judgment, accountability, engineering responsibility, stewardship and the changing nature of our work. |

**When the machine is increasingly capable of performing the work, what exactly am I engineering?**

## How we develop the book

- Return to the operator’s decisions throughout the book. The final chapter brings those responsibilities together.
- Give defining success, observing a run and measuring reliability room to develop as separate investigations.
- Bring in established engineering disciplines where they help answer a reader’s question. Use experiments from making this book when they illuminate a mechanism, and explain the limits of the evidence.
- Let several issues inform one explanation. Keep each reader’s original question in view as we decide what earns a place in the chapter.
