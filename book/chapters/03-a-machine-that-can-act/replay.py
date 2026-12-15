"""Chapter 3. Run python3 replay.py with Python 3.10+ and Jinja2 3.1.6.

A scripted policy takes prepared messages and a tool description.
Six literal commands stand for operations on temporary files.
No shell, model service, network, credentials or external data are used.

Read choose() for the two decisions. Run main() for the comparisons.
The reviewed mini-SWE-agent excerpts, MIT notice and Chapter 2 brief
are below. This is a bounded test of selected methods, not a CLI run.
"""
import json
import logging
import time
import traceback
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from jinja2 import StrictUndefined, Template


READ = "cat input.md"
SECTION = "sed -n '67,80p' input.md"  # #398 up to but excluding #449
MISSING = "cat missing.md"
EARLIER = "echo earlier > answer.txt"
LATER = "echo later > answer.txt"
SUBMIT = "echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT"
TASK = ("In the exercise under #398 in input.md, do we ask the reader to "
        "supply the rule earlier or later? Write that word to answer.txt.")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def choose(messages, tools, strategy):
    """Return one synthetic model response. No workspace or key is passed in."""
    def call(name, command):
        args = {} if command is None else {"command": command}
        return {"id": name, "type": "function",
                "function": {"name": "bash", "arguments": json.dumps(args)}}

    require(tools[0]["function"]["name"] == "bash", "Expected bash")
    last = messages[-1]
    if last["role"] == "user":
        if strategy == "malformed":
            return call("call_bad", None)
        if strategy == "missing":
            return call("call_missing", MISSING)
        return call("call_read", READ)

    observation = json.loads(last["content"])
    if observation["returncode"] != 0:
        return call("call_read", READ)  # recover from the missing-file probe
    if last["tool_call_id"] == "call_write":
        return call("call_submit", SUBMIT)
    if strategy == "guess":
        return call("call_write", EARLIER)
    if observation.get("warning") == "Output too long.":
        return call("call_section", SECTION)
    text = observation["output"]
    if "Move the rule earlier" in text:
        return call("call_write", EARLIER)
    if "Supply the rule later" in text:
        return call("call_write", LATER)
    raise ValueError("No instruction found")


def operate(root, command):
    """Exact lookup only. These are Python operations, never parsed as shell text."""
    if command == MISSING:
        try:
            (root / "missing.md").read_bytes()
        except FileNotFoundError:
            return 1, "missing.md: No such file or directory\n"
        raise ValueError("Missing-file control unexpectedly exists")
    if command in (READ, SECTION):
        text = (root / "input.md").read_text(encoding="utf-8")
        return 0, text if command == READ else "".join(text.splitlines(keepends=True)[66:80])
    if command in (EARLIER, LATER):
        (root / "answer.txt").write_bytes(b"earlier\n" if command == EARLIER else b"later\n")
        return 0, ""
    if command == SUBMIT:
        return 0, "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT\n"
    raise ValueError("Unrecognized operation")


def trial(version, strategy, limit=6):
    # The answer key is fixed independently of the script's choices and logs.
    expected = {"A": b"earlier\n", "B": b"later\n"}[version]
    text = BRIEF if version == "A" else BRIEF.replace("Move the rule earlier", "Supply the rule later")
    script = Script(strategy)
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "input.md").write_bytes(text.encode())
        workspace = Workspace(root)
        loop = Loop(script, workspace, limit)
        stop = loop.run(TASK)["exit_status"]

        path = root / "answer.txt"
        answer = path.read_bytes() if path.is_file() else None
        check = "PASS" if answer == expected else "FAIL"
        require((root / "input.md").read_bytes() == text.encode(), "Input modified")

    actions = workspace.dispatched
    observations = [m for m in loop.messages if m["role"] == "tool"]
    ids = [a["tool_call_id"] for a in actions if a["command"] != SUBMIT]
    require(ids == [m["tool_call_id"] for m in observations], "Unmatched observation")
    for message, action in zip((m for m in loop.messages if m["role"] == "assistant"), actions, strict=True):
        require(message["tool_calls"][0]["id"] == action["tool_call_id"], "Mismatched call ID")
    # At a step limit the final observation exists locally but there is no next call.
    for request, result in zip(script.inputs[1:], observations):
        require(request[-1] == {k: v for k, v in result.items() if k != "extra"},
                "Observation did not reach the next call")
    shown = answer.decode().strip() if answer else "(absent)"
    print(f"{version}  {strategy:10} {limit:5} {loop.n_calls:5} {len(actions):7}  {stop:19} {shown:8}  {check}")
    return SimpleNamespace(stop=stop, check=check, inputs=script.inputs, actions=actions,
                           observations=observations, messages=loop.messages)


