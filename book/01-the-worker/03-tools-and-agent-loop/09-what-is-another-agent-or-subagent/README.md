# What is another agent or subagent?

**Guide ID:** 01.31

**Status:** Illustrated draft

Suppose you ask an agent to prepare a short reminder for a library visit. Before writing it, the agent needs to find what visitors should bring. It could read the documents itself, or give that investigation to another agent.

A **subagent** is another agent run assigned part of the work. In the pattern shown here, it investigates in its own model context and returns a result to the main agent. The main agent keeps the overall task. This lets a focused investigation happen without putting every intermediate file and search result into the main agent's context. [A documented subagent pattern](https://code.claude.com/docs/en/sub-agents)

![A main agent sends “Find what to bring. Read only.” to a subagent in its own model context. The subagent cycles through choosing a step, reading a file and inspecting the result, then returns “Bring a library card. rules.txt, line 2”. The main agent checks returned evidence. Comparison cards distinguish a file tool returning contents from a subagent choosing investigation steps.](01.31-subagent-delegation.png)

The picture is a **constructed example**, not a recording of an executed session. No software setup is needed to follow it. The two paper work areas represent what each model sees, not separate computers.

Follow **Task + boundaries** from left to right. “Find what to bring” gives the subagent a question. “Read only” bounds the assignment. Inside the subagent's area, **Choose a step → Read a file → Inspect result** shows another agent loop: the model can decide which permitted document to read next based on what it has learned. When it has enough evidence, it returns a finding. It should report missing access or uncertainty if it cannot answer.

Now follow **Finding + source + unknowns** back to the main agent. The return names both an answer and a place to check it: `rules.txt`, line 2. In this example, that line says “Bring a library card.” The main agent can read the cited passage before using the finding in the reminder. A real return should also say whether anything remains unresolved; our small example supplies one clear answer. Asking for evidence and checking it are our recommended practices. Another agent's confidence is not proof. [Clear delegation and synthesis in a production case study](https://www.anthropic.com/research/multi-agent-research-system#prompt-engineering-and-evaluations-for-research-agents)

Look at the two comparison cards. A **file tool** takes a file request and returns its contents. A **subagent** receives a goal and can choose several steps to investigate it. Delegation may itself appear as a tool call: the OpenAI Agents SDK, for example, can expose an agent as a callable tool while the main agent retains control. The difference is the model-directed work behind that call. Other patterns transfer the active conversation to a specialist instead; that is a different arrangement from the return-to-main pattern in this picture. [Agents as tools](https://openai.github.io/openai-agents-python/tools/#agents-as-tools) · [Delegation and handoffs](https://openai.github.io/openai-agents-python/multi_agent/#core-sdk-patterns)

**Own model context does not mean an isolated workspace.** A runtime may pass selected instructions or conversation history, expose shared files, or provide separate working areas. Do not assume the subagent saw everything the main agent saw, or that separate context prevents it from changing the same files. The SDK distinguishes what a model sees from shared application state; nested agent runs do not get an isolated copy of that state by default. Check how the chosen runtime shares context and resources. [Context and application state](https://openai.github.io/openai-agents-python/context/#local-context)

The **runtime** is the software coordinating these runs. It determines the available tools, permissions, scheduling and route for returned results. A subagent can use the same model as the main agent; the role does not require a different model. Work may run sequentially or in parallel where supported. Delegating does not grant missing access or enlarge the original assignment. “Read only” is an instruction; enforcing that restriction requires the runtime's supported controls. [Subagent models, tools and permissions](https://code.claude.com/docs/en/sub-agents#configure-subagents)

Use delegation when the investigation is sufficiently self-contained to return a useful result. For a single known line in a tiny file, a direct read is usually simpler. Additional agent runs use tokens and add coordination work; they do not guarantee a faster or more accurate answer. Anthropic's research-system account describes both useful parallel investigations and problems with duplicated work and cost. Its results concern that system, not every multi-agent task. [Benefits and limits in that case study](https://www.anthropic.com/research/multi-agent-research-system#benefits-of-a-multi-agent-system)

Before delegating, make the task concrete. For this example, our proposed assignment is:

> In the supplied library documents, find what a visitor must bring. Read only; do not change or send anything. Return the requirement, file and line or section, and any conflicting or missing information. Stop when the requirement is supported, or report what prevents an answer.

This is a sample instruction, not a product command or a configured permission policy. Supply the actual documents or approved paths in a real assignment.

If the subagent replies only “Bring a card”, what is missing? The source to check, what kind of card, and any uncertainty. The main agent should seek that evidence before presenting the reminder as settled. Delegating work leaves the need to verify the result with the agent or person responsible for the overall task.

**Delegate a bounded task. Check the evidence that comes back.**

Next, [what makes an outcome clear?](../../04-working-with-an-agent/01-what-makes-an-outcome-clear/README.md): give the worker a result it can work toward and you can inspect.

[Topic overview](../README.md) · [Supporting research](research.md)
