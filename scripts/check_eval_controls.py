"""Prepare a blinded grading packet or check control verdicts. No model calls."""
import argparse
import json
from pathlib import Path


def validate(key):
    expected = key["expected"]
    if not expected or len(expected) != len(key["responses"]):
        raise ValueError("Each response needs a verdict")
    if set(expected) != {"pass", "fail"}:
        raise ValueError("Include both a pass and a fail control")
    if len(set(key["responses"])) != len(expected):
        raise ValueError("Use distinct responses")
    for field in ("prompt", "rubric"):
        if not key[field]:
            raise ValueError(f"Empty {field}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key", type=Path)
    parser.add_argument("--verdicts", type=Path, help="JSON array in packet order")
    args = parser.parse_args()
    key = json.loads(args.key.read_text(encoding="utf-8"))
    validate(key)
    if args.verdicts is None:
        print(json.dumps({k: key[k] for k in ("prompt", "rubric", "responses")},
                         ensure_ascii=False, indent=2))
        return
    observed = json.loads(args.verdicts.read_text(encoding="utf-8"))
    if not isinstance(observed, list) or len(observed) != len(key["expected"]):
        parser.error("One verdict per response is required")
    misses = [i for i, (a, b) in enumerate(zip(observed, key["expected"]), 1) if a != b]
    print(json.dumps({"controls": len(observed), "mismatched_rows": misses}))
    raise SystemExit(int(bool(misses)))


if __name__ == "__main__":
    main()
