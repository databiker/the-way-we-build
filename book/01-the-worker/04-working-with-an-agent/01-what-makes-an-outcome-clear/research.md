# Research · What makes an outcome clear?

[Guide 01.33](README.md)

## Evidence

Verified 2026-12-08. These are documented engineering recommendations, not measured guarantees about current model performance.

- **Problem, result and scope.** GitHub, [Best practices for using GitHub Copilot to work on tasks](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results#making-sure-your-issues-are-well-scoped), “Making sure your issues are well-scoped”: recommends a problem description, acceptance criteria and file directions; notes that the agent may discover relevant code without exact paths. Applies specifically to Copilot cloud-agent guidance. We use the general practice of describing observable success without inventing a required edit sequence; this guide introduces no cloud-agent setup or product controls.
- **Clear request and validation.** GitHub, [Prompt engineering for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-engineering), “Avoid ambiguity” and “Review Copilot's output”: identify the target, state requirements directly, and assess/test AI output before relying on it. The wording of a request is guidance, not evidence that the requested result happened.
- **Evidence and instruction limits.** Anthropic, [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), “Deterministic and non-deterministic instructions” and “Give Claude a check to run”: distinguishes model-read instructions from runtime enforcement and recommends inspectable check results. Product-specific enforcement options are outside this guide. A written constraint can be missed; do not equate it with an enforced permission boundary.

## Teaching design and limits

Our proposed outcome checklist is target/purpose, observable behavior, constraints and evidence. It is a small engineering aid synthesized from the guidance above, not a vendor-required format or a validated formula.

The name-display comparison is constructed. The saved names, proposed greetings and unchanged stored-name condition illustrate what could be checked; no application, agent run or passing test is claimed. Maya Chen and Maya are two examples, not an exhaustive name specification. Empty names remain a decision to clarify if the application permits them; do not invent a fallback from these examples.

Read-only prerequisite context: accepted Tools and the Agent Loop guides at `315d58a20dae9ca9dc6e1c8b87c578bf594e4ad8`, especially 01.29 (plans are provisional), 01.30 (checks support stopping) and 01.31 (instructions do not grant permissions). This guide applies those ideas to defining success before work. Formal work orders and acceptance systems remain in the Workshop; prompt construction, examples and practical verification have following guides.
