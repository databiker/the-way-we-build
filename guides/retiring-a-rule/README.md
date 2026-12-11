# How does an agent unlearn a rule that used to be true?

The team switched from `npm` to `pnpm`. You corrected Copilot yesterday. Today it suggests `npm` again. **Where did it read that rule this time?**

![Two slips reach the robot’s green desk. The current notice says “Use pnpm” while an older note says “Use npm”. A stamp, a calendar and a magnifier show replacement, expiry and review.](guide-300-retiring-a-rule.png)

## Follow the second copy

A correction can change what the model sees for the rest of a conversation. A new session assembles its own context. It might find your updated project instructions, a remembered preference, or an old setup guide that still tells people to run `npm install`. The picture shows a possible conflict. Which slips reach the desk depends on the system.

Here, “unlearn” means changing the information available to future requests. The model’s trained weights can stay exactly the same.

**Find the decision first.** Check the approved migration, the package manager declared in `package.json` and the command CI actually runs. If they disagree, resolve that with the team. An old instruction can be accurate for a maintenance branch and wrong for the branch you’re on.

## Three ways to retire a rule

- **Replace it when you know what changed.** Update the [project instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions) and the setup guide together. Keep historical decisions dated and scoped. Deleting a memory alone leaves the agent free to read the old guide and learn the same rule again.
- **Let low-stakes hints expire.** [Copilot cloud memory](https://code.visualstudio.com/docs/agents/run/memory) drops unused facts and preferences after 28 days. Successful validation and use can restart that clock. A team migration takes effect on its own date, so waiting for expiry is a poor rollout plan.
- **Review what may have drifted.** In [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory), Anthropic describes “dreaming”, a process that can compare notes with earlier transcripts and repair mistakes. Review costs compute. And an old transcript can confirm what the team once said without telling you what it requires today. Check the current decision too.

## What Copilot can check

[GitHub documents](https://docs.github.com/en/copilot/concepts/agents/copilot-memory) how Copilot checks a relevant repository fact against its supporting code on the current branch. If the cited file changed, the old fact may fail validation. If the cited setup guide still says `npm`, the evidence itself needs attention.

In [VS Code with cloud memory](https://code.visualstudio.com/docs/agents/run/memory), asking the agent to forget a memory downvotes it. To delete a repository fact for everyone, a repository administrator can use **Settings → Copilot → Memory** on GitHub. Personal preferences have their own settings. Local notes and committed files live separately. Anthropic’s review technique is a research example, not a claim about Copilot’s implementation.

## Try it without installing anything

1. In a disposable workspace, put “Use pnpm” in `.github/copilot-instructions.md` and leave “Use npm” in an old setup note. This deliberately creates a conflict between files. It does not seed cloud memory.
2. Start a fresh chat. Ask **“Which command should I use to install dependencies on this branch? Show the files and lines that support your choice. Flag conflicting evidence. Don’t run anything.”**
3. Check the cited lines yourself. If the agent missed the note, attach both files and repeat. That separates finding the conflict from resolving it.
4. Correct the setup note. Start another fresh chat with the same question and no attachments. Repeat with different wording. Check the command and its evidence. One correct answer cannot prove an old memory was deleted.

This tests a distinction studied in [LongMemEval](https://arxiv.org/abs/2410.10813). Remembering a fact and recognizing that a later fact supersedes it are different abilities.
