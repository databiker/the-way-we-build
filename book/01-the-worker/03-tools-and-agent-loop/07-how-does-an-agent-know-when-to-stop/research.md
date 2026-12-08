# Research · How does an agent know when to stop?

[Guide 01.30](README.md)

## Evidence

Verified 2026-12-08. Scope: mechanism and proposed bounded practice; no empirical performance claim.

- **01.30 — What decides the next step?** Microsoft, [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), page dated 2026-12-02, “Follow a turn through an agent harness”, steps 2–4. The model returns a response or tool request; the harness applies configured permission/approval rules, captures results and returns them to the model; the model can request another tool, ask for input or finish. “Harness” is introduced in the guide as the runtime coordinating the loop. This describes supported VS Code architecture, not a guarantee that a model correctly judges completion or that every runtime has identical controls.
- **01.30 — Evidence, limits and intervention.** Anthropic Engineering, [Building effective agents](https://www.anthropic.com/research/building-effective-agents#agents), published 2024-12-19, “Agents”, paragraphs 1–3: environmental feedback informs progress, agents can pause at checkpoints/blockers, and stopping conditions such as a maximum iteration count can retain control. The article now flags changed tooling; use this as an engineering pattern, not as current API documentation or proof that two retries are optimal. The guide's explicit repair budget and handoff fields are our proposed practice.
- **01.30 — Human review remains separate.** Microsoft, [Understand AI agents](https://code.visualstudio.com/docs/agents/concepts/agents#stay-in-control), page dated 2026-12-02, “How agents work” steps 4–5 and “Stay in control”: tool results support validation, while the person reviews changes and results, can stop the agent and decides which changes to keep. A passed check supports only the behavior that check covers; the tiny text comparison is a constructed explanation, not proof that real agents always stop correctly.

## Example and limits

The picture compares three possible runs of correcting `Bring teh book.` to `Bring the book.` while preserving the remaining text. Permission denial and two failed edit/check attempts are invented observations. They were not induced in a live agent session. Two attempts is an illustrative limit, not a measured optimum. No installation, model/version-specific setting or executable exercise is required. A pause can be resumed after the missing permission/decision is supplied; exhausted-budget work needs an explicit decision about a new approach or further budget. Do not expand access or silently reset the counter.

## Alignment

Develops the existing guide scope: successful checks, missing permission and exhausted attempts, with handoff rather than indefinite correction. Preserves 01.29's distinction between planned work and observed work; leaves autonomy settings to 01.32. No neighboring guide changes are required.
