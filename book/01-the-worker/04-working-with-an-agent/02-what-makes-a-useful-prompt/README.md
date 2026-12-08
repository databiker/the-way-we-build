# What makes a useful prompt?

**Guide ID:** 01.34

**Status:** Illustrated draft

A **prompt** is the request you give a model or agent. A clear outcome says what success means; a useful prompt also helps the worker find the information it needs and understand the boundaries of the task. State the question or task, point to relevant evidence, and say what response you want. GitHub's prompting guidance recommends specific requirements, unambiguous references and relevant context. [Prompt engineering for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#avoid-ambiguity)

![Two request slips compare a vague request with instructions that assume line positions. A library notice supplies Saturday hours and a library-card requirement to a larger useful prompt, divided into question, source, boundaries and response. An arrow leads to the two expected answer bullets.](01.34-useful-prompt.png)

The left slips show two different gaps. “Help with my visit” leaves the worker to choose both the question and the source. “Copy line 2, then line 4” specifies actions, but assumes the file's layout instead of saying which information matters. An extra heading or blank line could change what those positions contain. Precise steps can be useful when the steps themselves are required; guessed steps can steer the worker away from the goal.

The larger paper makes the assignment usable. Its **question** identifies the needed facts: Saturday visiting hours and what to bring. Its **source** identifies the notice that should support the answer. Its **boundaries** ask the worker to reveal missing details and leave files unchanged. Its **response** asks for two bullets, so the reader can quickly use and check the result. These four labels are a drafting aid for this example, not a mandatory formula or special syntax.

In ordinary language, the request is:

> When can I visit on Saturday, and what should I bring? Use notice.txt. Flag missing details. Do not edit files. Return two bullets.

The pictured notice says Saturday `09:00–12:00` and “Bring a library card.” Those facts support the two bullets at the lower right. This is a **constructed example with an expected answer**, not a recorded agent run. The useful prompt leaves room to read the file and find the relevant lines while keeping the question fixed. It does not ask the worker to invent opening hours or decide that a different document would be more convenient.

Naming `notice.txt` does not make its contents available. Attach or paste the relevant text, or give a file-reading agent an accessible path. If it cannot read the notice, it should report that gap so you can supply it. Relevant source material is part of the information the model receives; wording alone cannot replace that information. [Providing relevant context](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#provide-relevant-context) · [Including context information](https://developers.openai.com/api/docs/guides/prompt-engineering#include-relevant-context-information)

Keep the prompt proportional to the task. For this small question, the notice and a short request are enough; unrelated travel history would add reading without answering it. Include a required method or format when it matters, and explain unfamiliar project terms. You do not need to predict every tool call. If the source omits what to bring, “not stated in the notice” is more useful than an unsupported guess.

A prompt guides behavior; it does not prove the answer or enforce file permissions. Compare the returned facts with the notice, and use the environment's access controls when a boundary must be enforced. GitHub explicitly recommends assessing, testing and confirming generated responses before relying on them. A well-written request still needs that review. [Reviewing Copilot's output](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering#review-copilots-output)

**Give the task, relevant evidence, boundaries and a usable response. Then check the result against the evidence.**

Sometimes words still leave the intended result unclear. Next, [when should we provide an example?](../03-when-should-we-provide-an-example/README.md)

[Topic overview](../README.md) · [Supporting research](research.md)
