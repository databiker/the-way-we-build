"""Build or verify the exact first-pass image request. Run from repository root."""
import argparse
import hashlib
import json
from pathlib import Path

from check_guide_canvas import CANVAS

FORMAT = (f"Compose a full-page 4:5 portrait illustration for a {CANVAS[0]} × {CANVAS[1]} px canvas. "
          "Keep essential text readable at phone width.")

IDENTITY = "design/references/visual-identity.png"
IDENTITY_SHA = "bac12cf54bbd08f2bfb4791d481b7a0a8597d14a"

REVIEW_ONLY = {
    "design/references/anatomy-of-an-agent.webp": "fb00858e8113ec5ca4893c9fc55a47bd2a4bc059",
    "design/references/anatomy-of-an-agent-harness.png": "f7c0834ae509e33255ada899d09eef093c584da5",
}


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def build(request, research, assets, limit=5):
    if not request.strip() or not research.strip():
        raise ValueError("Original request and complete research required")
    if not 1 <= len(assets) < limit <= 5:
        raise ValueError("Reserve one slot for visual identity and choose one to four other assets")
    identity = Path(IDENTITY)
    if identity.resolve() != Path.cwd() / identity or blob(identity.read_bytes()) != IDENTITY_SHA:
        raise ValueError("Missing or changed visual identity reference")
    images = {IDENTITY: IDENTITY_SHA}
    allowed = {"characters", "objects", "places", "backgrounds"}
    sheet = "design/references/the-world-of-the-way-we-build.png"
    for path in assets:
        p = Path(path)
        if (len(p.parts) != 3 or p.parts[0] != "design" or
                (p.parts[1] not in allowed and path != sheet) or
                p.suffix.lower() not in {".png", ".webp", ".jpg", ".jpeg"} or
                p.resolve() != Path.cwd() / path or str(p) != path):
            raise ValueError("Choose design artwork, not finished guides or aliases")
        digest = blob(p.read_bytes())
        if digest in REVIEW_ONLY.values() or digest in images.values():
            raise ValueError(f"Benchmark or repeated image at {path}")
        images[path] = digest
    return {"prompt": request + "\n\n" + FORMAT + "\n\n<research>\n" + research + "\n</research>",
            "images": images}


def matches(actual, packet):
    return actual == packet and list(actual["images"]) == list(packet["images"])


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
            if not matches(actual, packet):
                raise ValueError("Handoff drift. Compare prompt, images and order with original inputs")
        else:
            print(json.dumps(packet, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
