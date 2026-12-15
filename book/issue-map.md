# Open issues by chapter

[Working table of contents](contents.md) · [Browse current open issues](https://github.com/databiker/the-way-we-build/issues?q=is%3Aissue+is%3Aopen)

**December 14, 2026 · 341 open issues.** All 20 chapters have related questions. We placed 292 issues under a primary chapter, kept 5 supporting records with Chapter 2 and listed [44 other issues](#outside-the-chapter-counts) separately. Pull requests and closed issues are outside this snapshot.

The counts measure how many open issues touch a chapter. Several can ask the same question, and one can inform several chapters. A high count tells us little about the quality of the evidence or how much writing remains.

## Where to focus

- **Start Chapter 2 with the evidence already gathered.** Its 34 issues span the contents of a call, timing, capacity and measurement. The [five supporting records](#chapter-2-research-and-planning) include the research handoff and four reports awaiting review.
- **Combine overlapping questions.** Chapter 6 has 29 issues. Precision, recall, relevance and grounding can inform one comparison of retrieval strategies. In Chapter 8, #510 and #511 even share a title.
- **Strengthen the later decisions.** Chapter 17 has a clear question about 500 work orders. It needs evidence for when to pause or expand a rollout. Chapter 20 has only five primary issues. Trace the operator’s decisions about permissions, acceptance and escalation through Chapters 9, 11 and 14, then revisit who owns the consequences.

## Coverage at a glance

| Chapter | Issues | Editorial focus |
| --- | ---: | --- |
| 1. [A machine that predicts](#1-a-machine-that-predicts) | 16 | Use the published opening as the baseline. Which details about training or inference would change how a reader judges an answer? |
| 2. [What the machine sees](#2-what-the-machine-sees) | 34 | Compare what was available with what reached a particular decision. Change one input and test the effect across repeated trials. |
| 3. [A machine that can act](#3-a-machine-that-can-act) | 13 | Trace a tool request through execution and back into the next call. Who chooses the next action, and what ends the run? |
| 4. [The workshop](#4-the-workshop) | 24 | Trace one decision across the model, harness and environment. Which part would an engineer actually need to change? |
| 5. [A place for knowledge](#5-a-place-for-knowledge) | 8 | The basics of Git are well represented. When two references disagree, how does a maintainer establish which one governs and retire the stale one? |
| 6. [Finding what matters](#6-finding-what-matters) | 29 | Start from the evidence a task needs. Compare direct reading, search and retrieval against the same question before choosing infrastructure. |
| 7. [Teaching the machine how we work](#7-teaching-the-machine-how-we-work) | 7 | Several questions cover how skills load. What evidence would justify adopting a shared skill, maintaining a local one or retiring it? |
| 8. [Designing the tools](#8-designing-the-tools) | 11 | Try the same operation with two tool interfaces. Can the agent distinguish an empty result, a partial check and a failure? |
| 9. [Drawing the boundaries](#9-drawing-the-boundaries) | 17 | Take a rule from the instructions and trace what actually prevents a prohibited action. How can a reviewer test the boundary? |
| 10. [The work order](#10-the-work-order) | 8 | The backlog covers decomposition. How do we preserve intent when reasonable people interpret the same work order differently? |
| 11. [What does good look like?](#11-what-does-good-look-like) | 14 | What could pass every current check and still be wrong? Identify which claims need independent evidence or human judgment. |
| 12. [Seeing what happened](#12-seeing-what-happened) | 17 | Reconstruct one run from the evidence that survived it. Which decisions can we explain, and where does the record run out? |
| 13. [Can we depend on it?](#13-can-we-depend-on-it) | 21 | Choose representative work and an acceptance threshold before comparing runs. Would the test catch a regression the grader shares with the author? |
| 14. [Designing for failure](#14-designing-for-failure) | 12 | Follow a partial success into a retry. What prevents duplicated effects, and when should the system stop or ask for help? |
| 15. [Work that outlives a conversation](#15-work-that-outlives-a-conversation) | 10 | Give a fresh session a checkpoint after an interruption. What can it trust, and what must it verify again? |
| 16. [Organizing the work](#16-organizing-the-work) | 12 | Compare a single workflow with a delegated one. Which decisions require coordination, and what has to cross each handoff? |
| 17. [From one task to hundreds](#17-from-one-task-to-hundreds) | 7 | The backlog covers queues and dispatch. How would we test sustained load, growing review queues and a safe pause before increasing volume? |
| 18. [The economics of intelligence](#18-the-economics-of-intelligence) | 11 | Include rejected work, retries, waiting and review time. Which choice minimizes the cost of a verified result at the required quality? |
| 19. [A system that improves](#19-a-system-that-improves) | 16 | Use a correction from production to propose a change. What evidence justifies keeping it, and what would trigger a rollback? |
| 20. [The operator](#20-the-operator) | 5 | Return to a disputed outcome. Who owns the decision, who can change the rule, and who remains accountable after the next run? |

## Reading the map

Each chapter starts with a suggested entry point. Expand the related questions to see the issue titles without their workflow tags, grouped by what they help explain. The editorial focus above is a proposal for investigation. Existing issue titles and topic labels remain unchanged.

When refreshing the map, compare it with the open issue list, assign each issue once by the question it best serves and update the date and totals. Keep supporting work separate. A chapter can draw on any of these issues without committing to a separate page for each one.

## 1. A machine that predicts

**Start here** · [#434 · What is a model?](https://github.com/databiker/the-way-we-build/issues/434)

[Read the published chapter](https://databiker.github.io/the-way-we-build/#lesson) · [Production record](chapters/01-a-machine-that-predicts/record.md)

<details>
<summary>15 related issues</summary>

**Parameters, prediction and sampling**

- [#446 · What are a language model's learned parameters?](https://github.com/databiker/the-way-we-build/issues/446)
- [#447 · How does a language model predict the next token using parameters and context?](https://github.com/databiker/the-way-we-build/issues/447)
- [#448 · What does temperature zero mean?](https://github.com/databiker/the-way-we-build/issues/448)
- [#452 · Why isn't model behavior deterministic?](https://github.com/databiker/the-way-we-build/issues/452)
- [#460 · What is the difference between behavioral reliability and determinism?](https://github.com/databiker/the-way-we-build/issues/460)

**Inside the model**

- [#572 · What is a transformer?](https://github.com/databiker/the-way-we-build/issues/572)
- [#571 · What is attention?](https://github.com/databiker/the-way-we-build/issues/571)
- [#573 · What is an embedding?](https://github.com/databiker/the-way-we-build/issues/573)
- [#574 · What is a latent representation?](https://github.com/databiker/the-way-we-build/issues/574)
- [#575 · How does a model interpret relationships between tokens?](https://github.com/databiker/the-way-we-build/issues/575)
- [#497 · What is reasoning and how does it differ from generation?](https://github.com/databiker/the-way-we-build/issues/497)

**How behavior is learned**

- [#578 · What is pretraining?](https://github.com/databiker/the-way-we-build/issues/578)
- [#579 · What is post-training?](https://github.com/databiker/the-way-we-build/issues/579)
- [#580 · What is instruction tuning?](https://github.com/databiker/the-way-we-build/issues/580)
- [#581 · What is reinforcement learning?](https://github.com/databiker/the-way-we-build/issues/581)

</details>

## 2. What the machine sees

**Start here** · [#398 · What reaches the model along with my request, and does the order matter?](https://github.com/databiker/the-way-we-build/issues/398)

[Research and planning](#chapter-2-research-and-planning) · [Retrieval](#6-finding-what-matters) · [Evaluation](#13-can-we-depend-on-it)

<details>
<summary>33 related issues</summary>

**What reaches a call**

- [#288 · What is context?](https://github.com/databiker/the-way-we-build/issues/288)
- [#438 · What is available context?](https://github.com/databiker/the-way-we-build/issues/438)
- [#439 · What is loaded context?](https://github.com/databiker/the-way-we-build/issues/439)
- [#455 · How does context get loaded?](https://github.com/databiker/the-way-we-build/issues/455)
- [#456 · What is context assembly?](https://github.com/databiker/the-way-we-build/issues/456)
- [#489 · How do you inspect what context an agent actually receives?](https://github.com/databiker/the-way-we-build/issues/489)
- [#512 · Does tool selection consume context?](https://github.com/databiker/the-way-we-build/issues/512)

**How input influences behavior**

- [#451 · How does context influence model behavior?](https://github.com/databiker/the-way-we-build/issues/451)
- [#442 · How does prompt engineering relate to available and loaded context?](https://github.com/databiker/the-way-we-build/issues/442)
- [#412 · What if I give it more information or take something away? Do I need prompt engineering?](https://github.com/databiker/the-way-we-build/issues/412)
- [#583 · What is in-context learning?](https://github.com/databiker/the-way-we-build/issues/583)
- [#584 · What is the difference between fine-tuning and context engineering?](https://github.com/databiker/the-way-we-build/issues/584)
- [#621 · How does information theory apply to context engineering?](https://github.com/databiker/the-way-we-build/issues/621)

**Timing, position and conflicting instructions**

- [#449 · How can I control the position of context?](https://github.com/databiker/the-way-we-build/issues/449)
- [#450 · How can I control when context is loaded?](https://github.com/databiker/the-way-we-build/issues/450)
- [#453 · Does the order of context matter?](https://github.com/databiker/the-way-we-build/issues/453)
- [#454 · Does the timing of context loading matter?](https://github.com/databiker/the-way-we-build/issues/454)
- [#588 · What happens when instructions conflict?](https://github.com/databiker/the-way-we-build/issues/588)

**Capacity, noise and useful evidence**

- [#431 · What changes when I choose a larger context window?](https://github.com/databiker/the-way-we-build/issues/431)
- [#403 · How can I use 17.5M tokens in a 272K context window?](https://github.com/databiker/the-way-we-build/issues/403)
- [#505 · What happens when the context window fills up?](https://github.com/databiker/the-way-we-build/issues/505)
- [#576 · Does the model understand everything in its context window?](https://github.com/databiker/the-way-we-build/issues/576)
- [#577 · Is context window size the same as effective context capacity?](https://github.com/databiker/the-way-we-build/issues/577)
- [#586 · What is context rot?](https://github.com/databiker/the-way-we-build/issues/586)
- [#587 · What is context pollution?](https://github.com/databiker/the-way-we-build/issues/587)
- [#589 · Can too much context reduce performance?](https://github.com/databiker/the-way-we-build/issues/589)
- [#591 · What is context grounding?](https://github.com/databiker/the-way-we-build/issues/591)

**What to preserve or isolate**

- [#404 · What happens when I click Compact conversation?](https://github.com/databiker/the-way-we-build/issues/404)
- [#504 · What is context compaction?](https://github.com/databiker/the-way-we-build/issues/504)
- [#590 · What is context compression?](https://github.com/databiker/the-way-we-build/issues/590)
- [#529 · What is context isolation?](https://github.com/databiker/the-way-we-build/issues/529)

**How to tell whether a change helped**

- [#458 · Why is context engineering an empirical discipline?](https://github.com/databiker/the-way-we-build/issues/458)
- [#459 · How do we measure the effectiveness of context?](https://github.com/databiker/the-way-we-build/issues/459)

</details>

### Chapter 2 research and planning

These five records support the chapter. The earlier research and teaching brief explore the subject. The later article and research records share source questions already counted above. Review the evidence against this book’s purpose before adopting the earlier structure.

- [#379 · What is the architecture of context engineering?](https://github.com/databiker/the-way-we-build/issues/379)
- [#381 · What should an operator understand about context engineering?](https://github.com/databiker/the-way-we-build/issues/381)
- [#660 · #398 — What reaches the model, and which kind of order matters?](https://github.com/databiker/the-way-we-build/issues/660)
- [#661 · Understanding Context](https://github.com/databiker/the-way-we-build/issues/661)
- [#662 · #661 — Understanding Context](https://github.com/databiker/the-way-we-build/issues/662)

## 3. A machine that can act

**Start here** · [#494 · What is an agent loop?](https://github.com/databiker/the-way-we-build/issues/494)

<details>
<summary>12 related issues</summary>

**From a request to a run**

- [#394 · What is a coding agent? Is that different from the assistant I’m talking to here?](https://github.com/databiker/the-way-we-build/issues/394)
- [#424 · Where does my request go when I hit Go?](https://github.com/databiker/the-way-we-build/issues/424)
- [#475 · What is a single-turn interaction?](https://github.com/databiker/the-way-we-build/issues/475)
- [#476 · What is a multi-turn interaction?](https://github.com/databiker/the-way-we-build/issues/476)
- [#477 · What is an agent run?](https://github.com/databiker/the-way-we-build/issues/477)

**Calling a tool**

- [#491 · How does a model decide to use a tool?](https://github.com/databiker/the-way-we-build/issues/491)
- [#492 · What is function calling?](https://github.com/databiker/the-way-we-build/issues/492)
- [#493 · Does the model actually execute code?](https://github.com/databiker/the-way-we-build/issues/493)
- [#582 · How does a model learn to use tools?](https://github.com/databiker/the-way-we-build/issues/582)

**Control and stopping**

- [#425 · How does it decide what to do next, and when does it stop?](https://github.com/databiker/the-way-we-build/issues/425)
- [#495 · How does an agent know when to stop?](https://github.com/databiker/the-way-we-build/issues/495)
- [#496 · What is the difference between an agent and a workflow?](https://github.com/databiker/the-way-we-build/issues/496)

</details>

## 4. The workshop

**Start here** · [#396 · What is a harness? Which parts come from the model, its provider, GitHub or me?](https://github.com/databiker/the-way-we-build/issues/396)

<details>
<summary>23 related issues</summary>

**What the application supplies**

- [#423 · What exactly have I opened?](https://github.com/databiker/the-way-we-build/issues/423)
- [#433 · What is GitHub Copilot?](https://github.com/databiker/the-way-we-build/issues/433)
- [#397 · When would I use GitHub Copilot, Claude Code or Codex?](https://github.com/databiker/the-way-we-build/issues/397)
- [#435 · What has already been configured for me?](https://github.com/databiker/the-way-we-build/issues/435)
- [#554 · What is an agent harness?](https://github.com/databiker/the-way-we-build/issues/554)
- [#555 · Does my coding agent already have a harness?](https://github.com/databiker/the-way-we-build/issues/555)
- [#556 · What is the difference between a model and a harness?](https://github.com/databiker/the-way-we-build/issues/556)
- [#557 · What happens when I switch models in a coding agent?](https://github.com/databiker/the-way-we-build/issues/557)

**Settings and execution**

- [#443 · What is an agent definition file?](https://github.com/databiker/the-way-we-build/issues/443)
- [#444 · What is agent configuration?](https://github.com/databiker/the-way-we-build/issues/444)
- [#445 · What is an agent's execution environment?](https://github.com/databiker/the-way-we-build/issues/445)
- [#417 · Where is my agent running? What are This computer, Cloud and Environments?](https://github.com/databiker/the-way-we-build/issues/417)
- [#375 · Which settings take effect when an agentic workflow imports shared configuration?](https://github.com/databiker/the-way-we-build/issues/375)
- [#563 · What is model-serving infrastructure?](https://github.com/databiker/the-way-we-build/issues/563)
- [#564 · What is an inference engine?](https://github.com/databiker/the-way-we-build/issues/564)

**What to extend or build**

- [#481 · What is an agent scaffold?](https://github.com/databiker/the-way-we-build/issues/481)
- [#558 · What is a harness extension point?](https://github.com/databiker/the-way-we-build/issues/558)
- [#559 · Am I building or extending a harness?](https://github.com/databiker/the-way-we-build/issues/559)
- [#560 · Is a skill part of a harness?](https://github.com/databiker/the-way-we-build/issues/560)
- [#561 · When should I build my own harness?](https://github.com/databiker/the-way-we-build/issues/561)
- [#562 · What is the difference between an agent harness and an orchestration layer?](https://github.com/databiker/the-way-we-build/issues/562)
- [#482 · How do we know if we are overengineering an agentic system?](https://github.com/databiker/the-way-we-build/issues/482)
- [#622 · How does systems engineering apply to agentic systems?](https://github.com/databiker/the-way-we-build/issues/622)

</details>

## 5. A place for knowledge

**Start here** · [#411 · When I design a repository for agents, what am I actually designing?](https://github.com/databiker/the-way-we-build/issues/411)

<details>
<summary>7 related issues</summary>

**Locating the right copy**

- [#407 · What is a repository, what is Git, and why would I put my work there?](https://github.com/databiker/the-way-we-build/issues/407)
- [#408 · What is a commit? Did the agent save, stage, commit or push my change?](https://github.com/databiker/the-way-we-build/issues/408)
- [#409 · What is a worktree? Which copy of my files is the agent reading?](https://github.com/databiker/the-way-we-build/issues/409)

**How the repository communicates**

- [#426 · Why do docs, templates and instructions all end in .md? What is Markdown?](https://github.com/databiker/the-way-we-build/issues/426)
- [#427 · What is YAML, and why is it at the top of a Markdown file?](https://github.com/databiker/the-way-we-build/issues/427)
- [#428 · What are Copilot instructions? How did they get into my session?](https://github.com/databiker/the-way-we-build/issues/428)
- [#635 · Does how we organize a repository affect retrieval?](https://github.com/databiker/the-way-we-build/issues/635)

</details>

## 6. Finding what matters

**Start here** · [#653 · What is a context retrieval strategy?](https://github.com/databiker/the-way-we-build/issues/653)

<details>
<summary>28 related issues</summary>

**Where to look**

- [#651 · How does an agent navigate a repository?](https://github.com/databiker/the-way-we-build/issues/651)
- [#652 · When should an agent use search versus directly reading files?](https://github.com/databiker/the-way-we-build/issues/652)
- [#401 · Why did it read a TMDL file while tracing a notebook?](https://github.com/databiker/the-way-we-build/issues/401)
- [#592 · What is just-in-time context retrieval?](https://github.com/databiker/the-way-we-build/issues/592)
- [#649 · What is agentic retrieval?](https://github.com/databiker/the-way-we-build/issues/649)
- [#650 · What is the difference between RAG and agent-directed retrieval?](https://github.com/databiker/the-way-we-build/issues/650)
- [#629 · What is retrieval-augmented generation (RAG)?](https://github.com/databiker/the-way-we-build/issues/629)

**Representing and maintaining knowledge**

- [#630 · What is indexing?](https://github.com/databiker/the-way-we-build/issues/630)
- [#631 · What is chunking?](https://github.com/databiker/the-way-we-build/issues/631)
- [#632 · What is metadata?](https://github.com/databiker/the-way-we-build/issues/632)
- [#633 · What is an embedding model?](https://github.com/databiker/the-way-we-build/issues/633)
- [#628 · What is a vector database?](https://github.com/databiker/the-way-we-build/issues/628)
- [#634 · How do you keep an index synchronized with its source?](https://github.com/databiker/the-way-we-build/issues/634)
- [#654 · Do I actually need a vector database?](https://github.com/databiker/the-way-we-build/issues/654)

**Matching and ranking**

- [#636 · What is lexical search?](https://github.com/databiker/the-way-we-build/issues/636)
- [#627 · What is semantic search?](https://github.com/databiker/the-way-we-build/issues/627)
- [#637 · What is semantic similarity?](https://github.com/databiker/the-way-we-build/issues/637)
- [#638 · What is cosine similarity?](https://github.com/databiker/the-way-we-build/issues/638)
- [#639 · What is hybrid search?](https://github.com/databiker/the-way-we-build/issues/639)
- [#640 · What is reranking?](https://github.com/databiker/the-way-we-build/issues/640)
- [#641 · What is query rewriting?](https://github.com/databiker/the-way-we-build/issues/641)
- [#642 · What is graph-based retrieval?](https://github.com/databiker/the-way-we-build/issues/642)

**Testing retrieval and grounding**

- [#645 · What is relevance in information retrieval?](https://github.com/databiker/the-way-we-build/issues/645)
- [#643 · What is retrieval precision?](https://github.com/databiker/the-way-we-build/issues/643)
- [#644 · What is retrieval recall?](https://github.com/databiker/the-way-we-build/issues/644)
- [#646 · What is retrieval evaluation?](https://github.com/databiker/the-way-we-build/issues/646)
- [#647 · What is grounding accuracy?](https://github.com/databiker/the-way-we-build/issues/647)
- [#648 · Can retrieval introduce incorrect or misleading context?](https://github.com/databiker/the-way-we-build/issues/648)

</details>

## 7. Teaching the machine how we work

**Start here** · [#414 · When should I write my own skill, adopt someone else’s or leave the work as a prompt?](https://github.com/databiker/the-way-we-build/issues/414)

<details>
<summary>6 related issues</summary>

**Discovery and scope**

- [#297 · Why does Copilot find a skill on my machine but miss it on yours?](https://github.com/databiker/the-way-we-build/issues/297)
- [#413 · Can I control which skills an agent finds, when they load and when I call one directly?](https://github.com/databiker/the-way-we-build/issues/413)
- [#441 · How do discovery and progressive disclosure work in agent skills?](https://github.com/databiker/the-way-we-build/issues/441)
- [#440 · What is specialized context?](https://github.com/databiker/the-way-we-build/issues/440)

**Choosing the right mechanism**

- [#399 · Copilot says it loaded a skill. What changed, and why did it search Microsoft Learn?](https://github.com/databiker/the-way-we-build/issues/399)
- [#567 · When should I use a hook instead of a skill?](https://github.com/databiker/the-way-we-build/issues/567)

</details>

## 8. Designing the tools

**Start here** · [#569 · How do you design effective tools for agents?](https://github.com/databiker/the-way-we-build/issues/569)

<details>
<summary>10 related issues</summary>

**Interfaces and protocols**

- [#568 · What is tool engineering?](https://github.com/databiker/the-way-we-build/issues/568)
- [#507 · What is a tool definition?](https://github.com/databiker/the-way-we-build/issues/507)
- [#508 · What is a tool schema?](https://github.com/databiker/the-way-we-build/issues/508)
- [#509 · What is MCP?](https://github.com/databiker/the-way-we-build/issues/509)
- [#415 · What are MCP, plugins, skills, extensions and canvases? Which one do I need?](https://github.com/databiker/the-way-we-build/issues/415)
- [#510 · What is the difference between a skill, a tool and an MCP server?](https://github.com/databiker/the-way-we-build/issues/510)
- [#511 · What is the difference between a skill, a tool and an MCP server?](https://github.com/databiker/the-way-we-build/issues/511)

**Selecting and assessing tools**

- [#513 · Can an agent have too many tools?](https://github.com/databiker/the-way-we-build/issues/513)
- [#655 · How can an agent tell that a tool checked too little to say nothing changed?](https://github.com/databiker/the-way-we-build/issues/655)
- [#570 · How do you evaluate agent tools?](https://github.com/databiker/the-way-we-build/issues/570)

</details>

## 9. Drawing the boundaries

**Start here** · [#418 · If the agent ignores my instructions, what can I actually enforce?](https://github.com/databiker/the-way-we-build/issues/418)

<details>
<summary>16 related issues</summary>

**Control and enforcement**

- [#457 · Influence versus enforcement: how do we control agent behavior?](https://github.com/databiker/the-way-we-build/issues/457)
- [#461 · How do we build deterministic controls around probabilistic models?](https://github.com/databiker/the-way-we-build/issues/461)
- [#406 · When do I use Interactive, Plan or Autopilot, and what does Approve all allow?](https://github.com/databiker/the-way-we-build/issues/406)
- [#566 · What is an agent hook?](https://github.com/databiker/the-way-we-build/issues/566)
- [#514 · What is a capability boundary?](https://github.com/databiker/the-way-we-build/issues/514)

**Trust and isolation**

- [#540 · What is prompt injection?](https://github.com/databiker/the-way-we-build/issues/540)
- [#541 · What is trusted versus untrusted context?](https://github.com/databiker/the-way-we-build/issues/541)
- [#542 · What is a trust boundary?](https://github.com/databiker/the-way-we-build/issues/542)
- [#543 · What is sandboxing?](https://github.com/databiker/the-way-we-build/issues/543)
- [#544 · What is least privilege?](https://github.com/databiker/the-way-we-build/issues/544)
- [#546 · How do you limit an agent's blast radius?](https://github.com/databiker/the-way-we-build/issues/546)

**Identity, permissions and review**

- [#515 · How does an agent authenticate?](https://github.com/databiker/the-way-we-build/issues/515)
- [#329 · How can a workflow use a credential without showing it to the agent?](https://github.com/databiker/the-way-we-build/issues/329)
- [#298 · What changes when you disable an MCP tool but keep the connection?](https://github.com/databiker/the-way-we-build/issues/298)
- [#354 · Why can a bot open a pull request and still leave its checks waiting?](https://github.com/databiker/the-way-we-build/issues/354)
- [#350 · How do you review what a workflow change actually does?](https://github.com/databiker/the-way-we-build/issues/350)

</details>

## 10. The work order

**Start here** · [#519 · What makes a work order well defined?](https://github.com/databiker/the-way-we-build/issues/519)

<details>
<summary>7 related issues</summary>

**Suitability and size**

- [#516 · What makes a task suitable for an agent?](https://github.com/databiker/the-way-we-build/issues/516)
- [#517 · What is task decomposition?](https://github.com/databiker/the-way-we-build/issues/517)
- [#518 · What is task granularity?](https://github.com/databiker/the-way-we-build/issues/518)
- [#522 · Can a task be too large or too small?](https://github.com/databiker/the-way-we-build/issues/522)

**From intent to acceptance**

- [#593 · What makes an instruction effective?](https://github.com/databiker/the-way-we-build/issues/593)
- [#594 · What is a specification?](https://github.com/databiker/the-way-we-build/issues/594)
- [#520 · What is an acceptance criterion?](https://github.com/databiker/the-way-we-build/issues/520)

</details>

## 11. What does good look like?

**Start here** · [#420 · How do I know the agent did the right work when I can’t review every line of code?](https://github.com/databiker/the-way-we-build/issues/420)

<details>
<summary>13 related issues</summary>

**What counts as evidence**

- [#521 · What is a verification oracle?](https://github.com/databiker/the-way-we-build/issues/521)
- [#612 · Is confidence the same as correctness?](https://github.com/databiker/the-way-we-build/issues/612)
- [#352 · When a specification and the code disagree, which should the factory change?](https://github.com/databiker/the-way-we-build/issues/352)
- [#353 · What does a proof still ask a code reviewer to trust?](https://github.com/databiker/the-way-we-build/issues/353)

**Specifying behavior**

- [#595 · What is an invariant?](https://github.com/databiker/the-way-we-build/issues/595)
- [#596 · What is a precondition?](https://github.com/databiker/the-way-we-build/issues/596)
- [#597 · What is a postcondition?](https://github.com/databiker/the-way-we-build/issues/597)
- [#598 · What is a contract?](https://github.com/databiker/the-way-we-build/issues/598)

**Where verification can fail**

- [#599 · What is property-based testing?](https://github.com/databiker/the-way-we-build/issues/599)
- [#600 · What is formal verification?](https://github.com/databiker/the-way-we-build/issues/600)
- [#624 · How do formal methods apply to agentic systems engineering?](https://github.com/databiker/the-way-we-build/issues/624)
- [#377 · Why can a refactor break a check when the behavior stays the same?](https://github.com/databiker/the-way-we-build/issues/377)
- [#658 · Can two parts of a workflow pass their own tests and still disagree?](https://github.com/databiker/the-way-we-build/issues/658)

</details>

## 12. Seeing what happened

**Start here** · [#471 · What is an agent execution trace?](https://github.com/databiker/the-way-we-build/issues/471)

<details>
<summary>16 related issues</summary>

**What the operator can see**

- [#479 · What is agent observability?](https://github.com/databiker/the-way-we-build/issues/479)
- [#430 · Is this list of activity everything that happened?](https://github.com/databiker/the-way-we-build/issues/430)
- [#400 · Why does the same notebook appear over and over in the activity log?](https://github.com/databiker/the-way-we-build/issues/400)
- [#402 · What do Session, Plan, Changes and Artifacts actually tell me?](https://github.com/databiker/the-way-we-build/issues/402)
- [#355 · How can you tell why a scheduled workflow produced nothing?](https://github.com/databiker/the-way-we-build/issues/355)

**Recording and connecting events**

- [#484 · What is instrumentation?](https://github.com/databiker/the-way-we-build/issues/484)
- [#485 · What is telemetry?](https://github.com/databiker/the-way-we-build/issues/485)
- [#486 · What are logs, metrics and traces?](https://github.com/databiker/the-way-we-build/issues/486)
- [#487 · What is a span in an agent trace?](https://github.com/databiker/the-way-we-build/issues/487)
- [#488 · What is distributed tracing?](https://github.com/databiker/the-way-we-build/issues/488)
- [#490 · What is OpenTelemetry and how does it apply to agents?](https://github.com/databiker/the-way-we-build/issues/490)

**Which version and attempt produced the result**

- [#322 · How do you prove the workflow you reviewed is the workflow that ran?](https://github.com/databiker/the-way-we-build/issues/322)
- [#323 · What did this workflow run actually depend on?](https://github.com/databiker/the-way-we-build/issues/323)
- [#351 · How can a PR compare two builds without rebuilding either one?](https://github.com/databiker/the-way-we-build/issues/351)
- [#373 · How do you tell which attempt produced a workflow artifact?](https://github.com/databiker/the-way-we-build/issues/373)
- [#659 · How can a dependency change without changing its version?](https://github.com/databiker/the-way-we-build/issues/659)

</details>

## 13. Can we depend on it?

**Start here** · [#483 · What is the minimum viable evaluation system?](https://github.com/databiker/the-way-we-build/issues/483)

<details>
<summary>20 related issues</summary>

**Building an evaluation**

- [#462 · What is an eval?](https://github.com/databiker/the-way-we-build/issues/462)
- [#464 · How do evals differ from traditional software tests?](https://github.com/databiker/the-way-we-build/issues/464)
- [#465 · What is an evaluation harness?](https://github.com/databiker/the-way-we-build/issues/465)
- [#467 · What is an evaluation suite?](https://github.com/databiker/the-way-we-build/issues/467)
- [#468 · What is an evaluation trial?](https://github.com/databiker/the-way-we-build/issues/468)
- [#466 · What is a grader?](https://github.com/databiker/the-way-we-build/issues/466)
- [#474 · How do you evaluate the evaluator?](https://github.com/databiker/the-way-we-build/issues/474)
- [#656 · What should an evaluator be allowed to see and do?](https://github.com/databiker/the-way-we-build/issues/656)

**What to evaluate**

- [#472 · What are capability and regression evals?](https://github.com/databiker/the-way-we-build/issues/472)
- [#478 · What is trajectory evaluation?](https://github.com/databiker/the-way-we-build/issues/478)
- [#480 · How do you evaluate single-turn, multi-turn and agentic systems?](https://github.com/databiker/the-way-we-build/issues/480)
- [#463 · What is eval-driven development?](https://github.com/databiker/the-way-we-build/issues/463)

**Comparisons, uncertainty and generalization**

- [#469 · What is a baseline?](https://github.com/databiker/the-way-we-build/issues/469)
- [#470 · What is an ablation study?](https://github.com/databiker/the-way-we-build/issues/470)
- [#473 · What are pass@k and pass^k?](https://github.com/databiker/the-way-we-build/issues/473)
- [#611 · What is model confidence?](https://github.com/databiker/the-way-we-build/issues/611)
- [#613 · What is calibration?](https://github.com/databiker/the-way-we-build/issues/613)
- [#616 · What is out-of-distribution behavior?](https://github.com/databiker/the-way-we-build/issues/616)
- [#618 · How does probability and statistics apply to agentic systems engineering?](https://github.com/databiker/the-way-we-build/issues/618)
- [#619 · How does experimental design apply to agentic systems engineering?](https://github.com/databiker/the-way-we-build/issues/619)

</details>

## 14. Designing for failure

**Start here** · [#535 · What is a failure mode?](https://github.com/databiker/the-way-we-build/issues/535)

<details>
<summary>11 related issues</summary>

**How errors spread**

- [#536 · What is error propagation?](https://github.com/databiker/the-way-we-build/issues/536)
- [#534 · What is fault tolerance?](https://github.com/databiker/the-way-we-build/issues/534)
- [#614 · What is hallucination?](https://github.com/databiker/the-way-we-build/issues/614)
- [#615 · What is epistemic uncertainty?](https://github.com/databiker/the-way-we-build/issues/615)
- [#623 · How does reliability engineering apply to agentic systems?](https://github.com/databiker/the-way-we-build/issues/623)

**Recovery and escalation**

- [#532 · What is idempotency?](https://github.com/databiker/the-way-we-build/issues/532)
- [#533 · What is a retry policy?](https://github.com/databiker/the-way-we-build/issues/533)
- [#537 · What is rollback?](https://github.com/databiker/the-way-we-build/issues/537)
- [#538 · What is graceful degradation?](https://github.com/databiker/the-way-we-build/issues/538)
- [#617 · How do we design systems that recognize when they should stop or abstain?](https://github.com/databiker/the-way-we-build/issues/617)
- [#539 · When should a system escalate to a human?](https://github.com/databiker/the-way-we-build/issues/539)

</details>

## 15. Work that outlives a conversation

**Start here** · [#506 · How does an agent resume interrupted work?](https://github.com/databiker/the-way-we-build/issues/506)

<details>
<summary>9 related issues</summary>

**State, history and checkpoints**

- [#499 · Is a language model stateless?](https://github.com/databiker/the-way-we-build/issues/499)
- [#500 · What is state in an agentic system?](https://github.com/databiker/the-way-we-build/issues/500)
- [#601 · What is a state machine?](https://github.com/databiker/the-way-we-build/issues/601)
- [#503 · What is a checkpoint?](https://github.com/databiker/the-way-we-build/issues/503)
- [#319 · How can several runs share state without rewriting history?](https://github.com/databiker/the-way-we-build/issues/319)
- [#416 · Should I start a new chat, a session or a project? Where should I keep things?](https://github.com/databiker/the-way-we-build/issues/416)

**Memory and correction**

- [#501 · What is agent memory?](https://github.com/databiker/the-way-we-build/issues/501)
- [#502 · Is memory just stored context?](https://github.com/databiker/the-way-we-build/issues/502)
- [#300 · How does an agent unlearn a rule that used to be true?](https://github.com/databiker/the-way-we-build/issues/300)

</details>

## 16. Organizing the work

**Start here** · [#524 · What is orchestration?](https://github.com/databiker/the-way-we-build/issues/524)

<details>
<summary>11 related issues</summary>

**Dependencies and coordination**

- [#523 · How do dependencies affect agent execution?](https://github.com/databiker/the-way-we-build/issues/523)
- [#525 · What is routing?](https://github.com/databiker/the-way-we-build/issues/525)
- [#530 · What is a handoff?](https://github.com/databiker/the-way-we-build/issues/530)
- [#374 · What happens when the two builds a pull request needs finish out of order?](https://github.com/databiker/the-way-we-build/issues/374)
- [#296 · Can one agent session make two repositories change together?](https://github.com/databiker/the-way-we-build/issues/296)
- [#328 · How do you share a workflow across repositories without copying it everywhere?](https://github.com/databiker/the-way-we-build/issues/328)

**Deciding when to delegate**

- [#526 · What is delegation?](https://github.com/databiker/the-way-we-build/issues/526)
- [#527 · What is a subagent?](https://github.com/databiker/the-way-we-build/issues/527)
- [#429 · Did it read an agent file or actually bring in another agent?](https://github.com/databiker/the-way-we-build/issues/429)
- [#528 · When should agents execute in parallel?](https://github.com/databiker/the-way-we-build/issues/528)
- [#531 · When is a multi-agent system actually beneficial?](https://github.com/databiker/the-way-we-build/issues/531)

</details>

## 17. From one task to hundreds

**Start here** · [#421 · How would I trust this process with 500 different work orders?](https://github.com/databiker/the-way-we-build/issues/421)

See also [Can we depend on it?](#13-can-we-depend-on-it) and [The economics of intelligence](#18-the-economics-of-intelligence) for deciding whether to expand a rollout.

<details>
<summary>6 related issues</summary>

**Dispatch and scheduling**

- [#419 · When should I use an automation? What are GitHub Actions and why would I use them?](https://github.com/databiker/the-way-we-build/issues/419)
- [#356 · When should new workflow runs wait, replace a pending run, or supersede work in progress?](https://github.com/databiker/the-way-we-build/issues/356)
- [#376 · When should a worker be allowed to add jobs to its own queue?](https://github.com/databiker/the-way-we-build/issues/376)
- [#657 · When should a worker trust a dispatch after the factory has changed?](https://github.com/databiker/the-way-we-build/issues/657)

**Capacity and contention**

- [#303 · Why does a tiny code change get slower as more agents join the repo?](https://github.com/databiker/the-way-we-build/issues/303)
- [#625 · How does operations research apply to agent factories?](https://github.com/databiker/the-way-we-build/issues/625)

</details>

## 18. The economics of intelligence

**Start here** · [#551 · What is cost per successful task?](https://github.com/databiker/the-way-we-build/issues/551)

<details>
<summary>10 related issues</summary>

**Models and routing**

- [#405 · Which model should I choose, what is effort, and what does Copilot Fusion change?](https://github.com/databiker/the-way-we-build/issues/405)
- [#549 · How do you select the appropriate model?](https://github.com/databiker/the-way-we-build/issues/549)
- [#299 · Can a model that wins a DAX benchmark lose in your workshop?](https://github.com/databiker/the-way-we-build/issues/299)
- [#550 · What is model routing?](https://github.com/databiker/the-way-we-build/issues/550)
- [#321 · How does an agent factory learn which model should handle each job?](https://github.com/databiker/the-way-we-build/issues/321)
- [#552 · When is deterministic code preferable to an LLM?](https://github.com/databiker/the-way-we-build/issues/552)

**Run costs and caching**

- [#547 · What drives the cost of an agent run?](https://github.com/databiker/the-way-we-build/issues/547)
- [#498 · What is inference-time compute?](https://github.com/databiker/the-way-we-build/issues/498)
- [#548 · What is prompt caching?](https://github.com/databiker/the-way-we-build/issues/548)
- [#565 · What is a KV cache?](https://github.com/databiker/the-way-we-build/issues/565)

</details>

## 19. A system that improves

**Start here** · [#318 · How do you A/B test an agentic workflow before changing the factory?](https://github.com/databiker/the-way-we-build/issues/318)

<details>
<summary>15 related issues</summary>

**Feedback and control**

- [#602 · What is a feedback loop?](https://github.com/databiker/the-way-we-build/issues/602)
- [#603 · What is a control loop?](https://github.com/databiker/the-way-we-build/issues/603)
- [#604 · What is an inner loop versus an outer loop?](https://github.com/databiker/the-way-we-build/issues/604)
- [#620 · How does control theory apply to agentic systems engineering?](https://github.com/databiker/the-way-we-build/issues/620)
- [#626 · How does cybernetics apply to agentic systems?](https://github.com/databiker/the-way-we-build/issues/626)

**Learning from corrections**

- [#585 · Can an agent learn from its mistakes without retraining?](https://github.com/databiker/the-way-we-build/issues/585)
- [#605 · What is automated prompt optimization?](https://github.com/databiker/the-way-we-build/issues/605)
- [#606 · Can agents improve their own skills?](https://github.com/databiker/the-way-we-build/issues/606)
- [#607 · What is self-reflection?](https://github.com/databiker/the-way-we-build/issues/607)
- [#327 · Can the factory maintain its own workflows?](https://github.com/databiker/the-way-we-build/issues/327)

**What to optimize and protect**

- [#553 · How do you optimize an agentic system?](https://github.com/databiker/the-way-we-build/issues/553)
- [#608 · What is an optimization objective?](https://github.com/databiker/the-way-we-build/issues/608)
- [#609 · What is reward hacking?](https://github.com/databiker/the-way-we-build/issues/609)
- [#610 · What prevents a self-improving system from regressing?](https://github.com/databiker/the-way-we-build/issues/610)
- [#326 · How do you prove a simplifier preserved behavior?](https://github.com/databiker/the-way-we-build/issues/326)

</details>

## 20. The operator

**Start here** · [#395 · What’s my job when an agent writes the code and does the task for me?](https://github.com/databiker/the-way-we-build/issues/395)

Follow the operator’s earlier decisions in [Chapter 9](#9-drawing-the-boundaries), [Chapter 11](#11-what-does-good-look-like), [Chapter 14](#14-designing-for-failure) and [Chapter 17](#17-from-one-task-to-hundreds).

<details>
<summary>4 related issues</summary>

**Intervention and approval**

- [#320 · How can a human redirect a workflow that is already running?](https://github.com/databiker/the-way-we-build/issues/320)
- [#410 · What is a pull request, and what am I actually approving?](https://github.com/databiker/the-way-we-build/issues/410)
- [#545 · What is human-in-the-loop?](https://github.com/databiker/the-way-we-build/issues/545)

**How the work changes**

- [#357 · How can we be more ambitious with AI?](https://github.com/databiker/the-way-we-build/issues/357)

</details>

## Outside the chapter counts

These 44 open issues retain their original context. Earlier chapter numbers refer to earlier plans. Some examples may still help the new book, such as an interrupted data delivery for the discussion of recovery.

### Earlier plans (5)

- [#26 · Develop Chapter 3 — The first work order and identity](https://github.com/databiker/the-way-we-build/issues/26)
- [#32 · Develop Chapter 7 into a reviewed draft](https://github.com/databiker/the-way-we-build/issues/32)
- [#34 · Develop the whole book into a reviewed manuscript](https://github.com/databiker/the-way-we-build/issues/34)
- [#317 · Editorial roadmap: Build and operate an agent factory](https://github.com/databiker/the-way-we-build/issues/317)
- [#393 · Part I — What happens when I hit Go?](https://github.com/databiker/the-way-we-build/issues/393)

### Publication tooling (1)

- [#158 · Make the verified Figma publication transfer repeatable](https://github.com/databiker/the-way-we-build/issues/158)

### Data engineering and Fabric (38)

<details>
<summary>View application-specific issues</summary>

- [#112 · Develop illustrated guide 06.01 — What is a notebook?](https://github.com/databiker/the-way-we-build/issues/112)
- [#113 · Develop illustrated guide 06.11 — What happens when a notebook cell runs?](https://github.com/databiker/the-way-we-build/issues/113)
- [#114 · Develop illustrated guide 06.02 — Spark and SQL](https://github.com/databiker/the-way-we-build/issues/114)
- [#115 · Develop illustrated guide 06.12 — What is Python and what is PySpark?](https://github.com/databiker/the-way-we-build/issues/115)
- [#116 · Develop illustrated guide 06.13 — How does Spark distribute work?](https://github.com/databiker/the-way-we-build/issues/116)
- [#117 · Develop illustrated guide 06.14 — What is a partition and a shuffle?](https://github.com/databiker/the-way-we-build/issues/117)
- [#118 · Develop illustrated guide 06.09 — What is a DataFrame?](https://github.com/databiker/the-way-we-build/issues/118)
- [#119 · Develop illustrated guide 06.15 — What is a SQL query?](https://github.com/databiker/the-way-we-build/issues/119)
- [#120 · Develop illustrated guide 06.16 — When does a DataFrame do its work?](https://github.com/databiker/the-way-we-build/issues/120)
- [#121 · Develop illustrated guide 06.10 — How do we transform data?](https://github.com/databiker/the-way-we-build/issues/121)
- [#122 · Develop illustrated guide 06.17 — How does a join connect two tables?](https://github.com/databiker/the-way-we-build/issues/122)
- [#123 · Develop illustrated guide 06.18 — How do we group and aggregate data?](https://github.com/databiker/the-way-we-build/issues/123)
- [#124 · Develop illustrated guide 06.19 — How do we read and write a table?](https://github.com/databiker/the-way-we-build/issues/124)
- [#125 · Develop illustrated guide 06.20 — What is a function?](https://github.com/databiker/the-way-we-build/issues/125)
- [#126 · Develop illustrated guide 06.03 — What is a utility?](https://github.com/databiker/the-way-we-build/issues/126)
- [#127 · Develop illustrated guide 06.21 — What are modules and libraries?](https://github.com/databiker/the-way-we-build/issues/127)
- [#128 · Develop illustrated guide 06.22 — What is an engineering environment?](https://github.com/databiker/the-way-we-build/issues/128)
- [#130 · Develop illustrated guide 06.05 — What is parameterization?](https://github.com/databiker/the-way-we-build/issues/130)
- [#131 · Develop illustrated guide 06.23 — How do we validate configuration?](https://github.com/databiker/the-way-we-build/issues/131)
- [#132 · Develop illustrated guide 06.24 — How do we test reusable code?](https://github.com/databiker/the-way-we-build/issues/132)
- [#133 · Develop illustrated guide 06.06 — What is a data pipeline?](https://github.com/databiker/the-way-we-build/issues/133)
- [#134 · Develop illustrated guide 06.25 — What is a pipeline activity?](https://github.com/databiker/the-way-we-build/issues/134)
- [#135 · Develop illustrated guide 06.26 — How do pipeline dependencies work?](https://github.com/databiker/the-way-we-build/issues/135)
- [#136 · Develop illustrated guide 06.27 — What starts a pipeline?](https://github.com/databiker/the-way-we-build/issues/136)
- [#138 · Develop illustrated guide 06.29 — What makes a rerun safe?](https://github.com/databiker/the-way-we-build/issues/138)
- [#140 · Develop illustrated guide 06.07 — Work order 02: Ingest a table](https://github.com/databiker/the-way-we-build/issues/140)
- [#141 · Develop illustrated guide 06.08 — When the delivery stops halfway](https://github.com/databiker/the-way-we-build/issues/141)
- [#142 · Develop illustrated guide 07.01 — Medallion architecture](https://github.com/databiker/the-way-we-build/issues/142)
- [#143 · Develop illustrated guide 07.02 — Bronze: preserve the source](https://github.com/databiker/the-way-we-build/issues/143)
- [#144 · Develop illustrated guide 07.06 — Where does source data come from?](https://github.com/databiker/the-way-we-build/issues/144)
- [#145 · Develop illustrated guide 07.07 — What is a full load or an incremental load?](https://github.com/databiker/the-way-we-build/issues/145)
- [#146 · Develop illustrated guide 07.08 — What is change data capture?](https://github.com/databiker/the-way-we-build/issues/146)
- [#147 · Develop illustrated guide 07.09 — When do we append, overwrite or merge?](https://github.com/databiker/the-way-we-build/issues/147)
- [#148 · Develop illustrated guide 07.10 — What is schema drift?](https://github.com/databiker/the-way-we-build/issues/148)
- [#149 · Develop illustrated guide 07.11 — How do we preserve source provenance?](https://github.com/databiker/the-way-we-build/issues/149)
- [#150 · Develop illustrated guide 07.12 — How do we handle late and replayed records?](https://github.com/databiker/the-way-we-build/issues/150)
- [#152 · Develop illustrated guide 07.13 — What is data cleaning?](https://github.com/databiker/the-way-we-build/issues/152)
- [#302 · Why can a Power BI report render successfully with missing images?](https://github.com/databiker/the-way-we-build/issues/302)

</details>

[Back to coverage](#coverage-at-a-glance) · [Working table of contents](contents.md)
