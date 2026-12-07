#!/usr/bin/env python3
"""Make an offline visual review board from exact Git revisions (not a verdict)."""

import argparse
import base64
import html
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
IMAGE_MIME = {
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif",
}
ORACLES = (
    ("Master visual identity", "design/references/reasoning-effort-slide.webp"),
    ("Technical composition", "design/references/parquet-slide.png"),
    ("Scenic composition", "design/references/data-lake-slide.webp"),
)


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def commit(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def image_name(blob, path):
    return f"{blob}-{PurePosixPath(path).name}"


def card(label, ref, path, image_dir=None):
    spec = f"{ref}:{path}"
    mime = IMAGE_MIME.get(PurePosixPath(path).suffix.lower())
    if mime is None:
        raise ValueError(f"Unsupported image format: {path}")
    blob = git("rev-parse", "--verify", spec).decode().strip()
    raw = git("show", spec)
    data = base64.b64encode(raw).decode("ascii")
    if image_dir is not None:
        # Export original bytes for reviewers whose image tools cannot open HTML.
        (image_dir / image_name(blob, path)).write_bytes(raw)
    return (
        f'<figure><figcaption><strong>{html.escape(label)}</strong>'
        f'<small>{html.escape(path)}<br>Commit {ref}<br>Blob {blob}</small></figcaption>'
        f'<img src="data:{mime};base64,{data}" alt="{html.escape(label)}"></figure>'
    )


def handoff(candidate, oracles, asset, guide, work_order, board, image_dir):
    rows = []
    for label, ref, path in [("Candidate", candidate, asset), *(
        (label, oracles, path) for label, path in ORACLES
    )]:
        blob = git("rev-parse", "--verify", f"{ref}:{path}").decode().strip()
        image = image_dir / image_name(blob, path)
        rows.append(f"| {label} | `{ref}` | `{path}` | `{blob}` | [{image.name}]({image_dir.name}/{image.name}) |")
    return (
        "# Independent illustrated-guide review\n\n"
        f"Work order: {work_order}\n\n"
        f"Candidate commit: `{candidate}`\n\nGuide: `{guide}`\n\n"
        f"Approved oracle commit: `{oracles}`\n\n"
        f"Comparison board: [{board.name}]({board.name})\n\n"
        "| Image | Commit | Repository path | Blob | Local original |\n"
        "| --- | --- | --- | --- | --- |\n" + "\n".join(rows) + "\n\n"
        "Use the repository's `.github/skills/review-publication/SKILL.md`. "
        "Reconstruct the requirements from the work order, candidate guide, topic, "
        "adjacent guides, research and editorial/visual standards at the candidate commit. "
        "Do not read the author's conversation, rationale or self-review verdict.\n\n"
        "First open all four local originals with your image-viewing tool (or inspect "
        "the board in an image-capable browser). Identify the files you actually saw "
        "and demonstrate image access by describing a visible feature of the candidate "
        "and master oracle. If any image cannot be inspected, return VISUAL BLOCKED "
        "with the missing capability; do not infer visual acceptance from alt text, "
        "a file listing, hashes, a screenshot's existence or a text-only review.\n\n"
        "Review teaching accuracy, clarity, reading-size legibility and visual identity "
        "against the approved originals. Return separate visual and technical/editorial "
        "findings, exact locations, learner impact and smallest corrections. "
        "State the exact candidate and oracle revisions, images inspected, checks run, "
        "unresolved questions and disposition: ACCEPT, REVISE or BLOCKED. "
        "Report to the caller for recording in the same guide PR/work order; "
        "do not merge or create a review issue.\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, help="Candidate commit or ref")
    parser.add_argument("--asset", required=True, help="Repository-relative candidate artwork path")
    parser.add_argument("--oracles", required=True, help="Approved oracle commit/ref (normally origin/main)")
    parser.add_argument("--out", required=True, type=Path, help="HTML output outside the repository")
    parser.add_argument("--handoff", action="store_true", help="Also export a neutral review request and original images beside the board")
    parser.add_argument("--guide", help="Repository-relative canonical guide path (required with --handoff)")
    parser.add_argument("--work-order", help="Guide work-order URL (required with --handoff)")
    args = parser.parse_args()
    asset = PurePosixPath(args.asset)
    if asset.is_absolute() or ".." in asset.parts or not asset.parts:
        parser.error("--asset must be a repository-relative artwork path without traversal")
    if args.out.resolve().is_relative_to(ROOT):
        parser.error("--out must be outside the checkout")
    if args.handoff and not (args.guide and args.work_order):
        parser.error("--handoff requires --guide and --work-order")
    if args.handoff and args.out.suffix.lower() not in (".html", ".htm"):
        parser.error("--handoff requires an HTML --out path")
    try:
        candidate, oracles = commit(args.candidate), commit(args.oracles)
        image_dir = args.out.with_name(args.out.stem + "-images") if args.handoff else None
        if args.handoff:
            guide = PurePosixPath(args.guide)
            if guide.is_absolute() or ".." in guide.parts or guide.suffix != ".md":
                raise ValueError("--guide must be a repository-relative Markdown path without traversal")
            git("show", f"{candidate}:{guide}")  # Reject a stale or missing guide path.
            image_dir.mkdir()
        cards = [card("Candidate — not accepted", candidate, str(asset), image_dir)]
        cards += [card(label, oracles, path, image_dir) for label, path in ORACLES]
        args.out.write_text(
            '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" '
            'content="width=device-width, initial-scale=1"><title>Visual review</title>'
            '<style>body{font:16px system-ui,sans-serif;margin:24px;color:#20252a;background:#f4f4f4}'
            'h1{font-size:24px;margin:0 0 6px}p{margin:0 0 18px}'
            'main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}'
            'figure{margin:0;padding:12px;background:white;border:1px solid #ccc}'
            'figcaption{margin-bottom:10px}small{display:block;overflow-wrap:anywhere;color:#444}'
            'img{display:block;width:100%;height:auto}'
            '@media(max-width:700px){main{grid-template-columns:1fr}}</style>'
            '<h1>Visual acceptance evidence</h1>'
            '<p>Compare the candidate with the approved originals. Inspect originals at reading size; '
            'this board is not approval or a pixel-similarity test.</p><main>'
            + "".join(cards) + "</main></html>", encoding="utf-8"
        )
        if args.handoff:
            request = args.out.with_suffix(".md")
            request.write_text(handoff(candidate, oracles, str(asset), str(guide),
                                       args.work_order, args.out, image_dir), encoding="utf-8")
            print(f"Review request: {request}; original images: {image_dir}")
    except (subprocess.CalledProcessError, ValueError, OSError) as exc:
        parser.exit(1, f"Visual review board not produced: {exc}\n")
    print(f"Review board: {args.out} (candidate {candidate}, oracles {oracles})")


if __name__ == "__main__":
    main()
