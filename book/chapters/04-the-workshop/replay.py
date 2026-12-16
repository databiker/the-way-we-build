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


def verified(expected, read, quote):
    # A demonstration for fixed, trusted local files. One read per attempt.
    return (read is not None and read.status == 0 and read.path == expected.resolve()
            and bool(read.line) and read.line == quote)


def main():
    print("head -n 1 README.md")
    title = TARGET.read_text(encoding="utf-8").splitlines()[0]
    reads = []
    for fixed in (False, True):
        if fixed:
            print("\nhead -n 1 <absolute path to the root README.md>")
        for directory in (ROOT, CHAPTER):
            read = read_first(directory, TARGET if fixed else "README.md")
            reads.append(read)
            print(f"  from {directory.relative_to(ROOT)} (exit {read.status})")
            print(f"    {read.path.relative_to(ROOT)} -> {read.line}")
    if any(r.status for r in reads) or reads[0].line == reads[1].line:
        raise RuntimeError("The two original headings must be available and distinct")

    print("\nRequired evidence: a successful read of the root README and an exact quote")
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        missing = read_first(folder, "README.md")
        (folder / "README.md").write_text(title + "\n", encoding="utf-8")
        same_title = read_first(folder, "README.md")
        if not missing.status or same_title.status or same_title.line != title:
            raise RuntimeError("The missing-file and duplicate-title controls failed")
        cases = [
            ("root, exact quote", reads[0], title, True),
            ("chapter, exact quote", reads[1], reads[1].line, False),
            ("absolute path from root", reads[2], title, True),
            ("absolute path from chapter", reads[3], title, True),
            ("right file, wrong quote", reads[0], reads[1].line, False),
            ("different file, same title", same_title, title, False),
            ("failed read, correct title", missing, title, False),
            ("no read, correct title", None, title, False),
        ]
        for label, read, quote, expected in cases:
            result = verified(TARGET, read, quote)
            if result != expected:
                raise RuntimeError(f"Unexpected verdict for {label}")
            print(f"  {label} -> {'verified' if result else 'unverified'}")


if __name__ == "__main__":
    main()
