# How one issue became an illustrated guide

[Issue #295](https://github.com/databiker/the-way-we-build/issues/295) asked what survives a restart and how to decide whether to resume, verify or retry. It proposed comparing a file edit and a confirmation prompt. The [VS Code 1.150 release notes](https://code.visualstudio.com/updates/v1_150#_resume-agent-sessions-after-vs-code-restarts) distinguish active local Copilot harness sessions from those awaiting input under the default update restart behavior.

The [guide README at 9a28125](https://github.com/databiker/the-way-we-build/blob/9a2812561c6e4678bdbc7e65b89f12333834b94d/guides/what-survives-a-vs-code-restart/README.md) adds a concrete CSV exercise. Counting a unique row makes the risk of a duplicate visible even when a tool result is uncertain. This is an editorial choice inferred from the difference between the request and delivered explanation. The robot, work order wording, row 42, icons and miniature README are illustrative reconstructions. The miniature’s “Result and note” is symbolic. No live trial result was reported.

[PR #309](https://github.com/databiker/the-way-we-build/pull/309) linked the issue with “Closes #295” and proposed [one commit](https://github.com/databiker/the-way-we-build/commit/9a2812561c6e4678bdbc7e65b89f12333834b94d) on production/issue-295 containing the PNG and README. The PR was open at inspection. Its author reported checking readability, both states and the example row, comparing all 2,951,456 PNG bytes and matching [Git blob](https://docs.github.com/en/rest/git/blobs) d081e9b96a55dafda33d23ff11370c26f863795a. Those are author reports. The author checked the exercise against documentation and did not run it in a live editor.

The [validation job](https://github.com/databiker/the-way-we-build/actions/runs/48707049676/job/149720750162) passed “Check titles, local links and artwork.” The [site workflow](https://github.com/databiker/the-way-we-build/actions/runs/48707049659) built and saved the site and skipped publishing GitHub Pages. Neither result establishes that a reader understood the illustration.

## Production notes

Inspected and supplied the workshop and Anatomy of an Agent originals only. Exported at 1122 × 1402 and inspected the page at reading size. Git blob b7caf2a023af1e1cc0a5f39255efc9c413307019. Separate reader review pending. The repeated drawing on the desk and in the pull request is a candidate technique. Use this when a reader needs to see how an editorial decision survives into the delivered file.
