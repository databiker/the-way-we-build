# Research · What are instructions and messages?

[Guide 01.20](README.md)

## Verified foundations

Verified 2026-12-08. Scope is the OpenAI message model and documented API vocabulary; no universal hierarchy across vendors is claimed.

- **Message structure and roles.** OpenAI's [Chat API reference](https://developers.openai.com/api/reference/resources/chat), sections `ChatCompletionMessageParam`, `ChatCompletionDeveloperMessageParam`, `ChatCompletionUserMessageParam`, `ChatCompletionAssistantMessageParam` and `ChatCompletionToolMessageParam`, defines role/content fields, user-supplied context, assistant messages and program results. Its current developer/system entries say newer models use developer messages for application instructions. This is the API compatibility basis, rather than treating the Model Spec's conceptual `system` label as a universal application parameter.
- **Authority and content boundaries.** OpenAI, [Model Spec, 2026-10-29](https://model-spec.openai.com/2026-10-29.html), “Definitions,” “Follow all applicable instructions” and “Ignore untrusted data by default.” These establish the role meanings used by the artwork, the conflict rule, same-authority supersession and bounded delegation. Root/system/developer/user/guideline are the full policy levels; assistant/tool and quoted or untrusted content have no authority by default. The illustration intentionally shows only the three message roles that supply instructions by default. The guide names the omitted policy levels.
- **Intended behavior versus performance.** OpenAI, [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering), “Prompt engineering” and “Message roles and instruction following,” documents application instruction priority, nondeterministic generation and evaluation across model snapshots. This supports qualifying the hierarchy as specified behavior and checking actual outputs. No experiment or attack-resistance measurement was performed for this guide.

## Teaching limits

The language conflict is a hypothetical worked example, not an observed model run. The folio inventories possible roles, not an API-valid chronological tool-call transcript, mandatory sequence or claim that all prior history is always present. Message authority is distinct from source accuracy. General context assembly belongs to 01.21; permission enforcement and tool execution belong to later guides. The page introduces prompt injection only to explain why retrieved text is not automatically an instruction; it does not claim that role boundaries make an application secure.

## Continuity

The accepted prerequisite 01.04 at candidate `d1060d939aee4bfc877970622e05ef2505a48fbb` establishes finite context and software-supplied inputs. This guide adds role/content structure and instruction authority without changing that prerequisite. [Shared context-engineering evidence](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md#working-vocabulary-and-evidence) remains relevant to later assembly work.

## Open questions

None blocking this bounded concept explanation. Other runtimes need their own verified message mapping; the guide does not supply one.
