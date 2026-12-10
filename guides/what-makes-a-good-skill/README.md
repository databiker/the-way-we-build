# What Makes a Good Skill?

![A robot consults the image transfer manual. Two sunflowers look alike but their file IDs differ. An inspection press checks for a match.](what-makes-a-good-skill.png)

You ask an agent to put an illustration in Git. You open the page and it looks perfect. Did the agent save the original?

A preview can look just as good. Even saving the same pixels again can change the file. That’s the bit worth teaching in a [transfer skill](../../.github/skills/transfer-image-asset/SKILL.md).

## Start with the correction you keep making

Think back to the last time you had to step in. What did you know that the agent missed? Put that knowledge where it can change the decision.

| When the agent… | Change this part | Try this wording |
| --- | --- | --- |
| Opens the manual for every image request | Description | Use when the original image must reach Git byte for byte. |
| Accepts a preview as the source | Instructions | If you can only access a preview, stop and report that the original is missing. |
| Insists on a temporary upload even when it has the file | Default path | If the original is in the workspace, commit it directly. |
| Declares success after a visual check | Verification | Compare the original’s full Git blob ID with the ID at the requested path in the new commit. |

A blob ID is Git’s fingerprint for file contents. The picture uses short examples. Check the full IDs in practice. Check the path separately because the same file has the same fingerprint wherever you put it.

## Give the skill two tests

**Will the agent choose it?** Start fresh each time and leave the skill’s name out of the request. Try “Put the untouched PNG beside the guide” and “Make a small preview for the index.” Only the first calls for the transfer manual. If you have to name the skill to get it picked, check that the agent can see it, then revisit the description.

**Does it improve the work?** Run the same requests several times with and without the skill. Keep the model, tools and starting files the same. Count exact copies at the requested path. Then take away the original and leave only a preview. This time, success means explaining what’s missing without committing a substitute.

If both versions do equally well, compare how often you had to intervene. If the skill still buys you nothing, try removing it. Save the tricky requests so you can repeat the test when the model changes.

[Previous guide · Anatomy of an Agent Skill](../anatomy-of-an-agent-skill/)

## Further reading

- [Agent Skills authoring practices](https://agentskills.io/skill-creation/best-practices) explains how to decide which details belong in a skill.
- [Testing descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) covers requests near the boundary between jobs.
- [Evaluating skill outputs](https://agentskills.io/skill-creation/evaluating-skills) explains how to compare results against a baseline.
- [Git hash-object](https://git-scm.com/docs/git-hash-object) documents how to compute the original file’s ID with `--no-filters`.
