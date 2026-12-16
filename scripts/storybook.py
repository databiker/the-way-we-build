"""Build the verified book for Pages, or an explicitly marked local preview."""

import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re

import markdown
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "book/chapters/01-a-machine-that-predicts"
CONTEXT = ROOT / "book/chapters/02-what-the-machine-sees"
ACTION = ROOT / "book/chapters/03-a-machine-that-can-act"
WORKBENCH = ROOT / "book/chapters/04-the-workshop"
CHANGE = ROOT / "book/chapters/05-change-one-thing"
CHAPTERS = (CHAPTER, CONTEXT, ACTION, WORKBENCH, CHANGE)
DIAGRAMS = {
    CHANGE: ("reading-stand", "write-gates", "three-decisions"),
    CHAPTER: ("generation", "probability", "system"),
    CONTEXT: ("two-calls", "missing-middle", "timing"),
    ACTION: ("file-request", "agent-loop", "next-move"),
    WORKBENCH: ("workshop-trip", "two-folders", "quote-check"),
}
SPREAD_ICONS = {
    CHANGE: "objects/model",
    CHAPTER: "characters/robot",
    CONTEXT: "objects/cabinet",
    ACTION: "objects/apron",
    WORKBENCH: "characters/operator-inspecting",
}
REPO = "https://github.com/databiker/the-way-we-build"
WORKSHOP = ROOT / "design/places/workshop.png"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def opening_id(number):
    return "lesson" if number == 1 else f"lesson-{number}"


def verify_publication(chapter):
    """Check the final review evidence and the exact inputs the reviewers saw."""
    receipt = json.loads((chapter / "acceptance.json").read_text(encoding="utf-8"))
    if receipt.get("schema") != 1 or receipt.get("disposition") != "ACCEPT":
        raise ValueError("Publication is not accepted")
    expected = dict(
        technical="ACCEPT",
        editorial="ACCEPT",
        visual="ACCEPT",
        reader_passed=4,
        reader_total=4,
    )
    if receipt.get("checks") != expected:
        raise ValueError("Publication acceptance checks incomplete")

    artifacts = {chapter / "README.md", WORKSHOP}
    artifacts.update(chapter / f"{name}.png" for name in DIAGRAMS[chapter])
    if chapter != CHAPTER:
        artifacts.update(chapter / f"{name}.svg" for name in DIAGRAMS[chapter])
        artifacts.update((chapter / "scenes").glob("*.png"))
        artifacts.update((chapter / "page-design.json", chapter / "replay.py"))
    if chapter in (ACTION, WORKBENCH, CHANGE):
        artifacts.add(chapter / "results.txt")
    if set(receipt.get("artifacts", {})) != {
        p.relative_to(ROOT).as_posix() for p in artifacts
    }:
        raise ValueError("Publication acceptance artifact set differs")

    reviews = (
        "technical",
        "editorial",
        "visual",
        "reader-first",
        "reader-application",
        "grader",
    )
    if chapter == CHAPTER:
        required = {
            (chapter / "reviews/round-3" / f"{role}.{suffix}").relative_to(ROOT).as_posix()
            for role in reviews
            for suffix in ("json", "prompt.txt", "response.txt")
        }
        for review in ("system-diagram.md", "token-diagrams.md"):
            required.add((chapter / "reviews" / review).relative_to(ROOT).as_posix())
    else:
        required = {
            (chapter / "reviews" / name).relative_to(ROOT).as_posix()
            for name in ("text.md", "artwork.md", "reader.md")
        }
    evidence = receipt.get("evidence", {})
    if set(evidence) != required:
        raise ValueError("Publication acceptance evidence missing")
    for name, expected_hash in (receipt["artifacts"] | evidence).items():
        path = (ROOT / name).resolve()
        if (
            ROOT not in path.parents
            or not path.is_file()
            or digest(path) != expected_hash
        ):
            raise ValueError(f"Stale publication acceptance: {name}")


def export(source, target, size, quality, *, trim=False):
    target.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(source) as image:
        if trim and image.mode == "RGBA":
            image = image.crop(image.getbbox())
        width, height = size
        image.thumbnail((width, image.height if height is None else height))
        image.save(target, "WEBP", quality=quality)
        return image.size


