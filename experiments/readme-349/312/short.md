# Inside an agentic workflow

The agent reads the issue and chooses a label. A different job gets permission to change the issue. To see what an agentic workflow can actually do, compare the maintainer’s instructions, the generated jobs and the changes on the issue.

## Follow the example

In [GitHub Next’s factory tour](https://github.github.com/gh-aw/blog/2026-01-13-meet-the-workflows/), opening or reopening an issue starts the example. Follow the article’s source link and you’ll find a different trigger. At v0.45.5, GitHub Actions schedules a scan at 14:00 UTC each weekday. A person can also start it manually. The illustrated queue represents open issues waiting for that scan. There is no separate queue service.

Suppose a trusted maintainer named Lee opens an unassigned issue called “Export crashes” and leaves it unlabeled. This #42 and the short reply are invented. The real [Markdown](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.md?plain=1) enables lockdown and gives Copilot access to issue and label tools with read access to issues. The prose asks it to skip assigned or labeled issues, choose a label and explain its reasoning. A crash suggests a defect. Asking what file type triggered it gives Lee a way to help reproduce the problem. The full comment template also calls for expandable details and a run link.

[GitHub Next explains the compiler](https://githubnext.com/projects/agentic-workflows/). In the [generated YAML](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.lock.yml#L228-L235), the agent runs [Copilot CLI on Ubuntu](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.lock.yml#L645). The [output configuration](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.lock.yml#L351) permits one comment and up to three labels, even though the prose asks for one label per issue. The [safe_outputs job](https://github.com/github/gh-aw/blob/852cb06ad52958b402ed982b69957ffc57ca0619/.github/workflows/issue-triage-agent.lock.yml#L1006-L1054) requires successful detection and has write access to issues. Its seven permitted labels include bug. The prose also suggests community, which the list excludes.

For a real run, open [Actions](https://github.com/github/gh-aw/actions), find Issue Triage Agent and check its revision. Compare the jobs and logs with the label history and comment on the issue. The illustration focuses on the jobs that handle this decision. Activation and conclusion are omitted. A historical run’s logs may have expired.

[Our scheduled guide producer](https://github.com/databiker/the-way-we-build/issues/312) runs in [ChatGPT](https://github.com/databiker/the-way-we-build/issues/310) and opens a [pull request](https://github.com/databiker/the-way-we-build/pull/309). GitHub Actions checks the submitted work separately.

## Production notes for review

Inspected and supplied both originals to generation. Workshop PNG blob 2caa47d90fe9489eea643eecac13297b51af123c and Anatomy WebP blob fb00858e8113ec5ca4893c9fc55a47bd2a4bc059. The article’s v0.45.5 tag resolved to 852cb06ad52958b402ed982b69957ffc57ca0619. Markdown blob 4118c4a6e100aad06833d5ecee9038df1dcf0578 and YAML blob 4fab11c6e76b98df9981ab5b198d32557733873e fetched at that commit.

One whole-page generation, preserved in generated_images/exec-841ecffa-d804-46c1-9213-f2baa30648e1.png. Exported using repo/scripts/export_guide_canvas.py. Visually inspected ash.png at 1122 × 1402. All seven tag names, the ticket, filenames and job names are readable. Brass, enamel, gold flower, green desk and inspection press follow the originals. Side margins are visible. Clock numerals are decorative and malformed, and the hands depict an arbitrary time. Rely on the printed schedule. The pictured comment is abbreviated and the job chain is selective. Link readers to github/gh-aw explicitly because the footer only names a path and tag. Parent will conduct independent reading.

Use this when a reader needs to see how a proposed label and comment pass from a read-only desk to a separate write-enabled press.
