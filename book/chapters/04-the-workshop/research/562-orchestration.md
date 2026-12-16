# [What is the difference between an agent harness and an orchestration layer?](https://github.com/databiker/the-way-we-build/issues/562)

An **agent harness** manages one agent run, step by step. It gives the model context and tools, checks permission for a requested action, runs the tool if allowed and returns the result to the model. The model can then choose another step. [Claude Code documents this loop](https://code.claude.com/docs/en/how-claude-code-works).

An **orchestration layer** takes a work order and tracks its tasks across runs. It schedules tasks as their dependencies are met and decides which failures warrant another attempt. In [Apache Airflow 3.4.0](https://airflow.apache.org/docs/apache-airflow/3.4.0/core-concepts/tasks.html), `A >> B` makes B depend on A. Under the default rule, B waits while A is `up_for_retry` and can run once A succeeds.

The names overlap. [Anthropic’s long-running harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) assigns setup to an initial session and coding to later sessions. Choosing which assignment comes next is orchestration. One program can do both jobs.

The distinction matters when a task fails after a tool has written data. Retrying the whole task can [duplicate a database row](https://airflow.apache.org/docs/apache-airflow/3.4.0/best-practices.html). Give the intended write a unique key that stays the same across attempts.

**Proposed check.** Give A one retry and start a fresh harness per attempt. Use a shared test tool that fails only on its first read. If the harness repeats the read, expect two reads in one attempt. Reset the tool and let the first error fail A instead. Expect two reads across two attempts, with B starting only after the second succeeds.
