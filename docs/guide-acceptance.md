# Recorded guide acceptance

The production agent creates an Illustrated draft. A different fresh, image-capable reviewer inspects it, with an unaided first look before receiving the guide's context. The controller records the review in the existing guide PR and verifies the current content before marking the item ready. Research, artwork, writing and transfer remain production procedures; this check adds no agent role.

## Acceptance record

After actual independent acceptance, a maintainer posts one JSON object in a fenced `guide-acceptance` block in the guide PR's Conversation comments. Use the following fields; replace the example revisions with full 40-character Git SHAs and the paths with the actual candidate paths:

```json
{
  "schema": 1,
  "guide": "book/01-the-worker/01-models-and-reasoning/06-why-can-a-model-sound-right-and-still-be-wrong/README.md",
  "candidate": "<exact published content commit>",
  "oracles": "<approved original reference commit>",
  "artwork": "book/01-the-worker/01-models-and-reasoning/06-why-can-a-model-sound-right-and-still-be-wrong/01.16-sound-right-still-wrong.png",
  "artwork_blob": "<original artwork blob SHA>",
  "producer": "<production agent identity>",
  "reviewer": "<different fresh review agent identity>",
  "disposition": "ACCEPT",
  "unresolved_findings": [],
  "first_look": "<reviewer's unaided reading, recorded before context was supplied>",
  "evidence": "<actual images and sources inspected, checks and candidate-specific findings>"
}
```

Keep the existing detailed review discussion; this block is its checkable summary, not another content inventory. For `REVISE` or `BLOCKED`, record that disposition and the remaining findings using the same guide and candidate. The latest trusted comment for each guide wins, ordered by the comment's last update time and ID. A later rejection supersedes earlier acceptance; do not delete a rejection to obtain a pass. PR-body summaries link to the comment, rather than carrying another machine record. An edited PR's overall update timestamp cannot reliably identify when its body evidence changed.

The checker accepts records only from comments whose GitHub author association is OWNER, MEMBER or COLLABORATOR. This trusts maintainers to report actual independent review honestly. Distinct agent names, text describing image inspection and matching hashes cannot prove independent execution or visual quality. Keep the review trace available and retain human merge review.

## What the check establishes

Only changed guide folders whose final status is `Reviewed` require acceptance. Changes are measured from the base/head merge base to the exact PR head, so changes made only on an advancing main branch do not require receipts from an unrelated PR. The receipt's candidate must be an Illustrated draft or Reviewed guide. Its complete folder must match the current guide folder: prose, research, original artwork, source files, file names and modes. Only the single canonical `**Status:**` line is normalized, allowing the accepted Illustrated draft to become Reviewed. Changed words, images, sources, additions and deletions invalidate that acceptance. Another commit with identical guide content is supported because publication can change commit metadata.

The accepted artwork must be a regular image file in that folder, embedded inline by the guide, and match the recorded blob in both revisions. The three original oracle files must exist at the exact recorded oracle revision. These checks bind evidence to committed files; they do not re-evaluate image quality or establish external-source correctness. Changes to shared standards or dependencies still need the existing alignment review.

Run against a published guide PR:

```sh
GITHUB_REPOSITORY=databiker/the-way-we-build python3 scripts/check_acceptance.py \
  --base <base-commit> --head <current-pr-head> --github-pr <pr-number>
```

Provide the read-only GitHub token through the environment. Full candidate and base history must be available locally. The API path verifies that the checked head is still current, reads every comments page, and fails closed on missing, stale, malformed or rejected evidence and API errors. Documentation-only changes and guides still in draft do not require receipts.

For a local replay, `--receipts /path/to/receipts.json` accepts an explicit JSON array ordered oldest to newest. This mode does not authenticate the recorder. Use only a trusted checkpoint's evidence, and reconcile the real PR state before recording readiness.

The Actions acceptance job runs for pull requests, using validation tooling from the workflow revision and a separate checkout of the exact PR head. After adding or revising a receipt without a code change, rerun the PR's acceptance job to refresh that PR-head check. Dispatching the validation workflow with the guide PR number provides standalone diagnostic validation; it does not satisfy a required PR check, even if dispatched on the guide's head branch. Dispatch compares the current PR head with `origin/main`, the repository's contribution base, using their merge base for change discovery. No schedule, write token or privileged PR event is used. The job must be made a required repository check separately if merge protection is desired; defining a workflow is not branch protection.

## Interruption and resume

Before a controller stops, commit the candidate and record its branch/PR, candidate/tree/artwork hashes, original references, review disposition, next action and completed/pending checks in the existing batch PR. Keep any needed receipt JSON in that durable comment. Do not make scratch paths the only copy of evidence.

A fresh controller reconstructs from that checkpoint and current GitHub state, fetches the exact commits into a new checkout and reruns acceptance for the existing artifact. It must not recreate the PR, regenerate artwork or restart accepted production. If the candidate moved, return to review; if a tool or image is unavailable, record the named blocker. An actual recovery test must stop the old worker and resume in a new session/agent using only the durable handoff. Reading a checkpoint while the same worker continues is not that test.