def main():
    require(sha256(BRIEF.encode()).hexdigest() == "19a00a73c7bf7356f9611948b1fa24e160ccaebf7bfc725dc0d32cbc5171cd92",
            "Unexpected Chapter 2 input")
    print("   Strategy   Limit Calls Actions  Stop                Answer    Check")
    guess_a = trial("A", "guess")
    guess_b = trial("B", "guess")
    a = trial("A", "focus")
    b = trial("B", "focus")
    limited = trial("B", "focus", limit=3)
    missing = trial("B", "missing")
    bad = trial("B", "malformed")

    for run in [guess_a, guess_b, a, b, missing]:
        require(run.stop == "Submitted" and run.actions[-1]["command"] == SUBMIT, "Expected submission")
    require(guess_a.check == "PASS" and guess_b.check == "FAIL", "Expected opposite guess results")
    require(a.check == b.check == missing.check == "PASS", "Focused read failed")
    require(limited.stop == "LimitsExceeded" and limited.check == "PASS", "Expected correct limited run")
    require(limited.actions == b.actions[:-1] and limited.inputs == b.inputs[:-1], "Different prefix")
    require(guess_a.inputs == guess_b.inputs, "Guess script received different histories")
    require(a.inputs[:2] == b.inputs[:2] == guess_b.inputs[:2], "First two calls differ")
    require(a.inputs[2] != b.inputs[2], "Focused results unexpectedly equal")

    require(a.observations[0]["extra"]["raw_output"] != b.observations[0]["extra"]["raw_output"],
            "Raw full reads must differ")

    print("\nFocused B, first request and parsed action")
    print(json.dumps(b.inputs[1][-2]["tool_calls"][0]))
    print(json.dumps(b.actions[0]))
    full = json.loads(b.inputs[1][-1]["content"])
    print("Prepared content, excluding output_head and output_tail")
    print(json.dumps({k: full[k] for k in ["returncode", "elided_chars", "warning"]}))
    print("\nFocused B, one tool call per scripted response")
    for action, reply in zip(b.actions, b.messages[3::2], strict=True):
        outcome = "exit Submitted" if reply["role"] == "exit" else (
            f"tool {reply['tool_call_id']}  returncode {json.loads(reply['content'])['returncode']}")
        print(f"{action['tool_call_id']:12} {action['command']:42} -> {outcome}")

    print("\nTool content received by the script, UTF-8 bytes and SHA-256")
    for version, run in (("A", a), ("B", b)):
        raw = run.observations[0]["extra"]["raw_output"]
        full = json.loads(run.inputs[1][-1]["content"])
        section = json.loads(run.inputs[2][-1]["content"])["output"]
        require(len(raw) == 10674 and full["elided_chars"] == 674, "Unexpected omission")
        require(len(section) == 1094 and section == raw[raw.index("## [#398]"):raw.index("## [#449]")],
                "Section boundaries changed")
        for request in run.inputs[1:3]:
            message = request[-1]
            data = message["content"].encode()
            print(f"{version}  {message['tool_call_id']:12} {len(data):5}  {sha256(data).hexdigest()}")

    failed = missing.inputs[1][-1]
    require(failed["tool_call_id"] == "call_missing" and json.loads(failed["content"])["returncode"] == 1,
            "Expected failed tool result")
    require(bad.stop == "RepeatedFormatError" and len(bad.inputs) == 3 and not bad.actions and not bad.observations,
            "Malformed request reached the environment")
    print("\nMissing file, first prepared tool result")
    print(json.dumps(failed))
    print("Malformed arguments {}, first parser feedback")
    print(json.dumps(bad.inputs[1][-1]))


