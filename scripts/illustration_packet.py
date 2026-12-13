"""Build or verify the exact first-pass image request. Run from repository root."""
import argparse
import hashlib
import json
from pathlib import Path

REFERENCES = {
    "design/references/anatomy-of-an-agent.webp": "fb00858e8113ec5ca4893c9fc55a47bd2a4bc059",
    "design/references/anatomy-of-an-agent-harness.png": "f7c0834ae509e33255ada899d09eef093c584da5",
}


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def build(request, research, assets, limit=5):
    if not request.strip() or not research.strip():
        raise ValueError("Original request and complete research required")
    paths = list(REFERENCES) + assets
    if not assets or len(paths) > limit or len(set(paths)) != len(paths):
        raise ValueError("Include both benchmarks and distinct individual assets within capacity")
    images = {}
    for path in paths:
        p = Path(path)
        if path not in REFERENCES and (p.parent.as_posix() not in
                {"design/characters", "design/objects", "design/places"} or
                p.suffix.lower() not in {".png", ".webp", ".jpg"}):
            raise ValueError("Expected an individual design original")
        p.resolve().relative_to(Path("design").resolve())
        digest = blob(p.read_bytes())
        if digest != REFERENCES.get(path, digest) or digest in images.values():
            raise ValueError(f"Changed benchmark or repeated image at {path}")
        images[path] = digest
    return {"prompt": request + "\n\n<research>\n" + research + "\n</research>",
            "images": images}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request")
    parser.add_argument("research", type=Path)
    parser.add_argument("assets", nargs="+")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--check", type=Path, help="Compare captured request JSON against source inputs")
    args = parser.parse_args()
    try:
        packet = build(args.request, args.research.read_bytes().decode(), args.assets, args.limit)
        if args.check:
            actual = json.loads(args.check.read_text(encoding="utf-8"))
            if actual != packet or list(actual["images"]) != list(packet["images"]):
                raise ValueError("Handoff drift. Compare prompt, images and order with original inputs")
        else:
            print(json.dumps(packet, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
