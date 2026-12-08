#!/usr/bin/env python3
"""Check recorded acceptance for changed Reviewed guides; never judge image quality."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import urllib.request

from book import IMAGE, rendered_prose

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r"[0-9a-f]{40}\Z")
STATUS = re.compile(rb"^\*\*Status:\*\*[ \t]*(Draft outline|Draft manuscript|Illustrated draft|Reviewed)[ \t]*\r?$", re.M)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
ORACLES = ("design/references/reasoning-effort-slide.webp", "design/references/parquet-slide.png", "design/references/data-lake-slide.webp")


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], stderr=subprocess.DEVNULL)


def revision(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def canonical_path(value):
    if not isinstance(value, str) or not value or str(PurePosixPath(value)) != value:
        raise ValueError("expected a canonical repository-relative path")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or "\\" in value:
        raise ValueError("unsafe repository path")
    return path


def files(ref, folder):
    listing = git("ls-tree", "-rz", ref, "--", folder).split(b"\0")
    result = {}
    for entry in filter(None, listing):
        info, raw_path = entry.split(b"\t", 1)
        mode, kind, blob = info.decode().split()
        if kind != "blob" or mode not in {"100644", "100755"}:
            raise ValueError("guide contents must be regular files")
        result[raw_path.decode()] = (mode, blob)
    return result


def snapshot(ref, guide):
    folder = str(PurePosixPath(guide).parent) + "/"
    result = files(ref, folder)
    if guide not in result:
        raise ValueError("candidate guide does not exist")
    body = git("show", f"{ref}:{guide}")
    if len(re.findall(rb"^\*\*Status:\*\*.*$", body, re.M)) != 1 or len(STATUS.findall(body)) != 1:
        raise ValueError("candidate must have exactly one canonical status line")
    result[guide] = (result[guide][0], STATUS.sub(b"**Status:** <review-stage>", body))
    return result


def required_guides(base, head):
    merge_base = git("merge-base", base, head).decode().strip()
    changed = set(filter(None, git("diff", "--no-renames", "--name-only", "-z", merge_base, head, "--", "book/").decode().split("\0")))
    guides = []
    for name in files(head, "book/"):
        if not name.endswith("/README.md"):
            continue
        body = git("show", f"{head}:{name}")
        if b"Reviewed" not in STATUS.findall(body):
            continue
        folder = str(PurePosixPath(name).parent) + "/"
        if any(path.startswith(folder) for path in changed):
            guides.append(name)
    return sorted(guides)


def extract_receipts(texts):
    result = []
    for text in texts:
        text = (text or "").replace("\r\n", "\n").replace("\r", "\n")
        fence, receipt, body = None, False, []
        for line in text.splitlines():
            if fence is None:
                opening = FENCE.match(line)
                if opening:
                    fence = opening[1]
                    receipt = opening[2].strip() == "guide-acceptance"
                    body = []
                continue
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*", line):
                if receipt:
                    record = json.loads("\n".join(body))
                    if not isinstance(record, dict):
                        raise ValueError("acceptance block must contain one JSON object")
                    result.append(record)
                fence, receipt = None, False
            elif receipt:
                body.append(line)
        if receipt:
            raise ValueError("unterminated acceptance block")
    return result


def receipt_guide(record):
    if not isinstance(record, dict):
        raise ValueError("receipt must be a JSON object")
    if type(record.get("schema")) is not int or record["schema"] != 1:
        raise ValueError("unsupported acceptance schema")
    guide = record.get("guide")
    if canonical_path(guide).name != "README.md":
        raise ValueError("receipt guide must name a canonical README.md path")
    return guide


def check_receipt(record, guide, head):
    if receipt_guide(record) != guide:
        raise ValueError("receipt guide path does not match")
    for key in ("producer", "reviewer", "first_look", "evidence"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"missing {key}")
    if record["producer"].strip() == record["reviewer"].strip():
        raise ValueError("producer and reviewer must differ")
    if record.get("disposition") != "ACCEPT" or record.get("unresolved_findings") != []:
        raise ValueError("latest review is not an acceptance with no unresolved findings")
    for key in ("candidate", "oracles", "artwork_blob"):
        if not isinstance(record.get(key), str) or not SHA.fullmatch(record[key]):
            raise ValueError(f"{key} must be an exact full Git SHA")
    candidate = revision(record["candidate"])
    if STATUS.findall(git("show", f"{candidate}:{guide}")) not in ([b"Illustrated draft"], [b"Reviewed"]):
        raise ValueError("accepted candidate must be Illustrated draft or Reviewed")
    oracles = revision(record["oracles"])
    artwork = str(canonical_path(record.get("artwork")))
    folder = str(PurePosixPath(guide).parent) + "/"
    if not artwork.startswith(folder) or PurePosixPath(artwork).suffix.lower() not in {".png", ".webp", ".jpg", ".jpeg", ".svg", ".gif"}:
        raise ValueError("artwork must be an image within this guide folder")
    if snapshot(candidate, guide) != snapshot(head, guide):
        raise ValueError("acceptance is stale: guide contents changed beyond status")
    for ref in (candidate, head):
        if git("rev-parse", "--verify", f"{ref}:{artwork}").decode().strip() != record["artwork_blob"]:
            raise ValueError("artwork blob does not match acceptance")
    body = git("show", f"{head}:{guide}").decode("utf-8")
    # Link target must identify this exact local image, not merely appear in prose.
    relative = str(PurePosixPath(artwork).relative_to(PurePosixPath(guide).parent))
    targets = IMAGE.findall(rendered_prose(body))
    if relative not in targets and "./" + relative not in targets:
        raise ValueError("accepted artwork is not embedded in the guide")
    for path in ORACLES:
        git("cat-file", "-e", f"{oracles}:{path}")


def verify(base, head, records):
    needed = required_guides(base, head)
    latest = {}
    for record in records:
        latest[receipt_guide(record)] = record
    errors = []
    for guide in needed:
        try:
            if guide not in latest:
                raise ValueError("missing acceptance receipt")
            check_receipt(latest[guide], guide, head)
        except (ValueError, TypeError, subprocess.CalledProcessError) as exc:
            errors.append(f"{guide}: {exc}")
    return needed, errors


def api_json(path):
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise ValueError("GITHUB_REPOSITORY must identify owner/repository")
    request = urllib.request.Request(f"https://api.github.com/repos/{repo}/{path}", headers={
        "Accept": "application/vnd.github+json", "Authorization": "Bearer " + os.environ.get("GITHUB_TOKEN", ""),
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "guide-acceptance-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def github_receipts(number, head):
    pr = api_json(f"pulls/{number}")
    if pr["head"]["sha"] != head:
        raise ValueError("PR head moved; rerun the check on its current head")
    # Comments have their own edit timestamps; PR.updated_at is not a body-edit clock.
    # Only trusted maintainers may record independent review on this public repo.
    texts = []
    page = 1
    while True:
        comments = api_json(f"issues/{number}/comments?per_page=100&page={page}")
        texts.extend((c["updated_at"], c["id"], c.get("body", "")) for c in comments
                     if c.get("author_association") in {"OWNER", "MEMBER", "COLLABORATOR"})
        if len(comments) < 100:
            break
        page += 1
    return extract_receipts([text for _, _, text in sorted(texts)])


def main():
    global ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT, help="checkout containing the base and head commits")
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--receipts", type=Path, help="JSON array of receipts, oldest to newest")
    source.add_argument("--github-pr", type=int, help="read receipts from trusted maintainer comments on this PR")
    args = parser.parse_args()
    ROOT = args.repo.resolve()
    try:
        base, head = revision(args.base), revision(args.head)
        needed = required_guides(base, head)
        if not needed:
            print("Acceptance: no changed Reviewed guides; no receipt required.")
            return 0
        if args.receipts:
            records = json.loads(args.receipts.read_text())
            if not isinstance(records, list):
                raise ValueError("--receipts requires a JSON array, oldest to newest")
        elif args.github_pr and args.github_pr > 0:
            records = github_receipts(args.github_pr, head)
        else:
            raise ValueError("changed Reviewed guides require --receipts or --github-pr")
        _, errors = verify(base, head, records)
        if errors:
            raise ValueError("\n".join(errors))
        print(f"Acceptance: {len(needed)} changed Reviewed guide(s) match current recorded acceptance.")
        return 0
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        print(f"Acceptance check failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
