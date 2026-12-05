"""Read or check the book using its canonical Markdown indexes."""

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")
LESSON = re.compile(r"^### (\d{2}\.\d{2}) · (.+)$", re.M)
NUMBERED = re.compile(r"\d{2}-[a-z0-9-]+")
STATUS = {"Draft outline", "Draft manuscript", "Reviewed"}
BRIEF = re.compile(
    r"### \[([^\]\n]+)\]\((\d{2}-[a-z0-9-]+/manuscript\.md)\)\n\n"
    r"\*\*Purpose:\*\* (\S[^\n]*)\n\n"
    r"\*\*Outcome:\*\* (\S[^\n]*)\n\n"
    r"\*\*Scope and handoff:\*\* (\S[^\n]*)"
)


def read(path):
    return path.read_text(encoding="utf-8")


def heading_body(index, heading):
    match = re.search(rf"^## {re.escape(heading)}[ \t]*$", read(index), re.M)
    if not match:
        raise ValueError(f"{index.relative_to(ROOT)}: missing {heading}")
    return re.split(r"^## ", read(index)[match.end():], maxsplit=1, flags=re.M)[0].strip()


def chapter_indexes():
    return [(ROOT / unquote(urlsplit(m[1]).path)).resolve()
            for m in LINK.finditer(heading_body(ROOT / "README.md", "Read the book"))
            if not urlsplit(m[1]).scheme]


def section_briefs(index):
    body = heading_body(index, "Sections")
    blocks = re.split(r"(?m)(?=^### )", body)
    briefs = []
    for block in blocks:
        if not block.strip():
            continue
        match = BRIEF.fullmatch(block.strip())
        if not match:
            raise ValueError(f"{index.relative_to(ROOT)}: section brief must contain a linked "
                             "title, Purpose, Outcome, and Scope and handoff, in that order")
        briefs.append((match[1], (index.parent / match[2]).resolve()))
    return briefs


def section_files(index):
    return [path for _, path in section_briefs(index)]


def anchors(text):
    seen = {}
    result = set()
    for line in text.splitlines():
        m = re.match(r"^#{1,6} (.+)$", line)
        if not m:
            continue
        heading = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m[1])
        slug = re.sub(r"[^\w\-\s]", "", heading.lower()).replace(" ", "-")
        n = seen.get(slug, 0)
        seen[slug] = n + 1
        result.add(f"{slug}-{n}" if n else slug)
    result.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', text))
    return result


def check():
    errors = []
    ids = {}
    sections = research_files = 0
    try:
        indexes = chapter_indexes()
    except (OSError, ValueError) as exc:
        print(exc)
        return 1
    expected = {p / "README.md" for p in CHAPTERS.iterdir()
                if p.is_dir() and NUMBERED.fullmatch(p.name)}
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
        label = index.relative_to(ROOT)
        overview = read(index)
        if not overview.startswith("# Chapter "):
            errors.append(f"{label}: missing chapter title")
        status = re.search(r"^\*\*Status:\*\* (.+)$", overview, re.M)
        if not status or status[1] not in STATUS:
            errors.append(f"{label}: missing or invalid status")
        if re.findall(r"^## (.+)$", overview, re.M) != ["Overview", "Sections", "Next chapter"]:
            errors.append(f"{label}: chapter headings must match the chapter template in order")
        for field in ("Learner's question", "By the end"):
            if not re.search(rf"^\*\*{re.escape(field)}:\*\* \S.+$", overview, re.M):
                errors.append(f"{label}: missing {field}")
        if not overview.rstrip().endswith("[Book index](../../README.md#read-the-book)"):
            errors.append(f"{label}: missing book index footer")
        if list(index.parent.glob("[0-9][0-9]-*.md")):
            errors.append(f"{label}: legacy flat section files remain")
        try:
            briefs = section_briefs(index)
        except (OSError, ValueError) as exc:
            errors.append(str(exc))
            continue
        listed = [p for _, p in briefs]
        expected_sections = {p / "manuscript.md" for p in index.parent.iterdir()
                             if p.is_dir() and NUMBERED.fullmatch(p.name)}
        if not listed or set(listed) != expected_sections or len(listed) != len(expected_sections):
            errors.append(f"{label}: missing, duplicate or unexpected section links")
        if listed != sorted(listed):
            errors.append(f"{label}: sections are not in folder order")
        for i, (title, section) in enumerate(briefs):
            if section not in expected_sections or not section.is_file():
                errors.append(f"{label}: missing manuscript {section.relative_to(ROOT)}")
                continue
            sections += 1
            section_label = section.relative_to(ROOT)
            body = read(section)
            if body.splitlines()[0:1] != [f"# {title}"]:
                errors.append(f"{section_label}: title must match the chapter section brief")
            status = re.search(r"^\*\*Status:\*\* (.+)$", body, re.M)
            if not status or status[1] not in STATUS:
                errors.append(f"{section_label}: missing or invalid status")
            if re.search(r"^## Research notes\s*$", body, re.M):
                errors.append(f"{section_label}: research belongs in sibling research.md")
            if not LESSON.search(body):
                errors.append(f"{section_label}: missing lesson headings")
            for lesson in LESSON.finditer(body):
                if lesson[1] in ids:
                    errors.append(f"Duplicate lesson {lesson[1]}: {ids[lesson[1]]}, {section_label}")
                ids[lesson[1]] = section_label
            next_link = (f"[Next section](../{listed[i + 1].parent.name}/manuscript.md)"
                         if i + 1 < len(listed) else "[Next chapter](../README.md#next-chapter)")
            if not body.rstrip().endswith(f"[Chapter overview](../README.md) · {next_link}"):
                errors.append(f"{section_label}: navigation footer does not match chapter order")
            research = section.with_name("research.md")
            if research.is_file():
                research_files += 1
                lines = read(research).splitlines()
                if lines[:1] != [f"# Research · {title}"] or not any(line.strip() for line in lines[1:]):
                    errors.append(f"{research.relative_to(ROOT)}: missing title or evidence")
            extra = {p.name for p in section.parent.glob("*.md")} - {"manuscript.md", "research.md"}
            if extra:
                errors.append(f"{section.parent.relative_to(ROOT)}: unexpected Markdown files: "
                              + ", ".join(sorted(extra)))
    for source in ROOT.rglob("*.md"):
        if ".git" in source.parts or "templates" in source.relative_to(ROOT).parts:
            continue
        body = read(source)
        # Ignore examples inside fenced code blocks.
        prose = re.sub(r"^\s*[\x60]{3}.*?^\s*[\x60]{3}[^\n]*", "", body, flags=re.M | re.S)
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
    print(f"OK: {len(indexes)} chapters, {sections} sections, {len(ids)} unique lessons, "
          f"{research_files} research files; section contracts and relative links checked.")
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
