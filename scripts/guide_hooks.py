"""Illustration lifecycle checks. Run from the repository root."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from contextlib import redirect_stdout

from PIL import Image
from check_guide_canvas import check_canvas, check_composition
from illustration_packet import build, blob, ANATOMY, IDENTITY, matches

DEFAULTS = list(ANATOMY)
SHEET = "design/references/the-world-of-the-way-we-build.png"


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, *names):
    for name in names:
        value = obj.get(name)
        require(isinstance(value, str) and value.strip().lower() not in
                {"", "todo", "pending", "tbd", "n/a"}, f"Missing evidence for {name}")


def read(path):
    require(path.resolve().is_relative_to(Path.cwd()), f"Outside checkout: {path}")
    return path.read_bytes()


def load(path):
    return json.loads(read(path))


def check(stage, folder):
    src = folder / "source"
    job = load(src / "request.json")
    fields(job, "request", "research_question")
    if stage == "research":
        return {key: job[key] for key in ("request", "research_question")}
    research = read(src / "research.md").decode()
    require("https://" in research, "Include primary evidence in research.md")
    actual = load(src / "actual.json")
    expected = build(job["request"], research, [p for p in actual["images"] if p not in ANATOMY])
    require(matches(actual, expected), "Unexpected prompt, artwork change or missing research")
    fields(job, "source_check")
    if stage == "illustrate":
        return expected

    image = folder / (folder.name + ".png")
    original = src / (folder.name + "-original.png")
    if original.exists():
        with Image.open(original, formats=["PNG"]) as source:
            check_composition(source.size)
    with redirect_stdout(sys.stderr):
        check_canvas(image)
    digest = blob(read(image))
    packet = {"image": str(image), "export": digest,
              "original": blob(read(original)) if original.exists() else digest,
              "request": blob(read(src / "request.json")),
              "handoff": blob(read(src / "actual.json"))}
    if stage == "reader":
        return {"image": str(image), "export": digest,
                "question": "In your own words, what’s happening here, and what would you take away from it?"}

    reader = load(src / "reader.json")
    fields(reader, "unaided", "probe", "application", "inferred", "verdict")
    require(reader["export"] == digest, "Reader saw an earlier image")
    refs = job.get("compare", DEFAULTS)
    require(isinstance(refs, list) and len(refs) >= 2, "Compare at least two earlier pages")
    earlier = {}
    for ref in refs:
        p = Path(ref)
        require(p.suffix.lower() in {".png", ".webp", ".jpg"} and
                (p.parent == Path("design/references") or
                 (len(p.parts) == 3 and p.parts[0] == "guides" and p.stem == p.parent.name))
                and ref not in {SHEET, IDENTITY} and p.resolve() == Path.cwd() / ref, "Expected a finished page")
        sha = blob(read(p))
        require(sha not in [digest, packet["original"], *earlier.values()] and
                (ref in ANATOMY or sha not in actual["images"].values()),
                "Only the two Anatomy references may also be generation inputs")
        earlier[ref] = sha
    packet["earlier"] = earlier
    preview = src / "phone.png"
    if stage == "compare":
        with Image.open(image, formats=["PNG"]) as page:
            page.thumbnail((390, page.height), Image.Resampling.LANCZOS)
            # Replace any prior preview without following a destination symlink.
            preview.unlink(missing_ok=True)
            page.save(preview)
    with Image.open(preview, formats=["PNG"]) as phone:
        require(phone.size == (390, 487), "Expected 390 px phone preview")
        phone.verify()
    packet["phone"] = {"path": str(preview), "blob": blob(read(preview))}
    if stage == "compare":
        return packet
    review = load(src / "comparison.json")
    require(review["packet"] == packet, "Comparison is stale. Recheck images and handoff")
    fields(review, "mechanism", "second_look", "readability", "accuracy", "verdict")
    require(set(review["comparisons"]) == set(earlier), "Compare every earlier page")
    for pair in review["comparisons"].values():
        fields(pair, "gain", "loss", "evidence")
    require(reader["verdict"] == review["verdict"] == "pass", "Hold for revision or review")
    body = read(folder / "README.md").decode()
    require(image.name in body and ("https://" in body or "source/research.md" in body),
            "Link the export and sources from the guide")
    return {"ready": str(folder), "export": digest}


def changed(base, head):
    # The stacked experiment already contains two pre-hook illustrations.
    # Ignore only their unchanged historic paths, never a revision to either one.
    baseline = "0f3a964ce121ede57bc0de2504ddb48758ba5715"
    result = subprocess.check_output(["git", "diff", "--no-renames", "--name-only",
                                      "-z", base, head, "--", "guides"])
    folders = set()
    for raw in result.split(b"\0"):
        if not raw:
            continue
        path = Path(raw.decode())
        if "source" in path.parts:
            folder = Path(*path.parts[:path.parts.index("source")])
        else:
            folder = path.parent
        if folder == Path("guides"):
            continue
        if folder.exists() and (path.suffix.lower() == ".png" or
                                (folder / "source/request.json").exists() or
                                path.name in {"request.json", "reader.json", "actual.json", "comparison.json"}):
            folders.add(folder)
    for folder in sorted(folders):
        if folder.as_posix() in {"guides/agent-memory", "guides/anatomy-of-a-tool-call"}:
            if subprocess.run(["git", "diff", "--quiet", baseline, head, "--", str(folder)]).returncode == 0:
                continue
        print(json.dumps(check("pr", folder)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["research", "illustrate", "reader", "compare", "pr", "merge"])
    parser.add_argument("target", help="Guide directory or base revision for merge")
    parser.add_argument("head", nargs="?", default="HEAD")
    args = parser.parse_args()
    try:
        if args.stage == "merge":
            changed(args.target, args.head)
        else:
            print(json.dumps(check(args.stage, Path(args.target)), ensure_ascii=False, indent=2))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
