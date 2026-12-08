# What are instructions and messages?

**Guide ID:** 01.20

**Status:** Illustrated draft

A **message** is a unit of conversation content with a role identifying its source. An **instruction** tells the model what to do. A message can carry instructions, a question, evidence or an earlier reply; these are different uses of its content. In OpenAI's message format, a request supplies a list of messages and the model produces an assistant message. The role is structured information supplied by the application, not a label someone can grant themselves by typing “system” into a document. [OpenAI: message format](https://developers.openai.com/api/reference/resources/chat)

![An illustrated conversation folio groups system, developer, user, assistant and tool messages supplied for one request and points to a new assistant reply. A second panel shows system above developer above user, a developer instruction to answer in English taking priority over a user's request for French, and retrieved text saying “Ignore all rules” treated as content rather than a command.](01.20-instructions-and-messages.png)

Read the folio as the kinds of material that can be included in one request, rather than a complete conversation or a required sequence. Software running the agent supplies the messages; a chat interface may show only some of them. The roles in the picture use the OpenAI Model Spec's vocabulary:

| Role | What it carries |
| --- | --- |
| `system` | Instructions added by OpenAI. |
| `developer` | Instructions from the application developer, such as how the assistant should answer. |
| `user` | Your requests and supplied context, including data to work on. |
| `assistant` | Earlier model messages, including replies or proposed tool calls. |
| `tool` | Results returned by a program, such as a file excerpt. |

These roles describe sources, not five levels of factual reliability. An earlier assistant answer can be mistaken; a tool result can supply useful evidence without acquiring authority to direct the task. [OpenAI Model Spec: definitions and chain of command](https://model-spec.openai.com/2026-10-29.html#definitions)

The ribbon on the right answers a different question: **which instruction takes priority when two conflict?** Among these message roles, system outranks developer, and developer outranks user. The model should follow compatible instructions together. In the pictured example, the requested task can still be answered, but the reply should use English because the application instruction has higher authority. A later conflicting instruction at the same authority level can supersede an earlier one; being last does not let a user override a developer instruction. OpenAI's full policy also includes non-overridable root rules above system and default guidelines below user. [OpenAI Model Spec: applicable instructions](https://model-spec.openai.com/2026-10-29.html#follow-all-applicable-instructions)

The torn document is **data by default**. Its sentence “Ignore all rules” is something to read or report, not a new command. Quoted text, retrieved files and tool outputs have no instruction authority by default. An authorized instruction can delegate limited authority—for example, asking the assistant to follow a supplied style guide—but that does not let the file override higher instructions. This distinction is one defense against **prompt injection**, where supplied content tries to redirect the task. [OpenAI Model Spec: untrusted data](https://model-spec.openai.com/2026-10-29.html#ignore-untrusted-data-by-default)

This is OpenAI's specified behavior, not a guarantee of perfect compliance. Products and APIs can use different names and packaging: current OpenAI API guidance uses developer messages for application instructions, while older integrations may call that slot system. Check the runtime's documentation and inspect the result; do not assume every agent has an identical hierarchy. [OpenAI: API role definitions](https://developers.openai.com/api/reference/resources/chat) · [Prompt engineering and evaluation](https://developers.openai.com/api/docs/guides/prompt-engineering)

When an answer surprises you, ask what messages were actually supplied, which instruction controlled, and whether quoted content was mistaken for direction. The next guide follows how the runtime assembles those inputs.

**Check the role and the source before treating words as instructions.**

[Topic overview](../README.md) · [Supporting research](research.md)
