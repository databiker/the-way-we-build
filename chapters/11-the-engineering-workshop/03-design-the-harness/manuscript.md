# Design the harness

**Status:** Draft manuscript

The worker checks a repair. A second worker checks whether the whole assignment was actually met.

### 11.05 · What is harness engineering?

The **harness** is the software arranging context, tool calls, execution and feedback around the model. Repository instructions shape behavior inside that system; editing them cannot create a runtime capability. [VS Code: agent loop](https://code.visualstudio.com/docs/agents/concepts/agents#agent-loop)

For our workshop exercise, choose one observed gap. Suppose the baseline worker compares only row count. Six incorrect rows can still satisfy that check. The targeted improvement is a discoverable link to the existing full-record comparison, not a larger prompt or another agent role.

Keep a recorded baseline commit, equivalent inputs and a fresh output directory. Preserve acceptance: exact rows, immutable expected answers and an honest local-versus-tenant statement. A change that relaxes any of those is not an improvement test.

### 11.06 · Check the repair, then improve the workshop

Run three distinguishable loops. The worker implements and checks, inspecting failed evidence before repair. A separate fresh-context reviewer reconstructs the assignment and judges the whole result. After handoff, the team asks whether an observed difficulty came from the workshop.

Here is a constructed trace: row count is six, so the local summary says pass; the reviewer finds C101's seats still 12 while the supplied corrected record requires 11. The author repairs the transformation, reruns exact-row and affected answer checks, and returns the changed version and surrounding context to review. Neither a green count nor the author's reassurance closes the finding.

For live practice use the training repository from the preceding sections. Allow two repair/review cycles or 45 minutes. Stop for missing permissions, unclear source authority, scope expansion or an exhausted budget. Record the candidate commit, reviewer findings, checks, dispositions and unknowns in the work item. Humans retain merge/release decisions.

Now test the one added discovery link in a fresh session from equivalent state. Compare correctness first, then interventions and time to a checked result. If no fresh run occurs, the improvement remains a hypothesis. If independent review is unavailable, label readiness unresolved.

The loop describes how to revisit work; it does not make the worker infallible. Next we will coordinate several such assignments without treating one long conversation as the factory.

[Chapter overview](../README.md) · [Next chapter](../README.md#next-chapter)

