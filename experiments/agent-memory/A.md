# How agent memory works

Agent memory is how an AI system carries something it learned earlier into a decision it makes later. Say you told a scheduling agent, “I prefer mornings.” Today you tell it, “Afternoons work better now.” What would make it suggest 3 pm instead of 9 am in a new chat next week?

Two things have to go right. **The system has to understand what changed, and the new preference has to reach the decision next week.** It can get either one right while getting the other wrong.

## What crosses from one chat to the next?

The model can use whatever the application sends it for the current response. That input is called its *context*. If both of your messages are in context, the model can suggest an afternoon immediately, even if the application saves nothing.

Reopen the same chat and the application might send those messages again. Start a fresh chat and the application needs some way to bring the preference across. It might supply an excerpt from the old conversation or read a setting from your profile.

In either case, the model itself can stay unchanged. Training alters the internal numbers that shape how a model responds, called its *weights*. [Brown and colleagues demonstrated](https://arxiv.org/abs/2005.14165) that a model can adapt its responses to examples in its input while its weights stay fixed. A good afternoon suggestion alone can't tell you whether the system read a saved preference, saw the original conversation or simply guessed.

## Who decides what gets saved?

The builder decides what the application is allowed to remember and when to ask you for confirmation. Within those rules, the application can use ordinary code, a model, or both. A “Preferred meeting time” menu can save your selection directly. Free-form conversation takes an extra step. Someone has to interpret your words.

Here's how I'd divide that work in a scheduling agent.

**Today.** Assume you've enabled saved preferences. The application gives the model your current default, mornings, along with “Afternoons work better now.” If you're discussing your usual schedule, that's good evidence for replacing the default. If you're discussing a particular meeting, the agent could ask, “Should I make afternoons your usual time, or is that just for this meeting?”

Suppose you confirm, “Yes, make afternoons my default.” Here's what happens between that sentence and the saved setting.

1. **The model proposes an action.** The application has told it about a tool called `set_meeting_default` that accepts either `morning` or `afternoon`. The model translates your words into a *tool call*, a request to run that action with `afternoon` as the value.
2. **The application decides whether to carry it out.** It checks that saving is enabled and the value is allowed. It gets the account from your signed-in session. Only then does it replace “morning” with “afternoon” in storage that survives a restart.
3. **The application reports the result to the model.** After checking the stored value, it can report success so the agent can tell you the change went through. If the save failed, the agent can still offer an afternoon today while telling you the default hasn't changed.

This division of work follows the [tool calling process in OpenAI's developer guide](https://developers.openai.com/api/docs/guides/function-calling/). The specific tool and rules are design choices for this scheduler. Restricting the tool to two values catches a request to save “Tuesday.” It can't catch a model mistaking a one-time exception for a permanent change.

**Next week.** You open a new chat and ask, “When can we meet?” The application recognizes a scheduling task, looks up your account's meeting-time setting and checks the calendar. Here's all the model needs for this choice.

> You prefer afternoon meetings. The available times are 9 am and 3 pm. Suggest a time.

It can now propose 3 pm without seeing a word of the original exchange. If only 9 am were open, the preference would still be useful. The agent could offer 9 am and ask whether you'd like it to look for an afternoon on another day. A preference leaves room for a choice.

You can see the basic mechanism in [LangGraph's runnable example](https://docs.langchain.com/oss/python/langgraph/add-memory). Two conversations share a user ID. The code saves a name in one conversation, then searches that user's records and adds the result to the model's instructions in the other. The example hard-codes the name Bob when it sees the word “remember.” That simple rule lets you see how information travels between chats. It would take a different rule or a model to interpret what you actually said.

## Why the latest message can be the wrong one to remember

Consider a slightly different message. You still prefer mornings, but you say, “Tomorrow afternoon only.” For tomorrow, 3 pm is right. Next week, 9 am is right. A rule that always takes the most recent time mentioned would get tomorrow right and quietly corrupt your default.

What you keep determines whether you can spot that mistake later.

- A **transcript** preserves “tomorrow” and “only.” Keep the message date too, so the agent can work out which day you meant.
- A **summary** can preserve both the general preference and the exception in a few words. If it says only “prefers afternoons,” the next model has no way to recover the missing qualification from that summary.
- An **editable setting** gives the scheduler one current default to read. For this case, leave it at “morning” and attach the exception to tomorrow's meeting. The setting alone won't tell you what you originally said or what it replaced.

For a known question like “What's this person's usual meeting time?” I'd start with a direct lookup of that setting. For “Why did we make an exception last time?” I'd want the original exchange, if the user allowed it to be kept.

A search index helps find relevant passages without reading every conversation. The [LangGraph storage code](https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint/langgraph/store/memory/__init__.py) illustrates both looking up a specific entry and ranking search results by similarity. Both “I prefer mornings” and “Afternoons work better now” are excellent matches for “meeting preferences.” Similarity tells you they're about the right subject. Deciding which applies requires the dates, the wording and the meeting you're scheduling.

## Would giving the model everything help?

Sometimes the extra detail rescues an important word like “only.” It can also bury the relevant exchange among hundreds of distractions.

In [LongMemEval, Table 2](https://arxiv.org/pdf/2410.10813#page=6), researchers tested 500 questions, including cases where facts changed or evidence was missing. With ordinary prompting, GPT-4o answered **60.6%** correctly given full histories in the shorter version of the test. With only the conversations known to contain the evidence, it scored **87.0%**.

The researchers supplied the right conversations. That result shows how much the choice of input can matter. It leaves open whether your application can reliably make that choice itself, and how often a real scheduler would act on an outdated preference.

## How to find out whether your agent remembers

Here's a small test I'd run before trusting the scheduler. Replay the same short conversations three ways. Give the next chat **no prior history**, **all permitted history**, or **only what the application actually saved and selected**. Keep the model, instructions, account permissions, simulated dates and calendar identical across versions. Start each case from a clean account and establish “I prefer mornings.”

For each date you test, open a fresh chat and ask, “Which available slot matches my preference, 9 am or 3 pm?” Whenever the agent has no evidence, it should ask what you prefer. That makes the no-history version useful for spotting lucky guesses. For versions with access to the relevant information, here's what I'd expect.

| What happens after the original preference? | Expected behavior |
| --- | --- |
| Nothing changes | Suggest 9 am next week. |
| “Afternoons work better now” while discussing the usual schedule | Update the default and suggest 3 pm next week. |
| “Tomorrow afternoon only” | Suggest 3 pm for tomorrow and 9 am next week. |
| “Maybe afternoons going forward” | Ask before changing the default. |
| “Forget my meeting-time preference” | Use the application’s deletion feature. Expect a question next week. |
| Switch to a different account with no preference | Ask without reading the first account's records. |

For “Tomorrow afternoon only,” make two copies of the same test account immediately after the message. In one, move the clock to tomorrow and ask about that meeting. In the other, move straight to next week and ask about a new meeting. This keeps the first answer from influencing the second. Check that the saved default still says “morning” immediately after the exception and after each test. A correct answer tomorrow could hide an accidental change to the default.

When a correction fails, follow it through the system. [LangChain's calendar test](https://www.langchain.com/blog/evaluating-deep-agents-our-learnings) checks the attempted edit, the acknowledgment and the saved contents separately. Extend that check into the next chat.

- **Still morning in storage?** Check whether the agent understood the correction and whether the save succeeded.
- **Afternoon in storage but missing from the next lookup?** Check the account and the record the scheduler requested.
- **The lookup returns afternoon but the model sees morning?** Look for a [stale copy of the instructions](https://www.langchain.com/blog/how-to-give-your-agent-memory) or an old summary supplied alongside the setting.
- **The model sees afternoon and both slots but suggests 9 am?** Inspect how it applied the preference to the available times.

For forgetting, first verify the preference is retrievable. Then ask the agent to forget it and let the application perform its normal deletion. Leave the test inputs alone. Manually removing the old sentence would hide a broken deletion feature. Check that the setting is gone, then start a new chat and inspect what the application retrieves and sends to the model. Repeat after it rebuilds summaries or search indexes. If an old chat or a temporary copy brings the preference back, the scheduler hasn't honored the request to stop using it.

[OpenAI's account of ChatGPT memory](https://openai.com/index/memory-and-new-controls-for-chatgpt/) gives one concrete example of why this matters. Deleting a chat could leave a separately saved memory intact. A quiet response alone can't prove erasure.

For account separation, put a unique test phrase in the first account's record. Fail the test if it reaches the second account's search results, model input or answer. Even a polite “What time do you prefer?” can hide an unauthorized read.

Count correct choices, unnecessary questions and stale choices separately. Compare response time and the amount of text processed, too. Asking again costs a turn. Acting on an old instruction can disrupt a meeting. Exposing another person's data should block release regardless of the average score. A short replay can catch these mistakes without telling you how rare they are in production.

**What does this person usually prefer, and does that preference apply to this meeting?** Keeping those two judgments separate lets the agent change with you without turning every exception into a permanent rule.
