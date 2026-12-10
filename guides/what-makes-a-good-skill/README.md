# What Makes a Good Skill?

![A field manual separates the description, instructions and optional resources. Several trails climb to a lookout, while a single bridge crosses a gorge. Two tests check selection and performance.](what-makes-a-good-skill.png)

**If you took the skill away, which decision would the agent get wrong?**

Try the work without it. Watch where an experienced person would pause, check an assumption or choose a different approach. That decision is a good place to start writing.

## Capture the judgment behind a step

“Check the data carefully” gives the agent little to act on. “Before joining two tables, check whether the key is unique on the side you expect to have one row per key. If it repeats, investigate before trusting the totals” passes on a reason to pause. A join can succeed and still inflate a total.

The [Agent Skills community guide](https://agentskills.io/skill-creation/best-practices) recommends drawing on real work and existing expertise. The [Claude Code team](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/) suggests collecting recurring mistakes as you observe them. Each time you correct the agent, ask what clue would have helped it catch the problem earlier.

## Put the guidance where it can help

| Decision | What to write |
| --- | --- |
| Does this skill apply? | In the description, name the job and the cues a user might give. Include a boundary if two skills are easy to confuse. |
| What should I do next? | In the body of `SKILL.md`, give a default approach, the conditions that change it and a way to check the result. |
| Do I need more detail? | Point to a worked example for a judgment call, a reference for unfamiliar facts or a script for a repeatable operation. Say when to use each. |

This is [progressive disclosure](https://agentskills.io/specification#progressive-disclosure). The agent can identify a promising skill before reading the full procedure.

## Where should the rules end?

[Anthropic’s authoring guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) compares an open field with a narrow bridge. A single skill can contain both.

In a code review, let the agent decide where to investigate first. Give it criteria for a useful finding, such as an affected behavior and evidence of the problem. If it reports that a required test passed, insist on the actual test result. One part rewards judgment. The other needs proof.

## Test two different claims

1. **The agent recognizes the job.** Try several natural phrasings without naming the skill. Include similar requests that fall outside its scope. Record when it activates and when it stays out of the way. [OpenAI’s evaluation walkthrough](https://developers.openai.com/blog/eval-skills) shows how to turn those cases into repeatable tests.
2. **The skill improves the result.** Decide what counts as success before you run the comparison. Repeat the same tasks with and without the skill, keeping the model, tools and starting conditions fixed. Score both sets the same way. Save a few unfamiliar cases for the final check. See the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills).

[SkillsBench v1](https://arxiv.org/html/2602.12670v1) found that curated skills helped on average, yet performance fell on 16 of 84 evaluated tasks. That count describes this benchmark. It doesn’t predict how often your skill will fail.

If the agent opens the right manual and does worse, try removing a rule before adding another. Rerun the cases that prompted the rule in the first place.

[Previous guide · Anatomy of an Agent Skill](../anatomy-of-an-agent-skill/)
