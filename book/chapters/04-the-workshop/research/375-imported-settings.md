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

The reference says the first import wins when two files define the same tool server under `mcp-servers`. The [v1.4.13 compiler](https://github.com/github/gh-aw/blob/v1.4.13/pkg/workflow/compiler_orchestrator_tools.go#L338-L381) replaces each earlier server entry with the later one, then merges tool settings separately.

**Proposed check.** Give two direct imports the same server name with distinct URL paths. Compile in both orders and compare the resulting server URLs. Expect the first path under the documented rule or the last if the replacement survives. Use unique names until verified.
