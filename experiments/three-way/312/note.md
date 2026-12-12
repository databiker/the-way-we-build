# Inside an Agentic Workflow

The [GitHub Next factory tour](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows/) introduces issue triage and gives a command for installing a specific release. The plate follows that **v0.45.5** release. The article’s shorter example responds to opened or reopened issues. The linked file runs on weekdays or by manual request.

## Evidence

- [Issue Triage Agent source](https://github.com/github/gh-aw/blob/v0.45.5/.github/workflows/issue-triage-agent.md) — The Markdown settings grant issue read access and expose issue and label tools in lockdown mode. The prose asks for unlabeled, unassigned issues, a classification and an explanation. The prose includes `community`, which is absent from the seven allowed names. The workflow also imports shared instructions. Blob `4118c4a6e100aad06833d5ecee9038df1dcf0578`.
- [Compiled Actions workflow](https://github.com/github/gh-aw/blob/v0.45.5/.github/workflows/issue-triage-agent.lock.yml) — The agent proposes changes. A separate Copilot job screens the output for threats. The safe outputs job depends on a successful screen, downloads the output artifact and has issue write access. Blob `4fab11c6e76b98df9981ab5b198d32557733873e`.
- [Label validator](https://github.com/github/gh-aw/blob/v0.45.5/actions/setup/js/safe_output_validator.cjs) and [label handler](https://github.com/github/gh-aw/blob/v0.45.5/actions/setup/js/add_labels.cjs) — The validator filters by exact membership and rejects a request left with no valid labels. The handler passes validated labels to the GitHub API. Blobs `3294a80169daf7ca00458dc06735768910a312c4` and `455330b70a0246ea2e4395544dc7d37b1e12eb73`.
- [Safe outputs reference](https://github.github.com/gh-aw/reference/safe-outputs/) gives broader context. The implementation above is the basis for this example.

## Reading the plate

Issue #42, the crash and the shortened comment are invented. The example assumes an eligible issue, an existing bug label, a successful screen and successful API requests. Label and comment requests are separate operations shown on one slip. Seven counts permitted label names. Other limits apply to the number of operations. The illustration follows one successful path and omits setup, logging and error handling. The press tests permission. An allowed label can still be a poor fit.

The two reference images were workshop.png and anatomy-of-an-agent.webp. Canvas export was inspected at 1122 × 1402 and matched the generated PNG byte for byte. Git blob `925616fecc2cba155bb0915bfb4dc7a89a2def4b`.

Possible reusable detail — Use this when a reader needs to see a proposed write pass from a read-only agent to code with permission to act. The same clipboard appears at both sides of the screening step.