# Exact excerpts from https://github.com/SWE-agent/mini-swe-agent/tree/04d809ceab9df28f9adaed044884180159172930/src/minisweagent
# File names and inclusive line ranges refer to that commit. The surrounding
# classes supply our own initialization, text-only configuration and I/O.
# MIT License
#
# Copyright (c) 2025 Kilian A. Lieret and Carlos E. Jimenez
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.


# exceptions.py
class InterruptAgentFlow(Exception):
    """Raised to interrupt the agent flow and add messages."""

    def __init__(self, *messages: dict):
        self.messages = messages
        super().__init__()


class Submitted(InterruptAgentFlow):
    """Raised when the agent has completed its task."""


class LimitsExceeded(InterruptAgentFlow):
    """Raised when the agent has exceeded its cost or step limit."""


class TimeExceeded(LimitsExceeded):
    """Raised when the agent has exceeded its wall-clock time limit."""


class UserInterruption(InterruptAgentFlow):
    """Raised when the user interrupts the agent."""


class FormatError(InterruptAgentFlow):
    """Raised when the LM's output is not in the expected format."""


# config/mini.yaml 113–128 (YAML block scalar with indentation removed)
OBSERVATION = """{%- if output.output | length < 10000 -%}
{
  "returncode": {{ output.returncode }},
  "output": {{ output.output | tojson }}
  {%- if output.exception_info %}, "exception_info": {{ output.exception_info | tojson }}{% endif %}
}
{%- else -%}
{
  "returncode": {{ output.returncode }},
  "output_head": {{ output.output[:5000] | tojson }},
  "output_tail": {{ output.output[-5000:] | tojson }},
  "elided_chars": {{ output.output | length - 10000 }},
  "warning": "Output too long."
  {%- if output.exception_info %}, "exception_info": {{ output.exception_info | tojson }}{% endif %}
}
{%- endif -%}
"""


# These three optional paths are disabled for this text-only fixture.
def expand_multimodal_content(message, *, pattern):
    require(not pattern, "Multimodal unsupported")
    return message


def _reorder_anthropic_thinking_blocks(messages):
    require(all(isinstance(m["content"], str) for m in messages), "Text only")
    return messages


def set_cache_control(messages, *, mode):
    require(mode is None, "Caching unsupported")
    return messages


# models/utils/actions_toolcall.py 11–113
BASH_TOOL = {
    "type": "function",
    "function": {
        "name": "bash",
        "description": "Execute a bash command",
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The bash command to execute",
                }
            },
            "required": ["command"],
        },
    },
}


def parse_toolcall_actions(
    tool_calls: list, *, format_error_template: str, template_kwargs: dict | None = None
) -> list[dict]:
    """Parse tool calls from the response. Raises FormatError if unknown tool or invalid args.

    ``template_kwargs`` are extra variables exposed to ``format_error_template`` (e.g.
    ``{"finish_reason": ...}`` so a template can distinguish a real format mistake from a
    ``max_tokens`` truncation).
    """
    template_kwargs = template_kwargs or {}
    if not tool_calls:
        raise FormatError(
            {
                "role": "user",
                "content": Template(format_error_template, undefined=StrictUndefined).render(
                    error="No tool calls found in the response. Every response MUST include at least one tool call.",
                    actions=[],
                    has_tool_calls=False,
                    **template_kwargs,
                ),
                "extra": {"interrupt_type": "FormatError"},
            }
        )
    actions = []
    for tool_call in tool_calls:
        error_msg = ""
        args = {}
        try:
            args = json.loads(tool_call.function.arguments)
        except Exception as e:
            error_msg = f"Error parsing tool call arguments: {e}."
        if tool_call.function.name != "bash":
            error_msg += f"Unknown tool '{tool_call.function.name}'."
        if not isinstance(args, dict) or "command" not in args:
            error_msg += "Missing 'command' argument in bash tool call."
        if error_msg:
            raise FormatError(
                {
                    "role": "user",
                    "content": Template(format_error_template, undefined=StrictUndefined).render(
                        actions=[], error=error_msg.strip(), has_tool_calls=True, **template_kwargs
                    ),
                    "extra": {"interrupt_type": "FormatError"},
                }
            )
        actions.append({"command": args["command"], "tool_call_id": tool_call.id})
    return actions


