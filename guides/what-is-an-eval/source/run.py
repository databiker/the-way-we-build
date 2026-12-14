"""Offline demonstration. Two toy calendar functions stand in for AI versions."""
import json
from copy import deepcopy
from pathlib import Path


def old(request, calendar):
    if request.startswith("Move"):
        calendar[0]["day"] = "Wednesday"
    return calendar


def new(request, calendar):
    if request.startswith("Move"):
        # Deliberate regression. The Tuesday meeting is left behind.
        calendar.append(dict(calendar[0], day="Wednesday"))
    elif request.startswith("Rename"):
        calendar[0]["title"] = "Review"
    elif request.startswith("Extend"):
        calendar[0]["minutes"] = 60
    return calendar


def canonical(calendar):
    # Order does not matter, but duplicate entries do.
    return sorted((e["title"], e["day"], e["time"], e["minutes"], sorted(e["guests"]))
                  for e in calendar)


def grade(actual, expected):
    return canonical(actual) == canonical(expected)


def compare(cases):
    report = []
    for case in cases:
        row = {"case": case["id"], "critical": case["critical"]}
        for version in (old, new):
            result = version(case["request"], deepcopy(case["start"]))
            row[version.__name__] = grade(result, case["expected"])
        report.append(row)
    return report


if __name__ == "__main__":
    cases = json.loads(Path(__file__).with_name("cases.json").read_text())
    rows = compare(cases)
    print("case     old   new")
    for row in rows:
        print(f"{row['case']:8}", *("pass " if row[v] else "fail " for v in ("old", "new")))
    for v in ("old", "new"):
        print(v, f"{sum(r[v] for r in rows)}/{len(rows)}")
    blocked = [r["case"] for r in rows if r["critical"] and r["old"] and not r["new"]]
    print("Hold for review: " + ", ".join(blocked) if blocked else "Review other criteria")
