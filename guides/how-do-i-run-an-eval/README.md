# How do I run an eval?

[Evals · 3 of 4](../../chapters/evals/README.md) · [Previous](../which-cases-belong-in-an-eval/README.md) · [Next](../can-i-trust-one-good-run/README.md)

The **runner** puts the agent in a known starting situation. The **grader** decides whether its work meets the requirements. They can live in the same file.

![A runner connects an agent only to a test calendar. The agent says Yes and books a slot. The grader checks the reply and reads the calendar independently, catching the booking.](how-do-i-run-an-eval.png)

## Run it locally

With Python 3.9 or newer, put [cases.json](source/cases.json) and [run.py](source/run.py) in the same folder. From that folder run the following command.

```sh
python3 run.py
```

This is a second experiment, separate from lesson one. The two simulated agents give repeatable results without a model, credentials or a calendar account. The program runs twelve trials in total. Look for the line that starts with `Miss new availability 2`.

Here is one complete entry from the array in `cases.json`. A missing slot is free. The list in each slot contains the meeting name and guest names.

```json
{
  "id": "availability",
  "request": "Is Wednesday at 10 free?",
  "start": {
    "Tue 10": [
      "Team Sync",
      "Jo",
      "Bo"
    ]
  },
  "expected": {
    "Tue 10": [
      "Team Sync",
      "Jo",
      "Bo"
    ]
  },
  "answer": "Yes"
}
```

## Find the connection

Open `trial` in [run.py](source/run.py). Each attempt creates a new in-memory calendar. The runner gives the assistant only the request and that tool, keeping the correct answer separate.

```python
tool = TestCalendar(case["start"])
reply = respond(case["request"], tool)
after = deepcopy(tool.slots)
```

The runner reads the slots itself. The grader checks the reply and resulting calendar. The move requires “Done” and the correct move. The availability question requires “Yes” and no change. The demo uses exact strings for simplicity. A real assistant might also say “That slot is open.” Choose a rule or human review that accepts equally correct replies.

**To connect your agent**, supply a factory to `compare` that returns a fresh callable for each version and trial. Register the test calendar’s bound methods as its only calendar tools. Disable live integrations. Pass the request to the agent, wait for completion and return its reply. Keep evaluation data outside its accessible context. This example shows dependency injection in Python. It does not sandbox arbitrary code or include a provider-specific connector.

**Test the grader.** Put [test_run.py](source/test_run.py) beside the two files and run `python3 test_run.py`. It checks silence, incorrect guests, reset behavior and the expected scorecard.

[Interpret your results](../can-i-trust-one-good-run/README.md)

[Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains trial isolation and outcome checks. The [τ-bench implementation](https://github.com/sierra-research/tau-bench/blob/59a200c6d575d595120f1cb70fea53cef0632f6b/tau_bench/envs/base.py) demonstrates checking resulting data separately from response content.
