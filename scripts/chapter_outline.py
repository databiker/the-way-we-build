"""Print one chapter's seed lessons from the headerless inventory."""

import argparse
import csv
from pathlib import Path

INVENTORY = Path(__file__).resolve().parents[1] / "lessons.tsv"
FIELDS = ("Teaching point", "Definition", "Story example", "Practical check", "Takeaway")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", type=int, help="chapter number, such as 1 or 03")
    chapter = parser.parse_args().chapter
    found = False
    with INVENTORY.open(encoding="utf-8", newline="") as source:
        for line, row in enumerate(csv.reader(source, delimiter="\t"), start=1):
            if len(row) != 7 or not row[0].isascii() or not row[0].isdigit():
                parser.exit(1, f"Invalid lesson record at {INVENTORY.name}:{line}.\n")
            number, title, *details = row
            if int(number) == chapter:
                if found:
                    print()
                print(f"## {number} · {title}")
                for field, value in zip(FIELDS, details):
                    print(f"{field}: {value}")
                found = True
    if not found:
        parser.exit(1, f"No lessons found for chapter {chapter}.\n")


if __name__ == "__main__":
    main()
