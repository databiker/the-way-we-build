# Research · How does an agent make a plan?

[Guide 01.29](README.md)

## Evidence

Verified against the actual primary pages on 2026-12-08. These sources establish a mechanism and supported workflow, not a measured improvement for this example or all current models.

- **01.29 — Goal, observations and next action.** Microsoft, [Understand AI agents](https://code.visualstudio.com/docs/agents/concepts/agents#how-the-concepts-fit-together), page dated 2026-12-02, “How the concepts fit together” and “Agent loop”: a user supplies a goal and constraints; context informs the model's next action; tool output returns as context; evaluation informs another action. This supports a plan based on available information and refinement through observations. It does not require a visible checklist, particular planning algorithm or formal planner for every agent. The guide's definition of a plan as a provisional route is our plain-language synthesis.
- **01.29 — Model, runtime and tools.** Microsoft, [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), “Follow a turn through an agent harness,” steps 1–5: the model requests tools; the harness applies permissions, executes calls, captures and returns results; the model chooses another call, input request or completion. The guide distinguishes proposed steps from execution evidence using these separate responsibilities. A plan is not an authority grant or proof that a call ran.
- **01.29 — Planning deliverable and scope.** Microsoft, [Plan work with agents in VS Code](https://code.visualstudio.com/docs/agents/run/planning), introduction, “How to plan a task,” “Review and refine the plan,” and “Implement or save the plan”: separate planning is useful for uncertain approaches or changes across project parts; small clear edits can be requested directly. A plan identifies relevant files, implementation and verification steps. Approving the plan and tool actions are separate decisions. Verified current documentation, not an executed VS Code exercise; no product controls or defaults are taught. No claim that a planning prompt enforces permissions.
- **01.29 — Environmental feedback and limits.** Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents#agents), 2024-12-19, “Agents”: a clarified task leads to planning and tool use, environmental results help assess progress, and blockers can require human input. Agents can accumulate errors. This is historical engineering experience, not a current-model benchmark. The page explicitly notes that its tooling landscape has changed; only the feedback mechanism is reused, consistent with the current Microsoft agent-loop documentation above.

## Constructed example and boundaries

The local `meeting.txt` trace, its times and the refinement from “update the meeting day” to “edit the meeting line only” are constructed teaching inputs, not copied source results or recorded tool outputs. The two displayed file versions make preservation directly inspectable. The final readback supports only this text-file change. No calendar, email, software installation or live agent run is claimed. The reading exercise requires no setup.

The explicit checklist is an external summary of proposed actions, not a record of private model reasoning. It may be refined rather than discarded when new information arrives. A needed clarification is our recommendation when the target is ambiguous. The guide does not claim that agents always detect ambiguity or revise correctly.

## Alignment

Replaces the outline's open question and broad shared pointer with guide-specific mechanism evidence. Keeps 01.29 focused on one agent's provisional plan, observations and remaining steps. No data/Fabric prerequisite, multi-agent production graph or mandatory business scenario. Detailed stopping rules remain in 01.30 and discretion/permissions in 01.32; no adjacent guide changes required. The three original visual references support style only, not these technical claims.
