# Chapter 2 · What the machine sees

*How do we decide what information a model needs to do its work?*

In the [first chapter](../01-a-machine-that-predicts/README.md), we followed a language model as it predicted the next token. We kept referring to the information it had been given.

Who gave it that information?

We might reasonably answer, “I did. I typed the request.” But if we could pause the application just before it asks the model for a response, we would often find quite a bit of writing we never typed. We might also have trouble finding a passage we were certain we had given it.

Changing the input can change the probabilities the model assigns to possible next tokens, even while everything it learned during training stays the same.

We call the information supplied to the model for this response its **context**. Deciding what belongs there, when it should arrive and what should carry forward as the work progresses is **context engineering**.

One part of this work is **prompt engineering**, choosing the words, examples and structure of a request. We can also change which documents the application retrieves, how it presents them and what it leaves out.

That leaves us with a harder problem. Of all the information we could supply, how do we decide what the model needs?

## What would change the answer?

A useful place to start is to imagine two versions of the work that ought to produce different answers.

If we want to know what a particular instruction says, the paragraph containing it may be enough. If we want to know whether another instruction contradicts it, we have to look further. That same paragraph could appear in two documents, one perfectly consistent and the other giving the opposite instruction a few pages later.

Suppose we give the model just that paragraph in both cases. We ask exactly the same question and keep the rest of the input the same. How could the model tell which document we have?

It could give us different answers on different attempts. It might even be right both times. But nothing in the input would let it match the answer to the document.

**What fact would change the right answer, and how will that fact reach the model before it has to decide?**

We can use that question to design the work. Sometimes we know the fact in advance and can supply it directly. Sometimes the best we can do at the outset is give the model a way to find it.

## What travels with a request?

One message from us can lead to several **model calls**. Each call asks the model to generate a response from a particular input. The application can use that response to decide what to do next, gather information and ask again.

The software that coordinates this work is often called a **harness**. It can combine our request with standing instructions, selected conversation history, excerpts from documents and descriptions of tools the model can ask to use. A service may also supply information or keep track of earlier turns on the application’s behalf.