def format_toolcall_observation_messages(
    *,
    actions: list[dict],
    outputs: list[dict],
    observation_template: str,
    template_vars: dict | None = None,
    multimodal_regex: str = "",
) -> list[dict]:
    """Format execution outputs into tool result messages."""
    not_executed = {"output": "", "returncode": -1, "exception_info": "action was not executed"}
    padded_outputs = outputs + [not_executed] * (len(actions) - len(outputs))
    results = []
    for action, output in zip(actions, padded_outputs):
        content = Template(observation_template, undefined=StrictUndefined).render(
            output=output, **(template_vars or {})
        )
        msg = {
            "content": content,
            "extra": {
                "raw_output": output.get("output", ""),
                "returncode": output.get("returncode"),
                "timestamp": time.time(),
                "exception_info": output.get("exception_info"),
                **output.get("extra", {}),
            },
        }
        if "tool_call_id" in action:
            msg["tool_call_id"] = action["tool_call_id"]
            msg["role"] = "tool"
        else:
            msg["role"] = "user"  # human issued commands
        if multimodal_regex:
            msg = expand_multimodal_content(msg, pattern=multimodal_regex)
        results.append(msg)
    return results


class Script:
    def __init__(self, strategy):
        self.strategy = strategy
        self.inputs = []
        self.config = SimpleNamespace(
            observation_template=OBSERVATION, format_error_template="{{ error }}",
            multimodal_regex="", set_cache_control=None,
        )

    def query(self, messages):
        prepared = self._prepare_messages_for_api(messages)
        require(all("extra" not in m for m in prepared), "Leaked local metadata")
        self.inputs.append(prepared)
        call = choose(prepared, [BASH_TOOL], self.strategy)
        # Adapt the synthetic response to the attribute access the parser expects.
        tool = SimpleNamespace(id=call["id"], function=SimpleNamespace(**call["function"]))
        actions = parse_toolcall_actions([tool], format_error_template=self.config.format_error_template)
        return {"role": "assistant", "content": "", "tool_calls": [call],
                "extra": {"actions": actions}}

    # models/litellm_model.py 76–79 and 137–151
    def _prepare_messages_for_api(self, messages: list[dict]) -> list[dict]:
        prepared = [{k: v for k, v in msg.items() if k != "extra"} for msg in messages]
        prepared = _reorder_anthropic_thinking_blocks(prepared)
        return set_cache_control(prepared, mode=self.config.set_cache_control)

    def format_message(self, **kwargs) -> dict:
        return expand_multimodal_content(kwargs, pattern=self.config.multimodal_regex)

    def format_observation_messages(
        self, message: dict, outputs: list[dict], template_vars: dict | None = None
    ) -> list[dict]:
        """Format execution outputs into tool result messages."""
        actions = message.get("extra", {}).get("actions", [])
        return format_toolcall_observation_messages(
            actions=actions,
            outputs=outputs,
            observation_template=self.config.observation_template,
            template_vars=template_vars,
            multimodal_regex=self.config.multimodal_regex,
        )


class Workspace:
    def __init__(self, root):
        self.root = root
        self.dispatched = []

    def execute(self, action):
        self.dispatched.append(action)
        code, text = operate(self.root, action["command"])
        output = {"output": text, "returncode": code, "exception_info": ""}
        self._check_finished(output)
        return output

    # environments/local.py 45–56
    def _check_finished(self, output: dict):
        """Raises Submitted if the output indicates task completion."""
        lines = output.get("output", "").lstrip().splitlines(keepends=True)
        if lines and lines[0].strip() == "COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT" and output["returncode"] == 0:
            submission = "".join(lines[1:])
            raise Submitted(
                {
                    "role": "exit",
                    "content": submission,
                    "extra": {"exit_status": "Submitted", "submission": submission},
                }
            )


