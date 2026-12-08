# Research · What makes a useful prompt?

[Guide 01.34](README.md)

Verified 2026-12-08. This guide explains requests and source availability without claiming a measured improvement for any particular model or a completed agent trial.

- **01.34 — Clear requests and relevant context.** GitHub, [Prompt engineering for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering?tool=vscode), current documentation, opened 2026-12-08: introduction; “Start general, then get specific”; “Avoid ambiguity”; “Provide relevant context”. A prompt can be a question or task. Copilot also uses available context; requirements, clear referents and attached relevant material help communicate the request. Limit: this is vendor practice guidance, not a guarantee of compliance or a controlled comparison. Surface-specific attachment commands are intentionally omitted from this concept guide; the subsequent Copilot guide owns setup.
- **01.34 — Available evidence matters.** OpenAI, [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering), current documentation, opened 2026-12-08: “Include relevant context information”. Task-specific information outside training can be supplied as context. Limit: no claim that mentioning a file loads it, that more context is always better, or that the four illustrated labels are required API syntax. The guide's layout-independent task wording is our teaching recommendation.
- **01.34 — Review remains necessary.** GitHub source above, “Review Copilot's output”, explicitly asks users to assess, test and confirm generated code and responses. Limit: prompt clarity is separate from correctness and access enforcement. Reuse the established [instructions-versus-enforcement finding in 01.33](../01-what-makes-an-outcome-clear/research.md); this guide introduces no permissions configuration.
- **Constructed example.** The library notice and expected answer are author-created teaching material, not external facts, an actual library listing or observed agent output. The exact notice is retained in `source/notice.txt`. “Copy line 2, then line 4” illustrates dependence on layout, not evidence that all procedural prompts are inferior. No runtime, model, subscription or tool access is needed to read this comparison. No hands-on agent exercise is prescribed here.

## Shared evidence

- [Design the harness](../../../03-the-workshop/07-harness-engineering/01-what-is-harness-engineering/research.md) retains the broader prompt/context/harness distinction. This guide uses only the prompt/context portion; formal work orders and harness construction wait until The Workshop.
