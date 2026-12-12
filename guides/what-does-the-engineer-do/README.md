# When an AI agent does the work, what does the engineer do?

An agent can change a button’s code. How does it find out whether clicking the button now does what was intended? Someone has to decide how the agent can observe the consequence of its own action. In this book, the person who takes responsibility for those choices is the **operator**.

![An engineer gives each proposed change its own running copy of an application and equips an agent to inspect the page. Evidence of what happened returns to the agent.](what-does-the-engineer-do.png)

## A change in what the worker could see

In OpenAI’s account of building a product with Codex, human quality assurance became a bottleneck. Engineers made the application runnable in a separate working copy for each proposed change. They connected browser controls so Codex could drive that copy, inspect the page structure, and capture screenshots. The agent could now reproduce a reported problem and investigate a fix. The two benches in the illustration represent those separate copies. [OpenAI’s engineering account, “Increasing application legibility”](https://openai.com/index/harness-engineering/)

Consider the button again. Reading its code gives the agent one kind of evidence. Clicking it in the changed application and seeing the resulting page gives it another. An engineer had to recognize which observation was missing and make it available **at the point where the worker makes its next decision**. That is engineering work even when an agent writes every line of the tooling. Whether the button solves a useful problem for its user is a separate product question.

## Which judgment should the worker have?

Anthropic draws a useful architectural distinction. A workflow can prescribe the route through a task. An agent can choose its next steps and tools as it learns what happened. The more predictable the job, the stronger the case for a fixed path. Giving a model more discretion has costs in time and money and needs a reason. That’s practitioner guidance drawn from implementations, including Anthropic’s customers. [Anthropic, *Building effective agents*](https://www.anthropic.com/research/building-effective-agents)

Try that distinction on the button. A fixed check could verify that clicking **Save** opens a confirmation. Investigating *why* it sometimes opens the wrong record may require following several clues. You can give the worker freedom to investigate while keeping the release decision separate. GitHub Agentic Workflows makes a similar separation tangible: its agent step is read-only by default, and a workflow author can specify which proposed changes a later step may apply. [GitHub Agentic Workflows FAQ](https://github.github.io/gh-aw/reference/faq/)

## Who can take over when the system is wrong?

Lisanne Bainbridge identified a problem with industrial automation in 1983. When automation handles routine operation, the person expected to recover from a failure may have had little opportunity to follow the system’s current state or practice intervening. Giving someone responsibility for exceptions creates a design obligation. What will they know when the exception arrives, and what can they actually do? [Bainbridge, *Ironies of Automation*](https://doi.org/10.1016/0005-1098(83)90046-8)

In our example, “please review” gives the next person very little. The exact working copy, the action the agent tried, and the page it observed give that person somewhere to start. They can reproduce the behavior, correct a mistaken assumption, or hold the change. This handoff is an application of Bainbridge’s insight to our example.

## Am I the operator?

You can recognize the responsibility before any finished product exists. If you decided which uncertainty to delegate, equipped the worker to investigate it, and made a consequential mistake recoverable, you helped engineer the way the work gets done. One person can do this for one assignment. A team can share it across a service.

**Operator is this book’s name for that responsibility.** Bainbridge distinguishes the designer from the person operating the running system. OpenAI describes engineers working on a harness. Anthropic describes developers making architectural choices. These sources give us a history and concrete practices; they don’t establish a new profession or a standard title. Our choice of term puts you, the reader making those decisions, inside the workshop. [The book’s operator premise](https://github.com/databiker/the-way-we-build/pull/360)

[Next: the three decisions in the operator’s field guide.](../the-operators-field-guide/README.md)