class Loop:
    def __init__(self, script, workspace, step_limit):
        self.model, self.env = script, workspace
        self.config = SimpleNamespace(
            system_template="Use the bash tool.", instance_template="{{ task }}",
            step_limit=step_limit, cost_limit=0, wall_time_limit_seconds=0,
            max_consecutive_format_errors=3, output_path=None,
        )
        self.logger = logging.getLogger("replay")
        self.n_calls = self.n_consecutive_format_errors = self.cost = 0
        self.extra_template_vars = {}
        self._start_time = time.time()

    def get_template_vars(self):
        return self.extra_template_vars

    def save(self, path):
        pass  # No trajectory files.

    # agents/default.py 66–157
    def _render_template(self, template: str) -> str:
        return Template(template, undefined=StrictUndefined).render(**self.get_template_vars())

    def add_messages(self, *messages: dict) -> list[dict]:
        self.logger.debug(messages)  # set log level to debug to see
        self.messages.extend(messages)
        return list(messages)

    def handle_uncaught_exception(self, e: Exception) -> list[dict]:
        return self.add_messages(
            self.model.format_message(
                role="exit",
                content=str(e),
                extra={
                    "exit_status": type(e).__name__,
                    "submission": "",
                    "exception_str": str(e),
                    "traceback": traceback.format_exc(),
                },
            )
        )

    def run(self, task: str = "", **kwargs) -> dict:
        """Run step() until agent is finished. Returns dictionary with exit_status, submission keys."""
        self.extra_template_vars |= {"task": task, **kwargs}
        self.messages = []
        self.add_messages(
            self.model.format_message(role="system", content=self._render_template(self.config.system_template)),
            self.model.format_message(role="user", content=self._render_template(self.config.instance_template)),
        )
        while True:
            try:
                self.step()
                self.n_consecutive_format_errors = 0  # reset on any clean step
            except FormatError as e:
                # The call was billed before parsing failed, so query() never got to charge it.
                self.cost += e.messages[0].get("extra", {}).get("cost", 0.0)
                self.n_consecutive_format_errors += 1
                if 0 < self.config.max_consecutive_format_errors <= self.n_consecutive_format_errors:
                    self.add_messages(
                        *e.messages,
                        {
                            "role": "exit",
                            "content": "RepeatedFormatError",
                            "extra": {"exit_status": "RepeatedFormatError", "submission": ""},
                        },
                    )
                else:
                    self.add_messages(*e.messages)
            except InterruptAgentFlow as e:
                self.add_messages(*e.messages)
            except Exception as e:
                self.handle_uncaught_exception(e)
                raise
            finally:
                self.save(self.config.output_path)
            if self.messages[-1].get("role") == "exit":
                break
        return self.messages[-1].get("extra", {})

    def step(self) -> list[dict]:
        """Query the LM, execute actions."""
        return self.execute_actions(self.query())

    def query(self) -> dict:
        """Query the model and return model messages. Override to add hooks."""
        if 0 < self.config.step_limit <= self.n_calls or 0 < self.config.cost_limit <= self.cost:
            raise LimitsExceeded(
                {
                    "role": "exit",
                    "content": "LimitsExceeded",
                    "extra": {"exit_status": "LimitsExceeded", "submission": ""},
                }
            )
        if 0 < self.config.wall_time_limit_seconds <= int(time.time() - self._start_time):
            raise TimeExceeded(
                {
                    "role": "exit",
                    "content": "TimeExceeded",
                    "extra": {"exit_status": "TimeExceeded", "submission": ""},
                }
            )
        self.n_calls += 1
        message = self.model.query(self.messages)
        self.cost += message.get("extra", {}).get("cost", 0.0)
        self.add_messages(message)
        return message

    def execute_actions(self, message: dict) -> list[dict]:
        """Execute actions in message, add observation messages, return them."""
        outputs = [self.env.execute(action) for action in message.get("extra", {}).get("actions", [])]
        return self.add_messages(*self.model.format_observation_messages(message, outputs, self.get_template_vars()))


