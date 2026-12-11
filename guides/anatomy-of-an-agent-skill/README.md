# Anatomy of an Agent Skill

![A catalog card leads the robot to a manual. Three views of its desk show when the description, instructions and supporting material enter context.](anatomy-of-an-agent-skill.png)

How does an agent choose a manual before it has read the instructions inside?

The description does the first job. Imagine asking, “Can you put this illustration in the repo without changing a single byte?” A catalog entry that says “Manage images” could cover cropping, resizing or exporting. “Save an original illustration to Git without changing its bytes” gives the model a reason to open this particular manual.

## What reaches the desk

The harness is the software that runs the agent. A common design gives the model short entries for available skills. When the model picks one or you request it by name, the harness can bring the instructions into the model’s working context. A reference can stay on disk until a particular step calls for it. A script can run and return a short result without filling the desk with its source code.

That pattern is called **progressive disclosure**. Every description still takes space, and similar descriptions can make the choice harder. Claude Code also lets authors reserve a skill for explicit invocation. In that case the model won't see its description automatically.

## What the manual leaves to the workshop

The illustration condenses this project's [image transfer procedure](../../.github/skills/transfer-image-asset/SKILL.md). Both pages of the open manual belong to the same required file, `SKILL.md`. The tabs show optional resources a skill can include.

The instructions tell the agent to calculate a fingerprint of the original file. Git supplies the operation. The environment controls whether the agent can write to the repository. Comparing the original Git blob ID with the ID at the committed path checks that the bytes survived. A perfect match can still preserve a typo.

## Test the choice separately from the result

Try “Commit this PNG exactly as supplied” and “Explain what this PNG shows.” Only the first request needs the transfer procedure. Then request the skill by name and inspect the result.

- **Works by name only?** Check whether the description is visible and distinguishes the job from nearby tasks.
- **Opens but stalls?** Check the step where it stopped, the available tools and their permissions.
- **Reports success?** Compare the two blob IDs yourself.

## Sources

- [Agent Skills specification](https://agentskills.io/specification) covers the required file and optional directories.
- [Adding skills support](https://agentskills.io/client-implementation/adding-skills-support) explains discovery and activation.
- [Claude Code skills](https://code.claude.com/docs/en/skills) documents invocation controls.
- [Git hash-object](https://git-scm.com/docs/git-hash-object) describes computing an object ID without applying filters.
