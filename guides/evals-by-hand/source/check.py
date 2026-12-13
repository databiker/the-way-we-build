"""Verify the invented worksheet and apply its decision rule. No model calls."""
import csv
from pathlib import Path
from collections import defaultdict

scores = defaultdict(list)
with Path(__file__).with_name("worked.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        ok = row["expected deadlines"] == row["actual answer"]
        if row["pass or fail"] != ("pass" if ok else "fail"):
            raise ValueError(row)
        scores[row["email"], row["prompt version"]].append(ok)

emails = sorted({e for e, _ in scores})
if not emails:
    raise ValueError("No emails")
holds = []
totals = [0, 0]
for email in emails:
    old, new = [scores[email, v] for v in ("current", "revised")]
    if len(old) != 5 or len(new) != 5:
        raise ValueError("Expected five runs per version per email")
    print(email, sum(old), sum(new))
    totals[0] += sum(old)
    totals[1] += sum(new)
    if all(old) and not all(new):
        holds.append(email)
print("Passes out of", 5 * len(emails), totals)
print("Hold the switch" if holds else "Review remaining risks", holds)
