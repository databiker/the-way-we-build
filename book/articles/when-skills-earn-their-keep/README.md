# When do agent skills earn their keep?

*An investigation into what makes a skill useful, and what that means for industrializing AI.*

![The Worker looks from a set of instruction manuals to an inspection gauge on the green workbench.](figures/manual-and-gauge.png)

Give a coding agent a library of skills. It now has instructions for how to debug an application, how to write a test and how to check a fix. It reads more, calls more tools and looks rather more like an engineer at work.

Does it get better at engineering?

In December 2026, Kishanthan Thangarajah, Boyuan Chen and Ahmed E. Hassan posted a [preprint about skill libraries](https://arxiv.org/html/2612.26833v1). The answer is not a simple yes. And the reason is interesting if we intend to use AI for work that will need to be done hundreds of times.

## More work is not necessarily better work

A skill is a reusable set of instructions and supporting materials that an agent can consult while working. It can change what the model sees, how the agent approaches a problem and which steps it takes. It does not change the model's learned parameters.

The researchers began with 500 real software issues from SWE-bench Verified, a benchmark that judges proposed fixes using tests maintained independently of the agent. A resolved issue is one that passes the benchmark's checks. They held the commercial model, its harness (the software that coordinates the model, tools and execution) and the tasks fixed. One setup had no skill library; three others had different public libraries.

![Comparison of the four setups: 76.4%, 78.6%, 79.0% and 89.2% resolved, alongside 10.5, 22, 27 and 26 median tool calls, respectively.](figures/more-work.png)

*Source: [paper, Section II](https://arxiv.org/html/2612.26833v1#S2). Tool calls are a measure of activity, not a bill or token count.*

Superpowers solved 446 of the 500 issues, compared with 382 without skills. That is 64 additional successes, or 12.8 percentage points. The other libraries' gains were not statistically significant.

Notice the third and fourth rows. Matt Pocock's library made slightly more tool calls than Superpowers, yet fixed fewer problems. Effort alone doesn't explain the difference.

The larger study crossed three libraries, three open-weight models, two harnesses and three benchmarks, giving 54 settings. Only nine showed statistically significant gains and none showed a significant decline. All nine gains were on SWE-bench Verified. Beneath those averages, the typical setting changed the outcome of 20% of its tasks. A new skill can rescue one task and ruin another; a similar overall success rate can hide both changes. Lack of a detectable gain is not evidence that a library never helps. It is a reason to test our particular setup.

## What changed at the workbench?

The authors looked inside the agents' recorded executions. In one actual issue, `pydata__xarray-6938`, every setup reached the same diagnosis. The interesting difference came afterwards.

Two of the skill-guided agents wrote a test that passed before the underlying fault was exposed. The Superpowers agent's first test also passed. Following its instructions, it tried again until a test reproduced the failure. It then made a fix that the independent grader accepted.

![Two different paths follow the same diagnosis: a passing test before the fix leaves the defect unproven; a revised test that reproduces the defect makes a successful fix verifiable.](figures/what-the-test-proves.png)

*Source: [paper, Section II, Figure 1](https://arxiv.org/html/2612.26833v1#S2). This is an observed example, not a claim that reproducing a failure guarantees a correct fix.*

The diagram compares the three skill-guided runs; the agent without skills also failed this task. A test that already passes tells us something about the code. It does not, by itself, tell us that we found the failure we're supposed to repair. The value in this case was not merely testing more often. It was testing something that mattered.

The authors propose looking at three places when a skill disappoints:

- **Routing.** Did the agent reach the instructions it needed?
- **Adherence.** Having reached them, did it carry out the procedure?
- **Scope.** Did the checks address the requirements the work had to satisfy?

When all three diagnostic measures cleared an exploratory cutoff, eight of eleven settings improved significantly; where at least one was weak, only one of 43 did. The measures do not directly establish that the right behavior was verified: the authors used the number of grading targets as an approximation of requirement breadth. The settings that cleared all three were on the same benchmark, so benchmark differences may partly explain the result. This is a diagnostic lead, not a formula for success.

Those are different problems. Installing another skill won't help if the agent never reaches it. Making a rule more emphatic won't help if it is already being followed. Running another test won't help if that test overlooks the requirement that is failing.

## Follow the requirement, not just the procedure

The researchers tried changing each of the three libraries. Clearer links between skills caused more agents to find and follow the intended workflow, but did not establish an additional resolution gain. Requiring a failing test more firmly in another library also failed to establish a gain.

Their modification to Superpowers was different. It asked the agent to identify the requirements before implementation and carry those requirements through testing and verification. On 283 harder bug-fixing tasks from SWE-bench Pro, it raised task resolution by 11.3 percentage points compared with the original Superpowers library, and by 9.2 points compared with no library. Both gains were significant.

![On 283 harder bug fixes, the modified Superpowers rescued 60 tasks previously failed by the original and broke 28 previously successful tasks, a net gain of 32; median tool calls increased from 65 to 124.](figures/verification-tradeoff.png)

*Source: [paper, Section VII-B](https://arxiv.org/html/2612.26833v1#S7.SS2). No-library baseline: 39 median tool calls. On SWE-bench Verified, the modification added only 0.2 percentage points, not a significant gain.*

There were 60 newly successful tasks and 28 newly unsuccessful ones, a net gain of 32. And the gain didn't come for free: median tool calls rose from 65 to 124. Nor can the experiment show that wider verification, rather than the additional effort, was solely responsible. Tasks with several requirements appeared to benefit more. That suggests a useful direction for investigation, rather than a rule to apply everywhere.

These findings are from a preprint, tested on particular coding benchmarks. The runs were not repeated for each task and setting; the library setups also received instructions to use the skills, so this compares deployment rather than library text in isolation. The results could change with different models, harnesses or domains. No industrial production workflow was tested.

## What would it mean to industrialize this?

There is a difference between discovering how an agent should work and making that way of working a reliable property of a system.

In research and development, we might spend considerable inference on trying different instructions, inspecting traces and discovering which checks distinguish a good result from a bad one. Once we understand those checks, we can ask which decisions still require a model.

![Three connected workshop stations: an investigation identifies a promising method, engineering encodes repeatable decisions as controls, and production receives work orders that pass checks or are held.](figures/from-discovery-to-production.png)

Consider the test from the paper. We may need an agent to understand an unfamiliar bug and design a test. But once we have a trusted test command and a passing condition, the software around the agent can run the command and record its result. It can prevent a change from being accepted until the independent check passes. It can return the failure to the agent or ask a human for help.

There is no need to ask a model to decide whether an exit code is zero.

The important qualification is *trusted*. If our independent check is inadequate, making it mandatory simply makes the wrong acceptance rule more reliable. A new requirement can also invalidate a formerly useful check. Deciding what should count as evidence of success remains engineering work.

The distinction matters at scale. A skill can make a job more successful while consuming substantially more inference. Across the two SWE-bench datasets, estimated input volume with libraries ranged from 1.1 to 2.9 times the no-library volume. These estimates are not direct measurements of token cost. A factory needs to know the cost of delivering an accepted result, including failed attempts, retries and review. It does not need every worker to follow a long ceremony.

## How little of Superpowers do we need?

That is a question the paper suggests, not one it answered.

Here is the next experiment we would run. Use the same model, harness, starting repository and representative work orders. Run fresh sessions and compare:

1. **No extra skills.** Establish how well the ordinary agent works.
2. **Superpowers.** Measure the benefit of deploying the actual library.
3. **A minimal skill.** Supply only the relevant procedure for identifying requirements, obtaining evidence of a failure where applicable and verifying the result against those requirements.
4. **A minimal skill with engineering controls.** Move repeatable, trusted checks and acceptance decisions into software. Preserve judgment for novel requirements and exceptions.

Judge the patches against the same independently maintained acceptance tests. Record both previously failed tasks that now succeed and previously successful tasks that now fail. Count tokens, tool calls, elapsed time and the cost per accepted result. Repeat on representative tasks; include an equal-budget comparison so a more elaborate method cannot win merely by spending more.

If the minimal version performs as well for our workload, we can remove the needless instructions. If it performs worse, the missing benefit is something to investigate. We should retain the more expensive method wherever it earns the difference.

We haven't run this comparison yet. We don't know how much of the library we can remove.

**The purpose of industrialization is not to make the agent follow the longest engineering process. It is to discover a dependable process, capture what we have learned, and stop paying to rediscover it on every job.**

---

### Sources

- Kishanthan Thangarajah, Boyuan Chen and Ahmed E. Hassan, [*When Skill Libraries Help Coding Agents: Lessons for Practice*](https://arxiv.org/abs/2612.26833), arXiv:2612.26833v1, 16 December 2026. Primary source for the reported experiments. See the [full text](https://arxiv.org/html/2612.26833v1), especially Sections II, V, VI, VII and IX.
- [Superpowers systematic debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) and [test-driven development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) show how the library packages a development method as instructions. The live files may differ from the version in the study.
- See also [The workshop](../../chapters/04-the-workshop/README.md) and [Change one thing](../../chapters/05-change-one-thing/README.md) for the book's treatment of execution environments, controlled comparisons and verification.
