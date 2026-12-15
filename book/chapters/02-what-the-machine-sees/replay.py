"""Replay the two readings in Chapter 2. See record.md for pinned inputs.

Usage: python3 replay.py input.md mini.yaml
No network, agent, or model is used. Both files must match the recorded hashes.
"""
import argparse
import hashlib
import json
from pathlib import Path

import jinja2
import yaml


BRIEF = "19a00a73c7bf7356f9611948b1fa24e160ccaebf7bfc725dc0d32cbc5171cd92"
CONFIG = "b539a8965f5bf41dd0f32daafa5d2db22581923d13812fa378fd09569b9d6b0c"
EARLY = "Move the rule earlier"
LATE = "Supply the rule later"


def checked_text(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{path} changed. Use the pinned file with LF line endings.")
    return data.decode("utf-8")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def section(text):
    return text[text.index("## [#398]"):text.index("## [#449]")]


def replay(brief, config):
    template = jinja2.Template(
        yaml.safe_load(config)["model"]["observation_template"],
        undefined=jinja2.StrictUndefined,
    )

    def render(source):
        return template.render(
            output={"output": source, "returncode": 0, "exception_info": ""}
        ).encode("utf-8")

    require(brief.count(EARLY) == 1 and LATE not in brief, "Unexpected source")
    changed = brief.replace(EARLY, LATE)
    require(len(brief) == len(changed), "The edit must preserve length")
    wide = render(brief)
    edited = render(changed)
    result = json.loads(wide)
    head, tail = result["output_head"], result["output_tail"]
    require(head == brief[:5000] and tail == brief[-5000:], "Unexpected excerpts")
    require(result["elided_chars"] == len(brief) - len(head) - len(tail), "Wrong gap")
    require(wide == edited, "Full-read results unexpectedly differ")
    require(EARLY.encode() not in wide and LATE.encode() not in edited, "Edit survived")
    focused, other = render(section(brief)), render(section(changed))
    require(focused != other, "Focused results unexpectedly match")
    for source, output in ((brief, focused), (changed, other)):
        require(json.loads(output)["output"] == section(source), "Section changed")
    print(f"Source: {len(brief)} characters. Section: {len(section(brief))}.")
    print(f"First {len(head)}, last {len(tail)}, omitted {result['elided_chars']}.")
    print(f"Edit starts at zero-based offset {brief.index(EARLY)}.")
    for name, output in (("full A", wide), ("full B", edited),
                         ("section A", focused), ("section B", other)):
        print(f"{name:9}  {len(output):5} bytes  {hashlib.sha256(output).hexdigest()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("config", type=Path)
    args = parser.parse_args()
    replay(checked_text(args.brief, BRIEF), checked_text(args.config, CONFIG))
