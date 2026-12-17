# From AI engineering to AI industrialization

*If we've already worked out how to do a job, why pay a model to work it out again?*

A capable model can help us understand a problem we haven't been able to solve. Give that model the right tools, time and evidence and it might discover a useful way of doing the work. We try it. We check the result. We learn what went wrong, and what made the next attempt work.

Now imagine we have to do it another hundred times.

The question changes. We don't need a hundred more discoveries of the same procedure. We need a hundred correct outcomes. What could we keep from the first investigation so the next job costs less, takes less time, and is no harder to trust?

In [The workshop](../04-the-workshop/README.md) we used an ordinary command to read a file. In [Change one thing](../05-change-one-thing/README.md), we separated the choice of what the model should see from how the result should be checked. For the first line of a known file, the command itself was sufficient. We saved the model for the harder question.

That small decision has a much larger consequence for how we build systems around AI.

## Where does the reasoning end?

Think about migrating an analytical data product from one data estate to another. Before announcing that we can automate its migration, somebody needs to find the source tables, understand the transformations, decide what material already exists in the new estate, and determine what still needs to be built.

An agent with a capable reasoning model, the relevant access and a way to inspect the estate could help with that investigation. It would encounter questions whose answers are not available in a simple lookup or an existing rule.

Suppose we've finished that investigation and agreed upon a plan. In a work tracker we might record that two transformations require the same source table, and that a reporting data product needs both transformations. A dependency graph records which work must finish before other work can begin. If its dependencies are directed and have no cycles, we call it a directed acyclic graph, or DAG.

After the source table is ready, both transformations are eligible. After both pass their checks, the reporting product becomes eligible. That's a consequence of the recorded graph and completion state, not a new question about the architecture.

We can write ordinary code to find the eligible work:

```python
ready = [
    task for task in authorized_pending_tasks
    if all(verified_complete(dep) for dep in task.dependencies)
]
```

This is a sketch, not a runnable scheduler. A real one also needs to claim work atomically, respect capacity and conflicting writes, handle retries, reject invalid graphs, and reconcile outcomes after interruption. None of those state transitions requires a model to predict the next task. The scheduler can send a particular task to a coding agent if its implementation still requires judgment.

If a source is missing or a new dependency invalidates the plan, that's different. We have encountered uncertainty again, and we may need to investigate before releasing more work.

We have not made the migration deterministic. We have made one part of its orchestration deterministic. The schedule can be computed from the information we have already established.

## A real system that makes that distinction

