"""Read the canonical chapter files; no separate lesson inventory."""

import argparse
from pathlib import Path

CHAPTERS = Path(__file__).resolve().parents[1] / "chapters"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapter", nargs="?", type=int, help="chapter number, such as 1 or 03")
    parser.add_argument("--list", action="store_true", help="list canonical chapter files")
    args = parser.parse_args()
    if args.list:
        if args.chapter is not None:
            parser.error("choose a chapter or --list")
        for path in sorted(CHAPTERS.glob("[0-9][0-9]-*.md")):
            print(path.name)
        return
    if args.chapter is None:
        parser.error("specify a chapter number or --list")
    matches = sorted(CHAPTERS.glob(f"{args.chapter:02d}-*.md"))
    if len(matches) != 1:
        parser.exit(1, f"Expected one chapter for {args.chapter}; found {len(matches)}.\n")
    print(matches[0].read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
