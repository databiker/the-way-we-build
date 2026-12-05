"""Read or check the book using its canonical Markdown indexes."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")
LESSON = re.compile(r"^### (\d{2}\.\d{2}) · (.+)$", re.M)
SECTION = re.compile(r"^\d{2}-[a-z0-9-]+\.md$")
STATUS = {"Draft outline", "Draft manuscript", "Reviewed"}


def read(path):
    return path.read_text(encoding="utf-8")


def listed_files(index, heading):
    text = read(index)
    match = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not match:
        raise ValueError(f"{index.relative_to(ROOT)}: missing {heading}")
    body = re.split(r"^## ", text[match.end():], maxsplit=1, flags=re.M)[0]
    return [(index.parent / unquote(urlsplit(m[1]).path)).resolve()
            for m in LINK.finditer(body) if not urlsplit(m[1]).scheme]


def chapter_indexes():
    return listed_files(ROOT / "README.md", "Read the book")


def section_files(index):
    return listed_files(index, "Sections")


def anchors(text):
    seen = {}
    result = set()
    for line in text.splitlines():
        m = re.match(r"^#{1,6} (.+)$", line)
        if not m:
            continue
        slug = re.sub(r"[^\w\-\s]", "", m[1].lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        result.add(f"{slug}-{n}" if n else slug)
    result.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', text))
    return result


def check():
    errors = []
    ids = {}
    sections = 0
    try:
        indexes = chapter_indexes()
    except (OSError, ValueError) as exc:
        print(exc)
        return 1
    expected = set(CHAPTERS.glob("[0-9][0-9]-*/README.md"))
    if set(indexes) != expected or len(indexes) != len(expected):
        errors.append("Root chapter index has missing, duplicate or unexpected entries")
    if indexes != sorted(indexes):
        errors.append("Root chapter index is not in chapter order")
    if list(CHAPTERS.glob("[0-9][0-9]-*.md")):
        errors.append("Legacy flat chapter files remain")
    for index in indexes:
        if not index.is_file():
            errors.append(f"Missing chapter overview: {index}")
            continue
        overview = read(index)
        for token in ("## Overview", "**Learner's question:**", "**By the end:**", "## Sections", "## Next chapter"):
            if token not in overview:
                errors.append(f"{index.relative_to(ROOT)} missing {token}")
        try:
            listed = section_files(index)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        expected_sections = {p for p in index.parent.glob("*.md") if SECTION.fullmatch(p.name)}
        if not listed or set(listed) != expected_sections or len(listed) != len(expected_sections):
            errors.append(f"{index.relative_to(ROOT)}: missing, duplicate or unexpected section links")
        for section in listed:
            if section not in expected_sections:
                continue
            sections += 1
            body = read(section)
            if not body.startswith("# "):
                errors.append(f"{section.relative_to(ROOT)}: missing title")
            status = re.search(r"^\*\*Status:\*\* (.+)$", body, re.M)
            if not status or status[1] not in STATUS:
                errors.append(f"{section.relative_to(ROOT)}: missing or invalid status")
            if not LESSON.search(body):
                errors.append(f"{section.relative_to(ROOT)}: missing lesson headings")
            for lesson in LESSON.finditer(body):
                if lesson[1] in ids:
                    errors.append(f"Duplicate lesson {lesson[1]}: {ids[lesson[1]]}, {section.relative_to(ROOT)}")
                ids[lesson[1]] = section.relative_to(ROOT)
    for source in ROOT.rglob("*.md"):
        if ".git" in source.parts or "templates" in source.relative_to(ROOT).parts:
            continue
        body = read(source)
        # Ignore examples inside fenced code blocks.
        prose = re.sub(r"^\s*```.*?^\s*```[^\n]*", "", body, flags=re.M | re.S)
        for m in LINK.finditer(prose):
            url = urlsplit(m[1])
            if url.scheme or url.netloc:
                continue
            target = (source.parent / unquote(url.path)).resolve() if url.path else source
            if not target.exists():
                errors.append(f"{source.relative_to(ROOT)}: broken link {m[1]}")
            elif url.fragment and target.is_file() and target.suffix == ".md" and unquote(url.fragment) not in anchors(read(target)):
                errors.append(f"{source.relative_to(ROOT)}: missing anchor {m[1]}")
    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"OK: {len(indexes)} chapters, {sections} sections, {len(ids)} unique lessons; relative links checked.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", nargs="?", type=int)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if sum((args.chapter is not None, args.list, args.check)) != 1:
        parser.error("choose a chapter number, --list or --check")
    if args.check:
        return check()
    indexes = chapter_indexes()
    if args.list:
        for index in indexes:
            print(index.parent.name)
        return 0
    matches = [p for p in indexes if p.parent.name.startswith(f"{args.chapter:02d}-")]
    if len(matches) != 1:
        parser.error(f"expected one chapter for {args.chapter}; found {len(matches)}")
    index = matches[0]
    print(read(index), end="")
    for section in section_files(index):
        print("\n" + read(section), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
