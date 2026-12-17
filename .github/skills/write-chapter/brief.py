"""Assemble a read-only writing brief for one Part I chapter."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PART = ROOT / "book/parts/part-1"
VOICE = ROOT / "design/voice"


def read(path):
    return path.read_text(encoding="utf-8").strip()


def section(text, heading):
    marker = "## " + heading
    lines = text.splitlines()
    start = lines.index(marker) + 1
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start:end]).strip()


def build(n, previous):
    ref = {i: read(VOICE / f"chapter-{i}.md") for i in range(1, 6)}
    chapter, = (ROOT / "book/chapters").glob(f"{n:02d}-*")
    purpose = section(read(ROOT / "README.md"), "Why this book exists")
    items = [
        ("Book purpose", purpose.split("\n\n")[0] + "\n\n" + purpose.split("\n\n")[-1]),
        ("Reader", read(ROOT / "book/reader.md")),
        ("Direction", read(PART / "editorial-direction.md")),
        ("Voice", read(VOICE / "README.md")),
    ]
    items.extend((f"Voice reference {i}", text) for i, text in ref.items())
    record = read(chapter / "record.md")
    if n == 1:
        record = section(record, "2. Research") + "\n\n" + section(record, "3. Synthesis").split("Golden rule decision")[0]
    else:
        record = record.split("\n## Review scope")[0].split("\n## Illustrated edition")[0]
    items.append((f"Evidence from {chapter.name}/record.md", record))
    sources = read(chapter / "README.md").partition("### Sources and further reading")[2].strip()
    if sources:
        items.append(("Source leads from the published edition", sources))
    if previous:
        if n == 1:
            raise ValueError("The opening chapter has no predecessor")
        items.append(("Approved preceding draft", read(previous)))
    elif n > 1:
        items.append(("Preceding chapter, reference ending only", ref[n-1].split("\n## ")[-1]))
    if n < 5:
        items.append(("Next chapter opening for continuity", ref[n+1].split("\n## ")[0]))
    items.append((f"Assignment for Chapter {n} only", section(read(PART / "review-findings.md"), f"Chapter {n}")))
    return "\n\n---\n\n".join(f"# {label}\n\n{body}" for label, body in items)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", type=int, choices=range(1, 6))
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    print(build(args.chapter, args.previous))