[Symphony](https://github.com/openai/symphony), published by OpenAI in April 2026, separates management of the work from management of the model sessions. Its [engineering account](https://openai.com/index/open-source-codex-orchestration-symphony/) describes a team that had already built an agent-friendly engineering environment but was spending human attention managing multiple coding sessions.

The implementation polls a work tracker. Its [specification](https://github.com/openai/symphony/blob/main/SPEC.md) describes rules for selecting eligible issues, claiming them, allocating concurrency slots and reconciling running jobs. An adapter supplies whether an issue can be dispatched under that tracker's rules. The worker receives an issue in an isolated workspace; the scheduler does not need to prompt a model to decide which issue is eligible.

This is a useful architectural boundary, not a promise that every open ticket can be implemented autonomously. Symphony's reference implementation is an engineering preview for trusted environments. Its dispatch logic does not establish that a ticket is sufficiently specified, that a proposed change is correct, or that the work tracker contains every real dependency. Those are separate responsibilities.

We don't need to build another agent to supervise the board if the board and our rules already tell ordinary software what to do. We do need to establish what makes a work order safe to dispatch and what evidence permits its dependents to proceed.

## Can we spend the reasoning once?

Consider another kind of repetition. Whenever an agent works on a task in a familiar domain, it may have to work out procedures it has encountered before. A reasoning model may do this well, but we're paying for the reasoning on every run.

Microsoft Research investigated precisely this in [Reason Wide, Not Deep: Amortizing the Reasoning Premium into Distilled Skills](https://www.microsoft.com/en-us/research/publication/reason-wide-not-deep-amortizing-the-reasoning-premium-into-distilled-skills/) (COLM 2026, Efficient Reasoning Workshop).

The researchers used a coding agent to examine previous task trajectories and capture shared procedural knowledge in a short natural-language skill. They then supplied that skill to the non-reasoning configuration of GPT-5.4-mini. No new weights were needed for that transfer of procedural knowledge.

On four held-out benchmarks, the skill recovered between 55% and more than 100% of the original performance difference between reasoning and non-reasoning modes. On two benchmarks the skill-equipped non-reasoning configuration exceeded the reasoning configuration. It emitted roughly 2.7 to 6 times fewer output tokens. Those are reported results on the authors' chosen tasks, not a guarantee for a different model or a data-engineering workload, and output token counts alone do not establish total production cost.

There is a related approach in [research by Sarukkai and colleagues](https://arxiv.org/abs/2512.02543): provide relevant demonstrations from a costly teacher model to a cheaper student during execution, escalating when student responses disagree. Their analysis also identifies an example in which the student received demonstrations of related operations but not the particular operation needed to succeed.

Both investigations matter because they show a way to reuse intelligence without retraining the executor. They also give us a reason to check whether the reused knowledge covers the new job.

A sensible engineering experiment is to use a frontier model to establish a method, package the relevant knowledge and tools, and then compare a smaller model against the original on unfamiliar work orders. A single successful cheaper run is promising; it does not tell us which orders will still need the frontier model.

## Can we take the model out altogether?

There is another destination for the knowledge we have acquired: ordinary executable code.

[ReTrace](https://arxiv.org/abs/2611.14492), a November 2026 preprint by Hou and colleagues, investigates converting a standard operating procedure and recorded agent executions into a workflow whose next action is selected by code. The authors extract conditions from the traces, consolidate them into a rule document and generate the workflow.

On the authors' telecom benchmark, the original agent succeeded on 80.6% of tasks and took 170 seconds per task; the compiled workflow succeeded on 75.8% and took 1.3 seconds. Across 79 procedures from an internal production platform, reported completion was 96.8% for the original agent and 93.8% for ReTrace, with cost per task 24% lower for the latter. The lower performance and the paper's warning that the platform can count some failed runs as completed are important. A quicker run is not a better result when it fails to do the work.

The [Stagehand project](https://github.com/browserbase/stagehand/blob/main/packages/docs/v3/best-practices/deterministic-agent.mdx) takes a different, more direct approach to repeated browser tasks. Its documented auto-cache stores the actions discovered on the first run so a matching subsequent run can replay them without fresh planning calls. The documentation discusses cache invalidation and testing the cached path. It is an inspectable example of the design, not an independent measurement of our workloads.

Notice the distinction. A recording can replay a known sequence. A skill can guide a new decision. A compiled workflow can encode conditions and branches. None of those automatically teaches us that the recovered procedure is correct in every relevant state.

The artifact we preserve should match what we actually understand.

## The workshop and the factory

The workshop is where we explore, experiment, and engineer a way to produce useful work.

The factory is where we apply the resulting understanding repeatedly.

We might use an expensive frontier model in the workshop to investigate a process, identify alternatives, establish a reference result and discover what makes it fail. We can turn what we learn into a data contract, a skill, a template, executable code, or a plan in a work tracker. The factory uses these artifacts to perform the next job with the least expensive method that still meets its requirements.

Sometimes that method is a smaller model. Sometimes it is a script. Sometimes a new task really does need a frontier model. We should not confuse a fixed model tier with an engineering guarantee.

Here is how we use the terms in this book:

| | Exploration | AI engineering | AI industrialization |
| --- | --- | --- | --- |
| Question | Can we solve it? | Can we make the method reliable and reusable? | Can we keep producing verified outcomes economically? |
| Typical work | Investigate and experiment | Capture knowledge, build tools and checks | Qualify cheaper execution, schedule work and handle exceptions |
| Evidence | A result that demonstrates feasibility | Repeatable results and useful failure evidence | Verified outcomes across representative work, costs and exceptions |

These are complementary activities, not mutually exclusive job titles or a standardized industry taxonomy.

## When does the machinery stop?

As a factory operates, reality changes. A schema can drift. A required permission can disappear. An unexpected source can invalidate a migration plan. A recorded browser path can point to the wrong control.

The system needs to distinguish a known retry from a situation outside the assumptions that authorized the work. A failed check should not be silently reinterpreted as success. Stop the affected work, preserve its state and evidence, and investigate the new uncertainty. If we find a new, generalizable rule, validate it and improve the method before returning it to production.

This is not an argument to remove safeguards as models get better. In [Anthropic's account of harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), Prithvi Rajasekaran describes removing mandatory sprint decomposition upon moving to Opus 4.6, while preserving planning and evaluation where they helped. A later quality evaluation still found missing core application functionality. The point is to retest the value of the machinery used to compensate for a model limitation, not to let models police their own permissions or declare their own work complete.

A data product should still satisfy its contract. A write should still require authority. A failed validation should still prevent publication. Those properties must hold even when the model is mistaken.

## What would justify industrializing this job?

Before considering a class of work ready for economical production, name the outcomes we expect and the cases we know can break them. Compare the candidate procedure, cheaper model or deterministic implementation against a reference on work that did not shape its design. Count verified successes, false acceptances, escalations, failed attempts, retries, time and cost. Include the cost of engineering and maintaining the method when comparing alternatives; the development expense is paid back only if there is enough successful repetition.

If a new workflow is faster only because it omits an important check, we have manufactured a cheaper failure. If the expensive model is more capable but spends more on every task without producing better results, we have failed to take advantage of what we already know.

The factory's objective is a dependable outcome, not the largest number of tokens, the most complicated orchestration, or the fewest possible model calls.

**Use intelligence to resolve uncertainty. Capture what we learn. Industrialize what we understand.**

---

### Sources and further reading

- Alex Kotliarskyi, Victor Zhu, Zach Brock, [An open-source spec for Codex orchestration: Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/) (April 27, 2026); [implementation and current specification](https://github.com/openai/symphony). Inspect the scheduling and reconciliation rules separately from the worker.
- Agamdeep Singh and colleagues, [Reason Wide, Not Deep: Amortizing the Reasoning Premium into Distilled Skills](https://www.microsoft.com/en-us/research/publication/reason-wide-not-deep-amortizing-the-reasoning-premium-into-distilled-skills/) (August 2026). Compare output-token usage and held-out task accuracy, not just model price.
- Vishnu Sarukkai and colleagues, [In-Context Distillation with Self-Consistency Cascades](https://arxiv.org/abs/2512.02543) (December 2025 preprint). See the analysis of demonstration coverage and the teacher-with-examples comparison.
- Kaiyuan Hou and colleagues, [ReTrace: Distilling Tool-Using Agents into Planner-Free Workflows](https://arxiv.org/abs/2611.14492) (November 2026 preprint). Compare original-agent and compiled-workflow quality as well as time and cost, and read the evaluation limitations.
- Browserbase, [Stagehand: deterministic agent scripts](https://github.com/browserbase/stagehand/blob/main/packages/docs/v3/best-practices/deterministic-agent.mdx), living project documentation, consulted December 16, 2026. Its cache design is different from inferring reusable rules across cases.
- Prithvi Rajasekaran, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps) (March 24, 2026). Read the simplification experiments and the defects still found by the evaluator.
- Marco Iansiti and Karim R. Lakhani, [The AI Factory, in Competing in the Age of AI](https://www.oreilly.com/library/view/competing-in-the/9781633697638/xhtml/chapter3.xhtml) (2020), a broader operating-model precursor to the workshop/factory distinction. It predates today's coding agents.
