# How can a worker break down a hard problem?

**Guide ID:** 01.17

**Status:** Illustrated draft

![A report repair is split into three questions: which rows belong, which rows were used, and what needs changing. A West-only rule selects Ava's $20 and Mia's $40, while the supplied faulty calculation also includes Ben's East $30. Filtering before summing is proposed; West $60 and all-regions $90 remain required checks with empty checkboxes.](01.17-break-down-a-hard-problem.png)

**Decomposition** means breaking a problem into smaller questions whose answers help resolve the original question. A worker can establish one answer, check it, then use it in a later step. The least-to-most prompting method illustrates this relationship between dependent subquestions. It does not establish that every problem or current model benefits from that prompting method. [Method and limitations](https://arxiv.org/html/2205.10625v3#S2)

Compare the two questions above the panels. Adding $20 and $40 is straightforward. Repairing a report that shows the wrong total requires more than repeating the addition: the worker must locate where the report differs from its intended behavior. Keep the simple question direct; add structure when it helps locate and check the difficult parts. [Simplicity and intermediate checks](https://www.anthropic.com/research/building-effective-agents)

The picture supplies a small report investigation. Its rule says to include West rows only. Ava has $20 in West, Ben has $30 in East and Mia has $40 in West. A supplied observation shows that the faulty calculation uses all three rows and returns $90. These are constructed facts for the example, not a recorded agent run.

Follow the three questions from left to right:

1. **Which rows belong?** Use the rule and source rows to establish the expected selection: Ava and Mia. Their $60 total is a reference answer calculated independently of the faulty report.
2. **Which rows were used?** Inspect the calculation's actual inputs. The middle ledger includes Ben's East row. Comparing that observation with the expected selection identifies a selection error. The $90 total alone would not prove this cause.
3. **What needs changing?** Use the mismatch to propose a specific repair: apply the requested region before summing. Preserve the ability to calculate other selections; hard-coding $60 would hide the fault.

Each question produces something inspectable: an expected row set, an observed row set, then a proposed change justified by their difference. “Investigate, fix, finish” would name activities without saying what evidence each must produce. The arrows carry answers forward; they do not mean the repair has run. One worker can work through all three questions.

Now look at the empty checkboxes. After making the change, run the complete report with the same source rows. Check that West selects Ava and Mia and returns $60, then that all regions selects all three rows and returns $90. The first check tests the requested repair; the second checks that a different selection still works. These are required checks and expected answers, not claimed test results. If a result disagrees, revisit the relevant question and evidence before calling the repair complete.

A useful split preserves dependencies and the original goal. Here the proposed correction needs both the rule-based expectation and the observed calculation. More boxes would not make those dependencies disappear. A bad split can omit a cause, and an unchecked early answer can mislead the later work. The [original research's limitations](https://arxiv.org/html/2205.10625v3#S5) caution that finding a useful decomposition is itself difficult.

Reasoning through subquestions is also different from arranging separate model calls or assigning work to several agents. Those require an execution mechanism and evidence that actions occurred. Current Claude documentation distinguishes reasoning within a call from explicit prompt chains with inspectable intermediate outputs. This picture explains the questions, not a coordinated work graph. [Reasoning and explicit chains](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#chain-complex-prompts)

For your next difficult investigation, ask for the smaller questions, the evidence needed to answer each, and the final check against the original request. If the West rule were missing, splitting the problem would not invent it. That leads to the next question: when should the worker ask instead of guess?

**Split the question. Check the parts. Verify the whole.**

[Topic overview](../README.md) · [Supporting research](research.md) · [Next: When should a worker ask instead of guess?](../11-when-should-a-worker-ask-instead-of-guess/README.md)
