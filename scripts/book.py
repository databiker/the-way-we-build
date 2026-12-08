"""Read and validate The Way We Build from its canonical Markdown indexes."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
LINK = re.compile(r"""\[[^\]\n]+\]\(([^)\s]+)(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^)\n]*\)))?[ \t]*\)""")
GUIDE = re.compile(r"^# (.+)$", re.M)
GUIDE_ID = re.compile(r"^\*\*Guide ID:\*\* (\d{2}\.\d{2})$", re.M)
NUMBERED = re.compile(r"\d{2}-[a-z0-9-]+")
PARTS = ["01-the-worker", "02-the-work", "03-the-workshop", "04-the-factory"]
STAGES = ("Draft outline", "Draft manuscript", "Illustrated draft", "Reviewed")
STATUS = set(STAGES)
STATUS_LINE = re.compile(r"^\*\*Status:\*\*[ \t]*(.*)$", re.M)
ARTWORK_STATUS = {"Illustrated draft", "Reviewed"}
IMAGE = re.compile(r"""(?<!\\)!\[[^\]\n]*\]\(([^)\s]+)(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^)\n]*\)))?[ \t]*\)""")
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".gif"}


def read(path):
    return path.read_text(encoding="utf-8")


def heading_body(index, heading):
    match = re.search(rf"^## {re.escape(heading)}[ \t]*$", read(index), re.M)
    if not match:
        raise ValueError(f"{index.relative_to(ROOT)}: missing {heading}")
    return re.split(r"^## ", read(index)[match.end():], maxsplit=1, flags=re.M)[0].strip()


def linked(index, heading):
    return [(index.parent / unquote(urlsplit(m[1]).path)).resolve()
            for line in heading_body(index, heading).splitlines() if re.match(r"^(?:- |\d+\. )\[", line)
            for m in LINK.finditer(line)
            if not urlsplit(m[1]).scheme]


def inventory():
    return [(part, [(topic, [folder / "README.md" for folder in linked(topic, "Guides")])
                    for topic in linked(part, "Topics")])
            for part in linked(ROOT / "README.md", "Read the book")]


def guide_status(guide, body=None):
    states = STATUS_LINE.findall(read(guide) if body is None else body)
    if len(states) != 1 or states[0] not in STATUS:
        raise ValueError(f"{guide.relative_to(ROOT)}: expected one valid status")
    return states[0]


def scope_rows(parts, scope):
    """Resolve an exact indexed topic or part into canonical reading-order rows."""
    matches = []
    for part, topics in parts:
        if part.relative_to(ROOT).as_posix() == scope:
            matches.append([guide for _, guides in topics for guide in guides])
        for topic, guides in topics:
            if topic.relative_to(ROOT).as_posix() == scope:
                matches.append(guides)
    if len(matches) != 1 or not matches[0]:
        raise ValueError(f"expected one nonempty indexed part or topic: {scope}")
    rows = []
    ids = set()
    for guide in matches[0]:
        body = read(guide)
        guide_ids = GUIDE_ID.findall(body)
        titles = GUIDE.findall(body)
        if len(guide_ids) != 1 or len(titles) != 1 or guide_ids[0] in ids:
            raise ValueError(f"{guide.relative_to(ROOT)}: invalid or duplicate guide identity")
        ids.add(guide_ids[0])
        rows.append({
            "guide_id": guide_ids[0],
            "title": titles[0],
            "path": guide.relative_to(ROOT).as_posix(),
            "status": guide_status(guide, body),
        })
    return rows


def next_unfinished(parts):
    """Reading-order candidate only; live work ownership is checked separately."""
    for _, topics in parts:
        for _, guides in topics:
            for guide in guides:
                stage = guide_status(guide)
                if stage != "Reviewed":
                    return guide, stage
    return None


def print_status(parts):
    totals = dict.fromkeys(STAGES, 0)
    print("Part | " + " | ".join(STAGES) + " | Total")
    for part, topics in parts:
        counts = dict.fromkeys(STAGES, 0)
        for _, guides in topics:
            for guide in guides:
                counts[guide_status(guide)] += 1
        for stage in STAGES:
            totals[stage] += counts[stage]
        title = read(part).splitlines()[0].removeprefix("# ")
        print(title + " | " + " | ".join(str(counts[s]) for s in STAGES)
              + " | " + str(sum(counts.values())))
    total = sum(totals.values())
    print("Total | " + " | ".join(str(totals[s]) for s in STAGES) + " | " + str(total))
    print(f"{totals['Reviewed']} of {total} reviewed; {total - totals['Reviewed']} unfinished.")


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


def rendered_prose(body):
    """Exclude common non-rendered Markdown contexts before checking inline images."""
    body = re.sub(r"<!--.*?(?:-->|$)", "", body, flags=re.S)
    lines = []
    fence = None
    for line in body.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*", line):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        if line.startswith(("    ", "\t")):
            continue
        lines.append(line)
    prose = "\n".join(lines)
    return re.sub(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", "", prose, flags=re.S)


def has_local_artwork(guide, body):
    # Presence only: visual, technical and independent review still require people/agents.
    prose = rendered_prose(body)
    for match in IMAGE.finditer(prose):
        url = urlsplit(match[1])
        if url.scheme or url.netloc or not url.path:
            continue
        target = (guide.parent / unquote(url.path)).resolve()
        if (target.is_relative_to(ROOT) and target.suffix.lower() in IMAGE_SUFFIXES
                and target.is_file() and target.stat().st_size > 0):
            return True
    return False


def guide_artwork_errors(guide, body, status):
    """Check what the guide displays and where its rebuild files live."""
    folder = guide.parent
    errors = []
    published = set()
    for match in IMAGE.finditer(rendered_prose(body)):
        url = urlsplit(match[1])
        if url.scheme or url.netloc or not url.path:
            continue
        image = (folder / unquote(url.path)).resolve()
        if image.parent != folder:
            errors.append(f"{guide.relative_to(ROOT)}: embed the finished image from beside README.md: {url.path}")
        elif image.suffix.lower() in IMAGE_SUFFIXES and image.is_file() and image.stat().st_size:
            published.add(image)
        else:
            errors.append(f"{guide.relative_to(ROOT)}: missing, empty or unsupported image: {url.path}")

    if status in ARTWORK_STATUS and not published:
        errors.append(f"{guide.relative_to(ROOT)}: illustrated or reviewed guide must embed its finished image")

    # Supporting captures can be linked for inspection instead of embedded.
    # Only reader-facing image files beside README.md belong at this level.
    reader_images = set()
    for match in LINK.finditer(rendered_prose(body)):
        url = urlsplit(match[1])
        if url.scheme or url.netloc or not url.path:
            continue
        image = (folder / unquote(url.path)).resolve()
        if (image.parent == folder and image.suffix.lower() in IMAGE_SUFFIXES
                and image.is_file() and image.stat().st_size):
            reader_images.add(image)
    allowed = published | reader_images | {guide, folder / "research.md"}
    for entry in folder.iterdir():
        if entry.name == "source" and entry.is_dir():
            continue
        if entry not in allowed:
            errors.append(f"{entry.relative_to(ROOT)}: keep rebuild files in source/ and embed finished images in README.md")
    return errors


def check():
    errors = []
    ids = {}
    topics = 0
    try:
        parts = inventory()
        expected_parts = [BOOK / name / "README.md" for name in PARTS]
        if [p for p, _ in parts] != expected_parts:
            errors.append("Book index must link the four parts once, in story order")
        if {p.name for p in BOOK.iterdir() if p.is_dir()} != set(PARTS):
            errors.append("Unexpected or missing part directories")
        if (ROOT / "chapters").exists():
            errors.append("Legacy chapter/section hierarchy remains")
        for part, entries in parts:
            listed_topics = [t for t, _ in entries]
            expected_topics = {p / "README.md" for p in part.parent.iterdir()
                               if p.is_dir() and NUMBERED.fullmatch(p.name)}
            if (not listed_topics or set(listed_topics) != expected_topics
                    or len(listed_topics) != len(expected_topics)):
                errors.append(f"{part.relative_to(ROOT)}: missing, duplicate or unexpected topic links")
            if [t.parent.name.split("-", 1)[0] for t in listed_topics] != [f"{n:02d}" for n in range(1, len(listed_topics)+1)]:
                errors.append(f"{part.relative_to(ROOT)}: topic directories must be numbered consecutively in index order")
            for topic, guides in entries:
                topics += 1
                children = list(topic.parent.iterdir())
                guide_dirs = {p for p in children if p.is_dir() and NUMBERED.fullmatch(p.name)}
                expected_guides = {p / "README.md" for p in guide_dirs}
                if (not guides or set(guides) != expected_guides
                        or len(guides) != len(expected_guides)):
                    errors.append(f"{topic.relative_to(ROOT)}: missing, duplicate or unexpected guide links")
                for child in children:
                    if child.is_dir() and child not in guide_dirs and child.name != "practice":
                        errors.append(f"{child.relative_to(ROOT)}: unexpected directory in topic")
                    if child.suffix == ".md" and child not in {topic, topic.with_name("research.md")}:
                        errors.append(f"{child.relative_to(ROOT)}: unexpected Markdown file in topic")
                guide_lines = [line for line in heading_body(topic, "Guides").splitlines()
                               if re.match(r"^(?:- |\d+\. )\[", line)]
                expected_lines = []
                for position, guide in enumerate(guides, 1):
                    body = read(guide)
                    label = guide.relative_to(ROOT)
                    headings = GUIDE.findall(body)
                    guide_ids = GUIDE_ID.findall(body)
                    if (len(headings) != 1 or not body.startswith("# ")
                            or len(guide_ids) != 1 or guide not in expected_guides
                            or re.match(r"\d{2}\.\d{2} · ", headings[0])):
                        errors.append(f"{label}: expected one plain title and separate stable guide ID")
                        continue
                    gid, title = guide_ids[0], headings[0]
                    if guide.parent.name.split("-", 1)[0] != f"{position:02d}":
                        errors.append(f"{label}: guide folder must match reading position {position:02d}")
                    expected_lines.append(f"{position}. [{title}]({guide.parent.name}/)")
                    if gid in ids:
                        errors.append(f"Duplicate guide {gid}: {ids[gid]}, {label}")
                    ids[gid] = label
                    try:
                        status = guide_status(guide, body)
                    except ValueError as exc:
                        errors.append(str(exc))
                    else:
                        errors.extend(guide_artwork_errors(guide, body, status))
                    note = guide.with_name("research.md")
                    if not note.is_file() or not read(note).strip():
                        errors.append(f"{label}: missing or empty research.md")
                    if "[Supporting research](research.md)" not in body:
                        errors.append(f"{label}: missing local research link")
                    if "[Topic overview](../README.md)" not in body:
                        errors.append(f"{label}: missing topic return link")
                    if re.search(r"^### \d{2}\.\d{2} · ", body, re.M):
                        errors.append(f"{label}: multiple concept headings; split into individual guides")
                if guide_lines != expected_lines:
                    errors.append(f"{topic.relative_to(ROOT)}: numbered guide links must match titles and folder order")
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
    for source in ROOT.rglob("*.md"):
        if ".git" in source.parts or "templates" in source.relative_to(ROOT).parts:
            continue
        body = read(source)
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
    print(f"OK: {len(parts)} parts, {topics} topics, {len(ids)} unique guides, "
          "reading order, guide folders, research notes and relative links checked.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--list", action="store_true")
    actions.add_argument("--check", action="store_true")
    actions.add_argument("--status", action="store_true", help="Guide progress by part")
    actions.add_argument("--next", action="store_true", help="First unfinished guide in reading order")
    actions.add_argument("--guide", help="Stable guide ID, e.g. 02.09")
    actions.add_argument("--scope", help="Exact indexed part or topic README path; emit ordered JSON")
    args = parser.parse_args()
    if args.check:
        return check()
    try:
        parts = inventory()
        if args.scope is not None:
            print(json.dumps(scope_rows(parts, args.scope), indent=2, ensure_ascii=False))
            return 0
        if args.status:
            print_status(parts)
            return 0
        if args.next:
            # Validate status records first; do not silently select from a corrupt queue.
            for _, topics in parts:
                for _, guides in topics:
                    for guide in guides:
                        guide_status(guide)
            candidate = next_unfinished(parts)
            if candidate is None:
                print("All indexed guides are Reviewed.")
            else:
                guide, stage = candidate
                print(read(guide).splitlines()[0].removeprefix("# "))
                print(f"Guide ID: {GUIDE_ID.search(read(guide))[1]}")
                print(f"Status: {stage}")
                print(f"Path: {guide.relative_to(ROOT)}")
                print("Reading-order candidate; check active issues and PRs before starting.")
            return 0
        if args.list:
            for _, topics in parts:
                for _, guides in topics:
                    for guide in guides:
                        guide_status(guide)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    matches = []
    for part, topics in parts:
        if args.list:
            print(read(part).splitlines()[0])
        for topic, guides in topics:
            if args.list:
                print("  " + read(topic).splitlines()[0].removeprefix("# "))
            for guide in guides:
                if args.list:
                    print("    " + guide.parent.name.split("-", 1)[0] + " · " + read(guide).splitlines()[0].removeprefix("# ")
                          + " (ID " + GUIDE_ID.search(read(guide))[1] + ") [" + guide_status(guide) + "]")
                if args.guide and args.guide in GUIDE_ID.findall(read(guide)):
                    matches.append(guide)
    if args.guide:
        if len(matches) != 1:
            parser.error(f"expected one guide for {args.guide}; found {len(matches)}")
        print(f"Path: {matches[0].relative_to(ROOT)}", file=sys.stderr)
        print(read(matches[0]), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
