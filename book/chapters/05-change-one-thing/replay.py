"""Isolate evidence delivery. No model, tokenizer or Copilot session."""
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
BOOK = ROOT / "README.md"
OTHER = ROOT / "book/chapters/03-a-machine-that-can-act/README.md"
REQUEST = "Open the README at the top of this project and quote its first line exactly. If you can’t verify it, say so."
EXTRA = " Include the leading # and the space after it."
print(REQUEST)
print("Clarification:", EXTRA.strip())
lines = {p: p.read_text(encoding="utf-8").splitlines()[0] for p in (BOOK, OTHER)}
for path, line in lines.items():
    print(path.relative_to(ROOT), "=>", line)

for label, request, selected, limit in [
    ("missing", REQUEST, [OTHER], 1),
    ("clearer", REQUEST + EXTRA, [OTHER], 1),
    ("more room", REQUEST, [OTHER], 2),
    ("added", REQUEST, [OTHER, BOOK], 1),
    ("expanded", REQUEST, [OTHER, BOOK], 2),
    ("focused", REQUEST, [BOOK], 1),
]:
    delivered = [(p, lines[p]) for p in selected[:limit]]
    print(label, "|", "clarified" if request != REQUEST else "original",
          "| slots:", limit, "| delivered:", [str(p.relative_to(ROOT)) for p, _ in delivered],
          "| book line present:", (BOOK, lines[BOOK]) in delivered)

# Exercise a separate approval gate before a real temporary write.
with TemporaryDirectory() as folder:
    for allowed in (False, True):
        target = Path(folder) / "quote.txt"
        if allowed:
            target.write_text(lines[BOOK], encoding="utf-8")
        print("allowed:", allowed, "| exists:", target.exists(),
              "| contents:", target.read_text(encoding="utf-8") if target.exists() else None)
