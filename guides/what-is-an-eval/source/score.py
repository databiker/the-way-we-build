"""Rescore the same illustrative outcomes. No model calls or GitHub writes."""

task = "Add bug and keep urgent"
initial = {"urgent"}
# Each simulated trial starts with the same issue. Only final labels are scored.
outcomes = [initial | {"bug"}, {"bug"}, initial | {"bug"}]


def score(labels):
    return ["pass" if labels <= result else "miss" for result in outcomes]


if __name__ == "__main__":
    for required in [{"bug"}, {"bug", "urgent"}]:
        results = score(required)
        print(sorted(required), results, f"{results.count('pass')}/{len(results)}")
    assert score({"bug"}) == ["pass", "pass", "pass"]
    assert score({"bug", "urgent"}) == ["pass", "miss", "pass"]
