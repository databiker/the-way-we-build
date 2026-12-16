# [Which settings take effect when an agentic workflow imports shared configuration?](https://github.com/databiker/the-way-we-build/issues/375)

In GitHub Agentic Workflows, `gh aw compile` [reads the main YAML header](https://github.github.com/gh-aw/reference/compilation-process/#import-resolution) and follows its `imports`, visiting direct imports before nested ones. It combines settings field by field into the `.lock.yml` file GitHub Actions runs. A `{{#runtime-import ...}}` in the Markdown body inserts prompt text.

[GitHub’s merge rules](https://github.github.com/gh-aw/reference/imports/#field-specific-merge-semantics) vary by field.

| Setting | What takes effect |
| --- | --- |
| `runs-on` | The main workflow chooses the runner. Otherwise the first imported value wins. |
| `network.allowed` and tool `allowed` lists | Each list combines local and imported entries, dropping repeats. |
| `permissions` | Imports state requirements. Compilation fails if the main workflow grants too little access. |
| `env` | Main values override imported ones. Duplicate keys across imports cause a compilation error. |
| `safe-outputs` | Explicit local settings win for each output type. Two imports defining the same type can block compilation. |
| `steps` and `post-steps` | Imported steps precede local steps. Imported post-steps follow local post-steps. |

Review the compiled network settings whenever a shared file changes. GitHub’s [v1.4.13 test](https://github.com/github/gh-aw/blob/v1.4.13/pkg/workflow/feature/network/network_test.go#L163-L190) expects an import to add `extra.example.com` to the allowlist even while the main workflow keeps provider-hosted web access disabled.

## Which server URL reached the lock file?

The [v1.4.13 reference](https://github.com/github/gh-aw/blob/v1.4.13/docs/src/content/docs/reference/imports.md#L384-L393) says the first import wins when two files use the same name under `mcp-servers`. The [v1.4.13 compiler](https://github.com/github/gh-aw/blob/v1.4.13/pkg/workflow/compiler_orchestrator_tools.go#L338-L381) overwrites earlier entries with the same name. It merges tool settings separately.

On December 15, 2026, we compiled the same workflow twice, reversing only the two direct imports in its Markdown header. The SHA-256 of our standalone compiler matched the `linux-amd64` digest in [GitHub’s v1.4.13 prerelease](https://github.com/github/gh-aw/releases/tag/v1.4.13).

| Direct imports in order | Only URL for `sample` in `check.lock.yml` |
| --- | --- |
| `shared/red.md`, `shared/blue.md` | `https://example.com/blue` |
| `shared/blue.md`, `shared/red.md` | `https://example.com/red` |

In this example, the last direct import supplied the URL in both lock files. The first compilation warned that the `engine.cooldown` check timed out fetching Copilot release metadata. Both compilations succeeded. No workflow ran or contacted a server.

To repeat the check in a disposable Git repository, put this in `.github/workflows/check.md`.

```markdown
---
on: workflow_dispatch
permissions:
  contents: read
imports:
  - shared/red.md
  - shared/blue.md
network:
  allowed: [example.com]
---
# Import check
Summarize the README.
```

Save this as `.github/workflows/shared/red.md`. Copy it to `blue.md` in the same directory and change the URL path to `/blue`.

```markdown
---
mcp-servers:
  sample:
    type: http
    url: https://example.com/red
    allowed: [read]
---
```

With `HOME` set to a temporary directory, run `gh-aw compile check` from the repository root. Inspect `mcpServers.sample.url` in `.github/workflows/check.lock.yml`. Reverse the two imports, compile again and compare the URLs.