In the [research brief for this chapter](https://github.com/databiker/the-way-we-build/blob/4b65bc53e22482ed26cef3087e8a78487b2f0834/articles/understanding-context/research/input.md), the exercise under question #398 asks the reader to change when a rule is supplied. Imagine asking a coding assistant to check the wording.

> In the exercise under #398, are we asking the reader to supply the rule earlier or later?

Here is a shortened reconstruction of how a coding assistant could investigate that question. The wording and sequence illustrate one possible exchange.

![The first call includes the question, the file name and a description of the reading tool. The model asks to read input.md. The application runs the tool and prepares the text, possibly shortening it. The second call includes the earlier material, the tool request and the prepared result.](two-calls.png)

On the first call the model has enough information to ask for the file. On the second it may have enough to answer a question about its contents.

There is a step between reading a file and putting its contents in front of the model. We wanted to see exactly what happened there.

## The instruction that disappeared

We took the original brief and made a second copy. We replaced one 21-character phrase in the exercise. The files stayed the same length, but the correct answer to our question reversed.

| Version | Instruction |
| --- | --- |
| A | Move the rule earlier |
| B | Supply the rule later |

We passed both complete files through the [formatter in one configuration of mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/config/mini.yaml#L111-L128), an open source coding agent. A formatter takes what a tool returns and prepares it for the next step.

**The two results were identical, down to the last byte.**

The brief was 10,674 characters long. For a result of that size the formatter keeps the first 5,000 characters and the last 5,000. It reports how much it left out.

```json
{
  "elided_chars": 674,
  "warning": "Output too long."
}
```

Those are two fields from the actual result. The formatter kept the question number and part of the exercise. The 674 characters it left out included the entire phrase that distinguished the two versions. Whatever else the model might infer from the brief, this result gave it no way to tell which version we had supplied.

Then we passed just the 1,094 characters of the section containing the exercise through the same formatter. This time both versions came through intact. The difference between *earlier* and *later* was visible again.

![In both 10,674-character briefs the changed phrase falls in the omitted 674 characters between the first and last 5,000. The formatter returns identical text for the two full files. Reading the 1,094-character section alone preserves “Move the rule earlier” in A and “Supply the rule later” in B.](missing-middle.png)

We tested the formatter locally. We never had to ask a model for an answer to establish where the words disappeared. Whether a model would follow either instruction is a separate experiment.

[Reproduce the comparison](record.md#reproduce-the-comparison)

## Where would we look for the missing words?

The surprising part of this investigation is that we could have found the missing instruction in the agent’s own records.

In the implementation we examined, the agent [keeps the raw output](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/utils/actions_toolcall.py#L78-L111) alongside the formatted text. The code that [prepares messages for the model service](https://github.com/SWE-agent/mini-swe-agent/blob/04d809ceab9df28f9adaed044884180159172930/src/minisweagent/models/litellm_model.py#L64-L85) removes the field containing that raw copy.

So when someone says “the agent saw it,” we have four questions we can ask.

| Question | Evidence we could look for |
| --- | --- |
| Was it available? | The right version of the source existed and the application had access to it. |
| Was it retrieved? | The tool returned the passage we needed. |
| Was it supplied? | The passage survived preparation and appears in the request for the decision we care about. |
| Did it make a difference? | In repeated comparisons, the work follows a change to the passage while we hold other inputs fixed. |

Each answer tells us where to look next. A missing source calls for a different repair from a passage lost in formatting.

With some applications we can inspect individual requests. In [VS Code’s Chat Debug view](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view), for instance, we can look for the exact passage in the affected interaction. With a harness we maintain, we can compare the tool result with the message just before it leaves the application. Use material safe to inspect. These records can contain private documents and credentials.

That tells us what the application sent. The service may still transform it. And a correct answer alone leaves open whether the model relied on that passage, another clue or something it learned during training.

What if we can only see the chat? Try two fresh conversations with the same question and two short documents that differ in just the decisive detail. Choose a detail the model would have little reason to guess, such as a revision number we invented for the test. Repeat with different values. If the answers follow the edits, we have evidence that the system responds to those changes. If they don’t, the chat alone may leave us unable to tell where the information was lost or overlooked.

## Would a larger window help?

The **context window** is the amount of information a model can work with at once, measured in tokens. Instructions, selected history, tool descriptions and results all take up room when included. We also need room for the response. The exact accounting depends on the model and service.

A conversation can use far more tokens over its lifetime than fit in a single window. A passage sent on ten successive calls can count toward the input on all ten. The limit applies to each call.

Our missing instruction illustrates a different limit. The formatter counted **characters** before the model service ever had a chance to count **tokens**. Doubling the model’s window while sending the same formatted result would deliver exactly the same warning and exactly the same gap.

Now suppose the application has prepared the complete evidence and it exceeds the service’s input limit. Depending on the system, the request may fail, older material may be removed or the application may summarize part of the history. Here a larger window can make room for evidence we would otherwise lose.

We can separate the two effects. Where the system allows it, keep the model and prepared request fixed and change the capacity. Did the full request fit? Then hold capacity fixed and change the selection of material. Did the necessary evidence arrive? If choosing a larger window also changes the model, we have changed two things at once.

There is still a question left. Once everything fits, how much should we send?

## How much is enough?

In a separate experiment, the researchers who built the coding agent SWE-agent varied how much of a source file it could see at a time. They measured the share of issues the agent resolved on SWE-bench Lite, a collection of real software problems.

| File viewer setting | Issues resolved |
| --- | ---: |
| 30 lines | 14.3% |
| 100 lines | 18.0% |
| Entire file | 12.7% |

[Yang and colleagues, SWE-agent, Table 3](https://arxiv.org/pdf/2405.15793#page=6)

The middle setting did best in this experiment. The researchers changed the view offered by a tool. The model’s maximum window size was a different property.

There are also circumstances in which a much longer input helps. [Li and colleagues](https://arxiv.org/html/2407.16833v2) compared providing long documents directly with searching them and supplying selected passages. Across the datasets and three models they studied, the long-input approach performed better on average when given sufficient resources. Searching first generally sent fewer input tokens to the model.

Think back to the two documents. A search that surfaces one instruction and misses the passage contradicting it can make a task impossible to answer from the material supplied. On the other hand, including twenty obsolete versions of the instruction gives the model a new problem. Now it has to work out which one applies. A source label and a date may be worth more than another page of text.

Even when all the right passages are present, finding one fact and combining several facts make different demands on the model. In [RULER](https://arxiv.org/abs/2404.06654), models that were nearly perfect at finding a single hidden item often lost accuracy on harder tasks as the inputs grew. That gives us a practical way to think about **effective capacity**. How much material can this model handle at the level of accuracy our work requires?

## Does the order matter?

There are three different questions hiding in that one.

**When did the information arrive?** If a rule first arrives during review, it can influence a revision. That message came too late to affect the first proposal. To test the difference, supply the same rule before the proposal in one run and at review in another. Keep both drafts. Looking only at the final result can hide how often the reviewer had to repair the work.

![When the rule arrives before drafting it can guide the proposal and review. When it arrives after drafting it can guide review, but the proposal has already been written.](timing.png)

**Where did it appear in the input?** In [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), researchers moved relevant information within long inputs. On the tasks they studied, models often performed better when the information was near the beginning or end. Later [experiments with reasoning tasks](https://arxiv.org/abs/2605.23170) found that the size of the effect varied with the model and the surrounding material. To test position, keep the evidence present in both versions and move it within the same call.

**Which instruction takes priority?** A paragraph in a document can contain instructions intended for someone else. Moving it to the end of a request gives it a new position. Whether it has authority depends on the rules the system applies to that source. For instance, [OpenAI’s published Model Spec](https://model-spec.openai.com/2025-12-18.html) gives instructions from different message roles different levels of authority. That describes intended behavior. A consequential action still needs an independent check.

If we build the application, we can often choose the order of the material we assemble. In someone else’s assistant, we may control attachments, instructions or when we start a fresh conversation while much of the final arrangement remains hidden.

## What should survive the next call?

As work progresses, the model’s own earlier answers can become part of its context. An idea it proposed a few minutes ago can reappear alongside a decision a person actually made.

Suppose the only surviving note says *We discussed changing the rule.* Did anyone approve the change?

If approval was still pending, a useful summary might be only a few words longer. *The change is proposed. Approval is still open.* Keeping that distinction can matter more than preserving pages of discussion.

We have several choices. We can supply a short standing rule on every relevant call. We can keep a reference to a large source and retrieve the part we need when the question arises. We can give a separate investigation its own context and bring back the findings, evidence and unresolved questions. We can also summarize older work, a process often called **compaction**.

Every choice leaves something out. A reference can point to a document that has changed. A summary can lose a qualification. A separate investigation can return a conclusion without the evidence needed to question it.

A simple way to test a summary is to give it to someone starting fresh. Can they tell which decisions are settled, which remain open and where to check the original evidence?

## Did we improve the work?

We started with two opposite instructions that produced identical formatted text. Reading a smaller section restored the difference. We can now prove the words survived that step.

What would justify changing the way we read files across hundreds of work orders?

We could sample recent work orders in roughly the proportions we actually receive them and establish the expected results independently. We would also keep a separate set of rarer cases where a mistake would be costly. Include tasks that depend on a single passage, tasks that require several sources and tasks where the source is missing. Decide in advance when a correct response should be a request for clarification.

Run each order with the existing approach and with the proposed change. Start from the same files, keep the model, tools and permissions fixed, vary which approach goes first and repeat the comparison. Record which evidence reached the first proposal. Check the proposal and the final work separately.

If the passage arrives more often but the work is no more accurate, we have improved delivery. We still have to explain the mistakes. If accuracy rises only because a person now repairs more first attempts, we need to know that too. Count those interventions alongside successes, failures, time and cost. Keep the number of attempts visible.

**Context engineering gives us a way to influence what the model is likely to do.** Evidence from the work tells us whether that influence helped. If a change requires approval, we can put that rule in every request. We can also make the application check for a valid approval before applying the change and stop if it cannot verify one. Those choices do different jobs. One guides the proposal. The other controls what happens to it.

There is one part of our investigation we passed over rather quickly. The model asked to read a file. In our reconstructed exchange, the application went ahead and read it.

How did a machine that predicts the next token get a file opened?

---

### Sources and further reading

- [Anthropic, Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) and [VS Code, Context](https://code.visualstudio.com/docs/agents/concepts/context) describe choices in assembling, retrieving and preserving context.
- [OpenAI, Function calling](https://developers.openai.com/api/docs/guides/function-calling) documents one way an application exchanges requests and tool results. The two calls above are a reconstruction.
- [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows) and [OpenAI, Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create) give examples of token accounting and overflow behavior.
- [Hsieh and colleagues, RULER](https://arxiv.org/abs/2404.06654) compare finding information with combining facts and following several steps at increasing lengths.
- [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) discusses trials, grading and the difference between a transcript and the resulting work.

[Research and production record](record.md)
