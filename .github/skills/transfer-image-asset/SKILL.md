---
name: transfer-image-asset
description: Transfer an original generated or uploaded image from ChatGPT into the repository without changing its bytes. Use when an illustration or visual reference must be committed and the Git workspace cannot access the original file.
---

# Transfer an original image

GitHub owns the durable asset. Google Drive is only a temporary, private byte bridge when ChatGPT's original file is not accessible to the Git workspace. Do not build a new API, server or transfer framework. If the binary connector rejects a large payload, preserve the original and report the boundary. Never silently resize or re-encode it; a deliberately approved publication export is a distinct source with its own checkpoint and hash, not a successful original-byte transfer. If the original is already accessible in the working Git checkout, commit it directly and perform the same verification.

For finished pages, run the fixed-canvas export in the README before staging. Transfer the reviewed export byte-for-byte and use its own Git blob SHA for verification. Keep the generated original under the guide’s `source/` directory when its bytes differ. Transfer that source separately with its own hash.

1. **Identify the original and destination.** Locate the actual generated or uploaded file (not a screenshot, preview or reconstructed image). Confirm its extension, byte length, exact repository path and current work-order branch. For a guide, place a finished image beside `README.md` and a component used to build it in `source/`. Include the stable guide ID in the filename. Use `design/references/` for explicitly approved references. Preserve the original bytes; do not convert or re-encode the image. Record its expected Git blob SHA with `git hash-object --no-filters <original-file>` or, in Python:

   ```python
   from pathlib import Path
   import hashlib
   data = Path(original_path).read_bytes()
   expected = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
   ```

   Before staging, checkpoint the source file reference, exact byte length, expected Git blob SHA, destination path and branch in the existing PR/work-order handoff. Update that handoff with the staging file ID/URL as soon as staging succeeds. On resumption, read the checkpoint and verify the existing staged bytes and current branch before continuing; do not regenerate or upload a duplicate. If the original hash was not captured, disclose that limitation rather than treating a staged-file hash as proof of original integrity.

2. **Stage privately in Drive.** If needed, use the connected Drive mount: confirm `/Google Drive` is a writable external Drive mount with Files list, then upload the original with Files manage_library (`operation: "upload"`, exact `source_file_ref.file_id` for an exported file or verified `container_path`, and a unique `destination_path` under a private writable Drive folder). Keep the returned path/ID; locate that exact new file through Drive search or metadata and retain its verified file URL in the checkpoint before bridging. Do not share it publicly. Never overwrite or use an unrelated Drive file.
3. **Bridge raw bytes to GitHub.** Use the connected Google Drive and GitHub tools in the same tool-execution call. Fetch the temporary file with raw download and inline base64 enabled. Pass the complete returned base64 directly to GitHub's binary blob creation action; never print, manually copy, truncate or re-encode the payload. The GitHub text-file creation/update actions are not binary upload actions. Example (discover current tool contracts first):

   ```js
   const {result: file} = await tools.mcp__Google_Drive__fetch({
     url: driveUrl, download_raw_file: true, include_base64: true
   });
   if (!file.b64_string || file.file_size_bytes !== expectedSize)
     throw Error("Original bytes unavailable or size mismatch");
   const {result: blob} = await tools.mcp__GitHub__create_blob({
     repository_full_name: repo, content: file.b64_string, encoding: "base64"
   });
   if (blob.sha !== expectedGitBlobSha) throw Error("Image hash mismatch");
   text(blob.sha);
   ```

4. **Commit the verified blob.** On the existing work-order branch, add the blob SHA at the intended path as a regular file (`100644`, type `blob`) using GitHub's create-tree, create-commit and update-ref actions. Base the tree on the current branch's existing tree, make the current head the parent, and advance the branch without force, checking the expected head. Preserve unrelated files. Reuse the existing PR. If the branch moves, re-read it before retrying; do not overwrite concurrent work.
5. **Verify after committing.** Read the exact destination path at the new commit (GitHub fetch_file, base64 if needed) and compare its blob SHA to the original expected SHA. Confirm the filename/format and relevant guide link, inspect the actual rendered illustration against the [visual standard](../../../docs/visual-guide.md#production-and-visual-acceptance), and run applicable repository checks. A byte match proves transfer integrity, not visual or technical acceptance.
6. **Clean up and hand off.** Only after the committed path and original hash match, move the exact temporary Drive file created for this transfer to Trash with its verified URL. Confirm cleanup; never trash the source or unrelated files. Record the repository path, commit, matching hash and cleanup status in the existing PR/work-order handoff. If access, raw-byte retrieval, hash verification or cleanup fails, report the specific blocker. Preserve the original and any unverified staging copy; do not substitute a new image or claim success.

**Proven route:** PR #42 used temporary Google Drive copies to preserve the exact bytes of the three approved visual oracles and the Blob Storage candidate. Commit `3f85e2cda493c35665a1707d5e44a0a42931df1e` contains those assets; Drive is not a runtime dependency. The connector-level recipe above is reconstructed from the successful route and current tool contracts. PR #44 records a successful fresh-run original-byte transfer; editorial and visual acceptance remain separate.
