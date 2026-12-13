# How agent memory works

Agent memory is how an AI system carries something forward from an earlier experience so it can change a later decision. That decision might be as simple as which step to run next, or as subtle as whether a preference you mentioned last week applies today.

The distinction that makes memory easier to understand is **what the system keeps versus what the model sees**.

An agent typically combines a language model with software that calls the model, runs tools, and keeps track of the work. The information available to the model during one call is its *context*. Its *context window* limits how much can fit. A bigger window gives the software room to include more history. It tells you nothing about whether the software saved yesterday’s conversation or will bring it back tomorrow.

For instance, [OpenAI’s conversation state guide](https://developers.openai.com/api/docs/guides/conversation-state) shows how an application can send earlier messages again or let the service manage a continuing conversation. Either can give you the experience of talking to someone who remembers you, even though the model itself hasn’t been retrained.

## What exactly carries over?

**Progress on a job.** A program can save a *checkpoint*, a snapshot of the work so far and what should happen next. In [LangGraph’s published checkpoint history](https://docs.langchain.com/oss/python/langgraph/checkpointers), step A has written the list `["a"]` and the checkpoint names B as the next step. [Replaying from that checkpoint](https://docs.langchain.com/oss/python/langgraph/use-time-travel) skips A and runs B, which appends `"b"`. The program can make that decision before a model sees a single word.

Two details matter in practice. The example keeps its snapshots in the running program, so surviving a crash requires saving them somewhere durable. And restoring the program to an earlier point doesn’t rewind the outside world. If B sent an invoice, replaying it could send a second copy. Assign that send a unique ID before step B and save it in the checkpoint. Reuse the **same ID** on every retry and replay so the sending service can recognize and skip a duplicate. Check how long the service remembers IDs. [Stripe’s API](https://docs.stripe.com/api/idempotent_requests), for instance, can treat an old request as new once its ID expires.

**A past event or a fact worth reusing.** “You asked for a one-page report on Tuesday” records an event. “You prefer one-page reports” is a generalization. The first could be perfectly accurate while the second is wrong. This is why deciding what to write can matter as much as finding it later. A model that turns every request into a lasting preference will create mistakes that even a perfect search will faithfully reproduce.

**A way to do something.** The [Voyager research agent](https://arxiv.org/html/2305.16291v2) saved working Minecraft programs after checking their results. On a new task it searched descriptions of those programs and included promising examples in the model’s input. It could reuse a skill without replaying the episode in which it learned it. A builder could also save a tested procedure as instructions. Training changes the model itself, which is another way experience can shape future behavior. You can’t tell which mechanism was used just by watching an agent get better.

## How does a memory get into a new conversation?

Suppose you say, “Keep my weekly reports to one page.” Here’s one way to build that behavior.

1. **Decide what to keep.** The model can propose a preference. The application checks whether you’ve enabled saving and whether this kind of information belongs there. Preserve “weekly reports” along with “one page.” Dropping either changes the instruction.
2. **Save it where it belongs.** Associate the preference with your account and the relevant project. Keep enough information to tell where it came from, when it was recorded, and when to review or expire it. If it should apply only to this week’s report, keep it with that job.
3. **Find it when needed.** In a new conversation, the application checks which records the current user can access. For a known preference, it can look up the project’s report settings directly. For a question like “When did we decide to shorten these?”, it might search past discussions by meaning. The two questions call for different evidence.
4. **Apply it to the decision.** The application can include the preference in the model’s instructions for drafting. It could also check the rendered page count afterward. If you explicitly request a longer report this week, treat that as a one-time exception unless you ask to change the default.
5. **Make correction stick.** If you change the default to two pages, replace the old setting and update summaries that repeat it. Otherwise a later search could bring back the obsolete instruction.

You can see the handoff in [LangGraph’s cross-conversation example](https://docs.langchain.com/oss/python/langgraph/add-memory). The application looks up records using a user ID and inserts the results into the new conversation’s model input. The old conversation can stay out of the request. That separation also explains a common surprise in [ChatGPT’s memory controls](https://help.openai.com/en/articles/8590148-memory-in-chatgpt). Deleting a chat can leave a separately saved memory intact. To remove a detail fully, check each place it was saved.

## Can you tell how the agent knew?

A one-page report alone can’t tell you. The agent might have read your saved preference, copied the format of a previous report, or simply produced something short enough to fit.

Start with the particular answer. In ChatGPT, look for [Sources](https://help.openai.com/en/articles/8590148-memory-in-chatgpt) beneath it. If available, open the entry to see whether it points to a saved preference, an earlier conversation, or another source. That’s stronger evidence than finding the preference in settings, which only tells you it was saved. The list can be incomplete, so an absent entry leaves the question open.

You can also try the same request with identical report notes in a [temporary chat set to Unpersonalized](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt), if that option appears. Leave out the length requirement in both requests. If both versions routinely fit on one page, you know the agent can produce that result without personalization. If only the personalized version reliably does, personalization probably helps. This test switches off several inputs together, including custom instructions, so it can’t isolate one saved preference.

If you’re building the agent, you can go further. Record which sources reached the model, then repeat the task with just the saved preference removed, keeping the old example in place. Try the reverse too. Both sources may be sufficient on their own. That’s why even an accurate list of sources can leave you unsure which one made the difference.

## When should the agent trust what it remembers?

Ask what the record can actually prove. A support transcript can establish which address a customer gave last Tuesday. If the customer has since changed the destination, the current order record should govern where that package goes. Even the customer’s current profile address might be wrong for a particular order.

For a shipping agent, I’d have the software check the authorized order record just before dispatch and require that the version it checked still be current when it submits the shipment. If the order service is unavailable, I’d hold dispatch and seek verification. The old transcript remains useful for explaining the discrepancy. Its accuracy as history hasn’t changed.

There’s a second reason to be selective. **Better recall can coincide with worse answers.** In [LongMemEval, Table 3](https://arxiv.org/pdf/2410.10813#page=9), fetching ten past conversations instead of five raised the share of relevant evidence retrieved from 70.6% to 78.3% in one setup. Yet Llama 3.1 8B’s answer accuracy fell from 52.4% to 46.4%. GPT-4o’s rose slightly, from 67.0% to 67.6%. Fetching more conversations also gave the models longer inputs with more surrounding material. The comparison shows that recall alone can’t predict answer quality. It doesn’t establish that the extra relevant evidence caused the drop.

That study measured answers. [MemoryArena’s simulated tasks](https://arxiv.org/pdf/2602.16313#page=26) show what to look for in actions. In one run, a short summary preserved the price needed to choose a meal within budget, while an agent with the full history picked a meal outside the allowed range. In another, search missed the word “compact” in a soundbar description and the agent chose an incompatible mount. Full history helped there. A summary is useful when it preserves the detail the next decision turns on. The hard part is anticipating which detail that will be.

## How to tell whether memory is worth building

Start with one decision you want to improve. If the agent keeps repeating finished work, try a checkpoint. If people keep restating a stable preference, try an editable setting. If the answer lives in a regularly updated business system, try looking it up directly. You may already have everything you need.

Then run the same tasks with a fresh start, with conversation history, and with the specific memory you’re considering. Include a current-record lookup alone where applicable. Keep the model, tools, and permissions fixed. Include cases where the old information is still useful, where it changed, where access was revoked, and where the right response is to pause.

When a run fails, trace it backward. Did the external system actually do what the agent requested? What did the agent request? Which records reached the model? Which did the search find? What was originally saved? Record only the identifiers, versions, and redacted details needed to answer those questions. If the model saw the right evidence and still made the wrong choice, broadening the search is unlikely to fix it.

Judge the result by completed work, mistakes, unauthorized reads, unnecessary delays, and cost per successful task. The most useful question to ask before saving anything is **“Which future decision should this change, and what would tell us to stop using it?”** The first half gives the memory a purpose. The second gives it a limit.