def decorate_reading_pages(article, chapter, out):
    """One page per heading, with the art and takeaway chosen for that page."""
    meta = json.loads((chapter / "page-design.json").read_text(encoding="utf-8"))
    if digest(chapter / "README.md") != meta.get("source_sha256"):
        raise ValueError("Page takeaways require review against the current chapter")
    pages = meta["pages"]
    parts = re.split(r'(<h[123] id="([^"]+)">.*?</h[123]>)', article, flags=re.S)
    ids = parts[2::3]
    if not ids or len(ids) != len(set(ids)) or set(ids) != set(pages):
        raise ValueError("Each reading page needs exactly one design entry")

    owl = "art/reading/characters/owl-speaking.webp"
    owl_width, owl_height = export(
        ROOT / "design/characters/owl-speaking.png", out / owl, (1440, 800), 94, trim=True
    )
    scene_dir = "art/reading/scenes" if chapter == CHAPTER else f"art/reading/{chapter.name}"
    seen = set()
    result = [parts[0]]
    for i in range(1, len(parts), 3):
        heading, key, body = parts[i : i + 3]
        item = pages[key]
        scene = item.get("illustration", "")
        alt = item.get("alt", "").strip()
        takeaway = item["takeaway"].strip()
        if not takeaway or len(takeaway) > 250:
            raise ValueError("Invalid page takeaway: " + key)
        if not re.fullmatch(r"scenes/[a-z0-9-]+\.png", scene) or not alt:
            raise ValueError("Invalid page illustration or alt text: " + key)
        path = chapter / scene
        if not path.is_file() or digest(path) != item.get("sha256"):
            raise ValueError("Missing or changed page illustration: " + key)
        if item["sha256"] in seen:
            raise ValueError("Repeated page illustration: " + key)
        seen.add(item["sha256"])
        url = f"{scene_dir}/{path.stem}.webp"
        width, height = export(path, out / url, (1600, 900), 91)
        figure = (
            '<figure class="reading-illustration">'
            f'<img src="{url}" alt="{escape(alt)}" width="{width}" height="{height}" '
            'loading="lazy"></figure>'
        )
        closing = (
            '<aside class="page-takeaway" aria-label="Takeaway from the owl">'
            f'<img class="takeaway-owl" src="{owl}" width="{owl_width}" height="{owl_height}" '
            'alt="" loading="lazy">'
            f'<div class="takeaway-copy"><p>{escape(takeaway)}</p></div></aside>'
        )
        body = re.sub(r"<hr\s*/?>\s*$", "", body)
        result.extend([heading, figure, body, closing])
    return "".join(result)


def chapter_html(chapter, out):
    source = (chapter / "README.md").read_text(encoding="utf-8")
    number, title = source.splitlines()[0].removeprefix("# ").split(" · ", 1)
    source = source.replace("*Why we are writing The Way We Build.*\n\n", "", 1)
    record = chapter / "record.md"
    if not record.is_file():
        raise ValueError("Missing chapter record")
    for name in ("record.md", "replay.py", "results.txt"):
        path = (chapter / name).relative_to(ROOT).as_posix()
        source = source.replace(f"]({name}", f"]({REPO}/blob/main/{path}")
    for i, target in enumerate(CHAPTERS, 1):
        source = source.replace(f"](../{target.name}/README.md)", f"](#{opening_id(i)})")

    def copy_image(match):
        path = (chapter / match[2]).resolve()
        if not path.is_file() or ROOT not in path.parents:
            raise ValueError(f"Invalid chapter illustration: {match[2]}")
        if path == WORKSHOP:
            # The workshop fills the facing page of the chapter spread.
            return ""
        url = f"plates/{path.stem}.webp"
        if path.parent == chapter:
            # Keep the same zoom detail for the labels on tall and short diagrams.
            export(path, out / url, (2400, None), 95)
        else:
            export(path, out / url, (1600, 1600), 93)
        return f"![{match[1]}]({url})"

    source = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", copy_image, source)
    article = markdown.markdown(
        source, extensions=["tables", "fenced_code", "sane_lists", "toc"]
    )
    article = re.sub(
        r"(<p><img [^>]+></p>\s*)<p>(?=<em>)", r'\1<p class="caption">', article
    )
    article = decorate_reading_pages(article, chapter, out)
    # Preserve first-chapter bookmarks and namespace later section headings.
    if chapter != CHAPTER:
        prefix = f"chapter-{int(chapter.name[:2])}-"
        article = re.sub(r'(<h[23] id=")', rf"\g<1>{prefix}", article)
    return number, title, article


def render(out, *, preview=False):
    if not preview:
        for chapter in CHAPTERS:
            verify_publication(chapter)
    if out.exists() and any(out.iterdir()):
        raise ValueError("Choose an empty output directory to avoid publishing stale files")
    out.mkdir(parents=True, exist_ok=True)
    articles, contents = [], []
    for i, chapter in enumerate(CHAPTERS, 1):
        number, title, body = chapter_html(chapter, out)
        opening = opening_id(i)
        spread = "chapter" if i == 1 else f"chapter-{i}"
        label = escape(number) + (" · Preview" if preview else "")
        if i > 1:
            articles.append(
                f'<noscript><span id="{spread}"></span><span id="{opening}"></span></noscript>'
            )
        articles.append(
            f'<article data-number="{label}" data-title="{escape(title)}" '
            f'data-icon="art/{SPREAD_ICONS[chapter]}.webp" '
            f'data-spread="{spread}" data-opening="{opening}">{body}</article>'
        )
        contents.append(
            f'<li><a href="#{spread}"><small>{escape(number)}</small>'
            f'<span>{escape(title)}</span></a></li>'
        )
    for name in ("places/factory", "places/workshop", *SPREAD_ICONS.values()):
        export(
            ROOT / "design" / (name + ".png"),
            out / "art" / (name + ".webp"),
            (1650, 1650),
            92,
        )

    fields = dict(
        title="The Way We Build",
        latest_opening=opening_id(len(CHAPTERS)),
        latest_number=str(len(CHAPTERS)),
        contents="".join(contents),
        article="".join(articles),
        preview=(
            '<p class="endnote">Preview · acceptance unchecked</p>' if preview else ""
        ),
    )
    template = (ROOT / "site/storybook.html").read_text(encoding="utf-8")
    html = re.sub(r"{{(\w+)}}", lambda m: fields[m[1]], template)
    (out / "index.html").write_text(html, encoding="utf-8")
    # Give readers arriving at a retired URL a way back into the book.
    (out / "404.html").write_text(
        (ROOT / "site/404.html").read_text(encoding="utf-8"), encoding="utf-8"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Skip acceptance for a marked local preview",
    )
    args = parser.parse_args()
    render(args.out, preview=args.preview)