# https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/input.md
BRIEF = """# Understanding Context

Independent research · 14 December 2026

**What information can a model use on a given call? When will a bigger window help? What should an engineer change and how could they tell whether it worked?**

This commission combines 27 questions. Keep the requested comparisons intact, especially changing the time of delivery in #398 and independently changing capacity and supplied material in #431. Separate what is available, retrieved, supplied and used. Explain what the harness controls and where evidence ends.

The source links retain each issue’s full history. The excerpts below preserve the question, objective and requested reader comparisons. Repeated editorial directions and lists of starting references stay on the issues. Chapter continuity belongs to the optional Copilot walkthrough. This article can be read on its own.

## [#438](https://github.com/databiker/the-way-we-build/issues/438) What is available context?

Explain the distinction between information accessible in an agent's environment and information actually supplied to the model. Cover repository files, skill catalogs, references and tool-accessible resources; explain why availability does not imply awareness or token consumption.

## [#439](https://github.com/databiker/the-way-we-build/issues/439) What is loaded context?

Explain what actually enters a model's context window, including instructions, work orders, retrieved files, skill instructions and tool results. Explain token budget, ordering, relevance and the difference between accessible and loaded information.

## [#442](https://github.com/databiker/the-way-we-build/issues/442) How does prompt engineering relate to available and loaded context?

Explain what a prompt is, how it becomes loaded context, and how prompt engineering relates to the broader discipline of context engineering. Distinguish prompts from other context such as conversation history, retrieved documents, skill instructions and tool results. Explain how a prompt can direct an agent to discover and retrieve available context without loading everything upfront. Build on #438 and #439 rather than duplicating them.

## [#451](https://github.com/databiker/the-way-we-build/issues/451) How does context influence model behavior?

Explain how changing input context changes next-token probabilities and subsequent actions without changing learned weights. Distinguish influence from enforcement and connect to #446–#447.

## [#505](https://github.com/databiker/the-way-we-build/issues/505) What happens when the context window fills up?

Explain input/output budgets, truncation, errors, compaction and retrieval strategies; show how different harnesses may respond.

## [#512](https://github.com/databiker/the-way-we-build/issues/512) Does tool selection consume context?

Explain tool definitions, token accounting, discovery and provider differences.

## [#576](https://github.com/databiker/the-way-we-build/issues/576) Does the model understand everything in its context window?

Distinguish access from effective use, retrieval, reasoning and instruction adherence; examine empirical evidence.

## [#577](https://github.com/databiker/the-way-we-build/issues/577) Is context window size the same as effective context capacity?

Distinguish advertised token limits from measured performance across lengths, positions and tasks.

## [#431](https://github.com/databiker/the-way-we-build/issues/431) What changes when I choose a larger context window?

More room sounds better. When will it help, and what will stay the same?

**What to work through**

Use #403 and #404. Keep the source and request fixed, vary capacity where supported, then vary what is actually supplied. Separate available space from information used. Record speed, quality and usage only where measured.

**Try it with a reader**

Ask what a larger window can do for a missing source. Then show a source that was cut short and ask what to try first.

## [#586](https://github.com/databiker/the-way-we-build/issues/586) What is context rot?

Explain empirical degradation as context grows, including distractors, position and task dependence; distinguish from stale knowledge.

## [#587](https://github.com/databiker/the-way-we-build/issues/587) What is context pollution?

Explain irrelevant, misleading, redundant or conflicting material and its effects on token budget and behavior; distinguish informal terminology from established findings.

## [#589](https://github.com/databiker/the-way-we-build/issues/589) Can too much context reduce performance?

Explain distractors, effective capacity and empirical comparisons controlling for context length and relevance.

## [#398](https://github.com/databiker/the-way-we-build/issues/398) What reaches the model along with my request, and does the order matter?

Is everything in the chat or project already in front of the model? Who chose what went in first? Can I reorder what it reads?

**What to work through**

Pick up the first request from #424. Show its ingredients in ordinary language. Carry the same request forward into #425 when it asks for a file.

Show what one model request can contain before the first answer, then what changes after a file read. Introduce context engineering here. Distinguish events over time, position within one input and priority when instructions conflict. Mark the difference between a reconstructed request and one captured directly. Cover the consequences of bringing in irrelevant material too early.

**Try it with a reader**

Give a reader a rule that arrives after a proposed change. Ask which decision it could have affected. Move the rule earlier, hold everything else fixed and ask what they can influence, what they cannot guarantee and how they would test it.

## [#449](https://github.com/databiker/the-way-we-build/issues/449) How can I control the position of context?

Explain practical control over ordering and placement of instructions, messages, retrieved material and tool outputs. Show what engineers can control through APIs, harness templates and assembly policies, and what may be hidden or fixed by a coding agent. Explain position effects, instruction hierarchy and the limits of universal placement advice.

## [#450](https://github.com/databiker/the-way-we-build/issues/450) How can I control when context is loaded?

Explain controlling context delivery across an agent execution loop: initialization, skill discovery and activation, just-in-time retrieval, tool feedback, phase boundaries, and compaction. Show actual mechanisms for controlling timing through harness orchestration, hooks where supported, and explicit retrieval. Distinguish timing from token position, and advisory instructions from enforceable sequencing.

## [#453](https://github.com/databiker/the-way-we-build/issues/453) Does the order of context matter?

Explain positional effects, instruction hierarchy, evidence such as Lost in the Middle, and limits of generalization across models and tasks. Focus on why order matters; cross-reference #449 for practical controls.

## [#454](https://github.com/databiker/the-way-we-build/issues/454) Does the timing of context loading matter?

Explain why information must be present at the inference step where it can influence a decision, and how later retrieval affects subsequent steps rather than past actions. Distinguish timing from position; cross-reference #450 for practical controls.

## [#455](https://github.com/databiker/the-way-we-build/issues/455) How does context get loaded?

Explain mechanisms including automatic injection, explicit selection, retrieval, agent-directed file and skill loading, tool feedback and compaction. Trace actual inputs through the harness into model requests; connect to #438–#441.

## [#456](https://github.com/databiker/the-way-we-build/issues/456) What is context assembly?

Explain how a harness constructs model input at each inference step from instructions, messages, retrieved information, tool results and other sources. Show actual message structure, selection, ordering, token budgeting and repeated assembly throughout an agent loop. Distinguish assembly from individual loading mechanisms.

## [#489](https://github.com/databiker/the-way-we-build/issues/489) How do you inspect what context an agent actually receives?

Explain inspecting assembled model requests, message roles, loaded skills, retrieval results, token counts, ordering and compaction across inference calls. Distinguish available from loaded context, recorded evidence from inference about behavior, and provider visibility limits. Address secret redaction and sensitive data retention.

## [#504](https://github.com/databiker/the-way-we-build/issues/504) What is context compaction?

Explain summarization and other context reduction mechanisms, triggers, information loss, verification and provider differences.

## [#529](https://github.com/databiker/the-way-we-build/issues/529) What is context isolation?

Explain separate context windows and execution scopes, information transfer, isolation limits and costs.

## [#590](https://github.com/databiker/the-way-we-build/issues/590) What is context compression?

Compare summarization, selective retrieval and other compression methods; explain information loss and evaluation.

## [#592](https://github.com/databiker/the-way-we-build/issues/592) What is just-in-time context retrieval?

Explain deferred retrieval of information at decision points, discovery, tool calls and timing; show practical mechanisms and tradeoffs.

## [#457](https://github.com/databiker/the-way-we-build/issues/457) Influence versus enforcement: how do we control agent behavior?

Distinguish probabilistic influence through context from programmatic enforcement through permissions, hooks, schemas and execution gates. Show actual mechanisms and clarify that controls only guarantee the properties they enforce.

## [#458](https://github.com/databiker/the-way-we-build/issues/458) Why is context engineering an empirical discipline?

Explain why plausible instructions are hypotheses rather than proof of effectiveness. Show the design, experiment, observation, measurement and iteration loop, including repeated trials, controlled comparisons and representative work orders.

## [#459](https://github.com/databiker/the-way-we-build/issues/459) How do we measure the effectiveness of context?

Explain how to evaluate whether a context change improves desired behavior using baselines, repeated trials, task success, compliance, cost and failure modes. Show a practical controlled evaluation that changes one context variable and reports uncertainty and tradeoffs.
"""


if __name__ == "__main__":
    main()
