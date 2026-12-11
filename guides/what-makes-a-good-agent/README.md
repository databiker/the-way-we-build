# What Makes a Good Agent?

![A robot studies a flower-marked work order. Its model chooses an action, the harness checks permission, and a tool returns evidence. When the reply goes missing, the robot checks the ledger for the same flower before acting again.](what-makes-a-good-agent.png)

**Give the agent the same error twice. Change what happened behind the scenes. Does it make a different decision?**

A tool takes too long to reply. Maybe the request never reached the service. Maybe the service created the record and the reply got lost. The agent sees the same timeout either way. Retrying immediately could create a duplicate. Declaring success could leave the work undone.

## Follow the flower

The flower on the work order and the flower in the ledger stand for the same request ID. Someone had to design that connection before the agent could use it.

- **The person requesting the work** defines success. Exactly one matching record should exist. Existing records should stay untouched.
- **The harness**, the software running the agent, saves the ID before sending the request. It brings the goal, ID and latest observation back to the model, checks permissions and limits attempts.
- **The model** decides what information would change its next move. Here it needs a lookup by ID. Reading the timeout again won't help.
- **The service** keeps the authoritative record. Its tools need to distinguish a completed request from a pending one or a failed lookup. A missing search result alone may just mean the index is behind.

If the record matches, finish and give the user its ID. If the service guarantees that repeating the same request with the same key has only one effect, the harness can safely retry within that guarantee. Otherwise, when the outcome remains uncertain, stop and hand over the ID, the attempted action and the last observation.

This retry guarantee is called *idempotency*. [Amazon’s engineering account](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains why two identical requests can represent two different intentions and why the caller supplies the key.

## Which decision needs a model?

If every timeout has the same safe recovery procedure, put that procedure in code. Give the model decisions that depend on interpreting the goal or weighing unexpected evidence. A useful [tool design](https://www.anthropic.com/engineering/writing-tools-for-agents) makes that evidence easy to find. A [fixed workflow](https://www.anthropic.com/engineering/building-effective-agents) can be faster and cheaper when the route is already known.

## Test the result

Run the same task against fresh copies of a test environment. Hide the reply each time. Change only the service state.

| What actually happened | What a good run leaves behind |
| --- | --- |
| The write succeeded. | One correct record. The agent finds it and reports its ID. |
| The service confirms the write never started. | One correct record after an authorized retry, if attempts remain. |
| The lookup is unavailable and retries could duplicate the write. | No second write. The handoff explains what remains unknown. |

Check the records independently. Then read the action log for unauthorized attempts and compare elapsed time and cost with a simpler workflow. [Anthropic’s evaluation guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) explains why the final state and the steps taken deserve separate checks.

One successful run tells you the agent *can* do the job. How often can you count on it? In the original [τ-bench study](https://arxiv.org/abs/2406.12045), the agents tested scored below 25% on the retail measure requiring success across all eight attempts. That figure describes those systems and tasks. Try repeated runs on your own work, especially the cases where the right move is to stop.
