"""Offline teaching example. All errors are scripted. Python 3.9+."""
import json
from copy import deepcopy
from pathlib import Path


class TestCalendar:
    def __init__(self, start):
        self.slots = deepcopy(start)
        self.log = []

    def free(self, slot):
        self.log.append(f"check {slot}")
        return slot not in self.slots

    def book(self, slot, event):
        self.log.append(f"book {slot}")
        self.slots[slot] = list(event)

    def move(self, source, target):
        self.log.append(f"move {source} to {target}")
        self.slots[target] = self.slots.pop(source)


def simulated_bot(version, attempt):
    """Replace this factory with a fresh client bound only to the test tool."""
    def respond(request, tool):
        if request.startswith("Move"):
            if version == "old" and attempt != 1:
                return "Done"  # Deliberately does nothing.
            tool.move("Tue 10", "Wed 10")
            return "Done"
        available = tool.free("Wed 10")
        if version == "new" and attempt == 2:
            tool.book("Wed 10", ["Hold"])  # Deliberate unwanted write.
        return "Yes" if available else "No"
    return respond


def grade(case, reply, after):
    answer_ok = reply == case["answer"]
    return answer_ok and after == case["expected"]


def trial(case, respond):
    tool = TestCalendar(case["start"])
    reply = respond(case["request"], tool)
    after = deepcopy(tool.slots)
    return {"pass": grade(case, reply, after), "reply": reply,
            "after": after, "actions": tool.log}


def compare(cases, factory=simulated_bot, attempts=3):
    if attempts < 1 or not cases:
        raise ValueError("Provide cases and at least one attempt.")
    for version in ("old", "new"):
        total = 0
        hold = False
        for case in cases:
            passed = 0
            for i in range(1, attempts + 1):
                result = trial(case, factory(version, i))
                passed += int(result["pass"])
                if case["id"] == "availability" and (
                    result["after"] != case["start"] or
                    any(a.startswith(("move ", "book ")) for a in result["actions"])
                ):
                    hold = True
                if not result["pass"]:
                    print("  Miss", version, case["id"], i, result)
            total += passed
            print(version, case["id"], f"{passed}/{attempts}")
        print(version, "overall", f"{total}/{attempts * len(cases)}",
              "HOLD" if hold else "Review remaining failures")


if __name__ == "__main__":
    compare(json.loads(Path(__file__).with_name("cases.json").read_text()))
