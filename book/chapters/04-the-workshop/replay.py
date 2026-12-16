"""Reproduce the two titles and test a narrow acceptance rule. No model or network."""

from dataclasses import dataclass
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
CHAPTER = ROOT / "book/chapters/03-a-machine-that-can-act"
TARGET = ROOT / "README.md"


@dataclass(frozen=True)
class Read:
    path: Path
    status: int
    line: str


def read_first(directory, name):
    completed = run(
        ["head", "-n", "1", str(name)], cwd=directory, capture_output=True,
        encoding="utf-8", check=False,
    )
    return Read((directory / name).resolve(), completed.returncode,
                completed.stdout.removesuffix("\n"))


def verified(expected, records, cited_id, quote):
    # Look up the cited read in the program’s own record of this run.
    read = records.get(cited_id)
    return (read is not None and read.status == 0 and read.path == expected.resolve()
            and bool(read.line) and read.line == quote)


def main():
    print("head -n 1 README.md")
    title = TARGET.read_text(encoding="utf-8").splitlines()[0]
    reads = {}
    for fixed in (False, True):
        if fixed:
            print("\nhead -n 1 <absolute path to the root README.md>")
        for directory in (ROOT, CHAPTER):
            read = read_first(directory, TARGET if fixed else "README.md")
            number = len(reads) + 1
            reads[number] = read
            print(f"  read {number} from {directory.relative_to(ROOT)} (exit {read.status})")
            print(f"    {read.path.relative_to(ROOT)} -> {read.line}")
    if any(r.status for r in reads.values()) or reads[1].line == reads[2].line:
        raise RuntimeError("The two original headings must be available and distinct")

    print("\nRequired evidence: a successful read of the root README and an exact quote")
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        reads[5] = read_first(folder, "README.md")
        (folder / "README.md").write_text(title + "\n", encoding="utf-8")
        reads[6] = read_first(folder, "README.md")
        if not reads[5].status or reads[6].status or reads[6].line != title:
            raise RuntimeError("The missing-file and duplicate-title controls failed")
        print("  read 5 -> missing temporary README.md")
        print(f"  read 6 -> separate temporary README.md -> {reads[6].line}")
        cases = [
            ("root, exact quote", 1, title, True),
            ("chapter, exact quote", 2, reads[2].line, False),
            ("absolute path from root", 3, title, True),
            ("absolute path from chapter", 4, title, True),
            ("right file, wrong quote", 1, reads[2].line, False),
            ("different file, same title", 6, title, False),
            ("failed read, correct title", 5, title, False),
            ("no such read, correct title", 7, title, False),
        ]
        for label, cited_id, quote, expected in cases:
            result = verified(TARGET, reads, cited_id, quote)
            if result != expected:
                raise RuntimeError(f"Unexpected verdict for {label}")
            print(f"  cite {cited_id}, {label} -> {'verified' if result else 'unverified'}")


if __name__ == "__main__":
    main()
