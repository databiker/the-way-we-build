# How the comparison ran

**Prompt** — “Teach me about agent memory.”  
**Audience** — A curious operator learning to build AI systems, no computer science degree assumed.  
**Stopping point** — The complete written explanation. No page plan, illustration, or public site change.

The operator asked to compare the two workflows on a new subject. The coordinator selected agent memory. Both started from the same [baseline](https://github.com/databiker/the-way-we-build/blob/b4395d3b136d16ab827fb745b86710d36eef62a0/factories/create-guide.md). The experiment changed the workflow on [a separate branch](https://github.com/databiker/the-way-we-build/blob/e014ad6b3f75c3a82b05154658e0eb6ec02be7af/factories/create-guide.md). The two outputs in this directory are paired trial artifacts. Neither is promoted as the canonical lesson.

## Controls

- Used separate fresh sessions with no inherited conversation. Authors received only the prompt, audience, their own map and two research briefs, and the applicable writing instructions. No example, previous lesson, number of pages or target length was supplied by the coordinator. Workers shared a filesystem with file-access instructions rather than physical isolation.
- Both arms used public web search and page retrieval. The four-skill arm used the portable research instructions in the workflow. We did not run Copilot CLI research or ChatGPT Deep Research. This tests a change to instructions, not the relative quality of research services.
- Each arm had one map, two independent research assignments, a writer, a source reviewer and a curious learner. Each writer received feedback specific to that text and one revision opportunity. Two new readers saw unlabeled final versions separately before the same application question. The four-skill arm reused instructions across roles, keeping their sessions separate.
- Assignment letters were randomized before scoring. The coordinator knew the mapping. [First A](https://github.com/databiker/the-way-we-build/blob/588e157e70a31210339ccac24d12662e7c8af969/experiments/agent-memory/A.md) and [first B](https://github.com/databiker/the-way-we-build/blob/588e157e70a31210339ccac24d12662e7c8af969/experiments/agent-memory/B.md) remain available.
- Retired the initial test about a temporary preference override after finding substantial overlap in a research map. The assessor reserved a replacement about a changing fact before the drafts were completed. Neither prompt was supplied to the authors. Each blind grader correctly distinguished both controls. Replacement key SHA-256 `c173ca3a55c36362b51eeeac68fbd395fe939e8abe3ff7baf5ee33e47dd87e7e`. Retire this question from future blind use once disclosed.

## What changed in revision

A’s reader wanted to know who decides what enters memory. Review caught that checking a temporary exception only after expiry could reward an agent for ignoring it. B’s reader wanted evidence available to an ordinary user. Review called for precise claims about retrieval and a stable operation identifier across retries.

Both original learners found their questions answered. The independent A reader still wanted to know when to search and how to verify saved information without developer access. The independent B reader asked how casual remarks become saved information and how a system selects a few records from hundreds.

## Test and results

You tell a gardening agent that the mint is in the blue pot. Days later, in a new chat, you ask which pot holds the mint. Walk through one way the agent could answer from your earlier conversation. What had to happen earlier, and what happens when you ask? Now imagine you moved the mint into the red pot yesterday without telling the agent. It has no other way to see the garden. Why might it still say blue even if its memory works as designed? Once you tell it about the move, how could it answer correctly in another new chat?

| Independent AI reader | Retention | Retrieval and use | Staleness | Durable correction |
| --- | --- | --- | --- | --- |
| A | Pass | Pass | Pass | Pass |
| B | Pass | Pass | Pass | Pass |

### Reader A

**Based on A**

When I first say the mint is in the blue pot, the model could ask the app to save “mint → blue pot.” If saving is enabled, the app checks the request and stores that fact under my account.

Days later, the app recognizes that I’m asking about the mint’s location. It looks up my record and includes “mint → blue pot” with my question in the new chat. The model can answer “the blue pot” without seeing the original conversation.

If I moved the mint yesterday without telling the agent, blue is still the last location it knows. It can remember what I told it accurately even though that information is now out of date.

When I tell it I moved the mint to the red pot, the model can recognize that the new location replaces the old one and ask the app to update the record. The app saves and verifies the change. In another new chat, it retrieves the updated record and gives it to the model, which can now answer “the red pot.”

**Prior knowledge used** — None.


### Reader B

When I first mentioned the blue pot, the app could have saved “mint is in the blue pot” under my account and garden, along with the date and the chat it came from. When I ask in a new chat, the app can look up the mint’s location and put that record into the model’s input. The model can then answer “blue” without seeing the whole earlier conversation.

If I moved the mint yesterday, “blue” still accurately describes what I last told the agent. It has no way to know the location changed. A careful answer would be “Last you told me, it was in the blue pot.”

Once I tell it about the move, the app can replace the current location with “red pot” and update any summaries that still say blue. It can keep the old statement as history. The next time I ask where the mint is, the app can give the model the updated location so it answers “red.”

I used only the reading and the scenario.


## Workflow key and judgment

**A came from the four-skill experiment. B came from the twelve-skill baseline.** The existing image transfer utility is outside both counts. Neither run invoked illustration or visual planning.

A third blind reader preferred A for a first lesson because it follows one change through interpretation, storage, selection and testing. That reader judged B more complete because it also explains checkpoints and reusable procedures. For the original broad subject request, I would choose B. A explains the write decision in more detail. Both can be true because the reserved question measures one use of memory. Neither test checks actual software behavior or establishes learning by humans.

Keep the experiment separate. In the next trial, reserve a second independent question that cannot be solved by following the dominant example. Check whether the leaner workflow preserves the range of meanings on an unrelated subject. One pair cannot establish causality, quality across subjects or cost savings. We did not measure provider cost. No automatic promotion.
