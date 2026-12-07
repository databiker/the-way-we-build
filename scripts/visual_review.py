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


def card(label, ref, path):
    spec = f"{ref}:{path}"
    mime = IMAGE_MIME.get(PurePosixPath(path).suffix.lower())
    if mime is None:
        raise ValueError(f"Unsupported image format: {path}")
    blob = git("rev-parse", "--verify", spec).decode().strip()
    data = base64.b64encode(git("show", spec)).decode("ascii")
    return (
        f'<figure><figcaption><strong>{html.escape(label)}</strong>'
        f'<small>{html.escape(path)}<br>Commit {ref}<br>Blob {blob}</small></figcaption>'
        f'<img src="data:{mime};base64,{data}" alt="{html.escape(label)}"></figure>'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, help="Candidate commit or ref")
    parser.add_argument("--asset", required=True, help="Repository-relative candidate artwork path")
    parser.add_argument("--oracles", required=True, help="Approved oracle commit/ref (normally origin/main)")
    parser.add_argument("--out", required=True, type=Path, help="HTML output outside the repository")
    args = parser.parse_args()
    asset = PurePosixPath(args.asset)
    if asset.is_absolute() or ".." in asset.parts or asset.parts[:1] != ("book",) or "assets" not in asset.parts:
        parser.error("--asset must be an artwork path under book/.../assets/")
    if args.out.resolve().is_relative_to(ROOT):
        parser.error("--out must be outside the checkout")
    try:
        candidate, oracles = commit(args.candidate), commit(args.oracles)
        cards = [card("Candidate — not accepted", candidate, str(asset))]
        cards += [card(label, oracles, path) for label, path in ORACLES]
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
    except (subprocess.CalledProcessError, ValueError, OSError) as exc:
        parser.exit(1, f"Visual review board not produced: {exc}\n")
    print(f"Review board: {args.out} (candidate {candidate}, oracles {oracles})")


if __name__ == "__main__":
    main()
