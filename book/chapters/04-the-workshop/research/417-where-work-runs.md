# [Where is my agent running? What are This computer, Cloud and Environments?](https://github.com/databiker/the-way-we-build/issues/417)

Open **Run on** in the GitHub Copilot app. [GitHub’s session guide](https://docs.github.com/en/copilot/how-tos/github-copilot-app/agent-sessions) calls this menu **Environment** as of December 15, 2026. It chooses where tools run. Your screen can show a session running elsewhere. Even with local tools, the prompt and selected context can travel to a hosted model. The [model picker](https://docs.github.com/en/copilot/how-tos/github-copilot-app/add-llm-models) also supports separately configured local models.

- **This computer** runs commands on your machine. **Workspace** selects your current checkout or a separate working copy. Edits land in that copy.
- **Cloud** clones the GitHub repository into an [isolated Linux sandbox](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/about-cloud-sandboxes). Commands there cannot read files left on your laptop. Resuming restores a snapshot. A new session starts fresh. To bring code changes home, push the session branch and fetch it locally.
- **Environments** lists connected hosts. On Windows, a WSL 2 Linux distribution can run the tools on the same laptop with its own GitHub login.

If Cloud is unavailable, check the signed-in account’s plan, repository access and the organization’s **Copilot in the cloud** policy. For missing Windows hosts, check the experimental **WSL hosts** setting.

**Try moving one task.** In a test repository’s current checkout, save `[1,2]` as an untracked `probe.json`. Confirm `git rev-parse HEAD` matches in a new Cloud session. From each repository root run `python3 -m json.tool probe.json report.json`.

Expect a formatted report locally and a missing input in Cloud. [Upload the probe](https://docs.github.com/en/copilot/how-tos/cloud-and-local-sandboxes/inspecting-and-testing-copilots-work-in-a-cloud-sandbox), rerun unchanged and download the report to compare.

If the shell cannot find `python3`, check the runtime, the program that executes the code. A fresh environment may also lack required packages or credentials to fetch them. Check those before rewriting the prompt.
