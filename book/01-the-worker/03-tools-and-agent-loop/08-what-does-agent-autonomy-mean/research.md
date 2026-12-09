# Research · What does agent autonomy mean?

[Guide 01.32](README.md)

Production evidence snapshot: 2026-12-08, before independent review. The canonical `README.md` owns current guide status.

## Evidence

- **01.32 — What is delegated?** Finding: an agent lets a language model direct intermediate process and tool choices, using environmental feedback; this differs from prescribing the path. Evidence: Erik Schluntz and Barry Zhang, Anthropic, [Building effective agents](https://www.anthropic.com/research/building-effective-agents), 2024-12-19, “What are agents?” and “Agents”. Opened 2026-12-08. The page now flags tooling changes since publication; we reuse the architectural distinction and feedback/checkpoint principle, not historical product or performance claims. Limit: terminology varies; the guide's three requests illustrate discretion, not a universal autonomy scale. More discretion does not establish better results.
- **01.32 — Who executes and applies approval?** Finding: the model returns a response or tool request; the harness applies configured permission and approval rules, routes execution and returns results. Evidence: Microsoft, [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses#follow-a-turn-through-an-agent-harness), “Follow a turn through an agent harness”, steps 2–4; live documentation checked 2026-12-08. Limit: this establishes the documented VS Code harness responsibilities, not identical controls in every runtime. No specific UI or mode is taught here.
- **01.32 — Instruction, authorization and review differ.** Finding: a request constrains intended behavior but does not change tools or permissions. Users can select tools and approval requirements, stop or redirect work and review changes and validation. Evidence: Microsoft, [Understand AI agents](https://code.visualstudio.com/docs/agents/concepts/agents#choose-what-the-agent-should-do), “Choose what the agent should do” and “Stay in control”; page dated 2026-12-02, opened 2026-12-08. Limit: exact controls depend on the harness and environment. “Capability is not authority” and asking before changing a different file or sharing are our explanation of assignment scope, not claims that software always enforces user intent.
- **01.32 — Can boundaries exist outside the prompt?** Finding: operating-system filesystem and network isolation can constrain the resources accessible to an agent's commands; policy and sandboxing are separate from asking the model to behave. Evidence: Anthropic Engineering, [Beyond permission prompts: making Claude Code more secure and autonomous](https://www.anthropic.com/research/claude-code-sandboxing), 2025-10-20, “Sandboxing: a safer and more autonomous approach”, especially the two boundaries and OS primitives. Opened 2026-12-08. Limit: used as an implementation example, not current setup instructions, a blanket security guarantee or proof that a permitted operation is correct. No reduction-in-prompts statistic is taught.

## Constructed example and teaching decisions

The three panels and proposed `note.txt` instruction are authored teaching examples. They were not executed in an agent product. The middle request specifies read/edit/read-back; the right request delegates intermediate choices while retaining file, success and approval boundaries. “Read”, “Choose an edit” and “Check” are a possible loop, not a promise of a fixed call count or hidden reasoning transcript. The literal spelling comparison is independently readable: `Bring teh book.` becomes `Bring the book.`, with all other characters unchanged.

The closed gate stands for a reserved approval decision, not a physical or automatically configured software barrier. No learner installation, commands or unverified runtime exercise is proposed. No empirical reliability or security claim is needed. Product-specific setup and a runnable local assignment wait for later guides; subagent delegation belongs to 01.31, next in reading order.

## Verification limits

Sources were opened and relevant sections read on 2026-12-08. No live agent permission configuration or end-to-end agent repair was executed for this concept guide. Independent editorial, technical and visual review is separate from this production snapshot.
