# How context engineering works

An analyst asks an AI assistant, “Do we count test accounts as active users?” The assistant finds the right document, quotes the definition of an active user and answers yes. The next sentence in the document says to exclude every test account.

How did the assistant miss a sentence in a document it just found?

To answer that, we need to distinguish three things. **What the system can access, what reaches the model on this call, and what influences the answer.** Each depends on different decisions. The search results alone tell us very little about the last two.

## 1. What is context engineering?

Context engineering is the work of deciding what information a model receives, in what form, and how that information changes as a task unfolds.

When you write “Use the current definition of active users,” you’re giving an instruction. Someone still has to decide where the current definition lives, how to distinguish it from last year’s version, and whether the exception in the next sentence belongs with it. Those decisions determine whether the model can follow your instruction.

Prompt engineering is part of this work. So is the decision to change how a document is stored, even if the prompt stays exactly the same. If a system routinely separates rules from their exceptions, keeping the two together when indexing the document may improve every future answer that depends on that rule.

## 2. What constitutes context?

Consider what the assistant has available when the analyst asks the question.

| Information | Where it lives | How it can affect the answer |
| --- | --- | --- |
| The analyst’s question and earlier messages | Conversation history | The application selects messages to include. An earlier turn may establish which report “we” refers to. |
| Instructions and examples | Application configuration | They tell the model which sources to prefer and how to respond when evidence is incomplete. |
| The analyst’s identity and permissions | Application and data service | They determine which records a search may return. The model may never receive the identity itself. |
| The definition and its exceptions | A versioned source document | A search can return a passage, the full section or just a link. Each gives the model different information. |
| A search tool’s description | Tool registry | It tells the model what it can ask the application to look up. The result arrives separately. |
| A saved note about the report | A memory store | A later call may receive the note if the application retrieves it. It may describe an older version of the report. |

The **context window** is the model’s capacity for a particular inference. An inference is one run of the model to produce a response. An application can store years of conversation and millions of documents outside that window.

Some of the most consequential information never enters it. Two analysts can ask the same question in the same words and receive different evidence because the search service applies different permissions.

## 3. The architecture of context engineering

Three connected decisions shape the system. What can it find? What will it send? What will it carry forward?

### What can it find?

An indexing service prepares material for search. It extracts text, divides it into passages and records where each passage came from. A well-preserved source location lets the application recover a heading, neighboring paragraph or table footnote later.

A search can match words directly or compare numerical representations of meaning called *embeddings*. An exact match is useful for a metric ID. A meaning-based search may connect “dummy users” to “test accounts.” A hybrid search can combine the two ranked lists by rewarding passages that appear high in either list.

A second ranking step can examine a smaller set of candidates more closely. Its reach ends at that set. If the exception never became a candidate, a better ranking of the same candidates cannot bring it back.

### What will it send?

The application assembles the model request. It selects instructions, messages, tools and evidence, then arranges them within the available space. This is where a search result becomes part of a particular question.

The application might keep the full search result for auditing while sending only its text. If the effective date lives in a separate metadata field, the operator inspecting the search result knows which version was found. The model reading the passage may have no way to tell.

### What will it carry forward?

The application decides which messages, observations and decisions to save. A later call may replay them, retrieve selected pieces or use a summary. A model can also ask for another search, changing the information available on the next call.

These decisions interact. Smaller passages can make a precise match easier to find while separating it from its qualifications. Keeping the source location gives the application a way to recover those qualifications without loading the entire document.

## 4. How information becomes context

Return to the active-user question. Suppose the system stores two passages.

> **Definition** — Active counts authenticated user accounts.
>
> **Exception** — Active excludes all test accounts.

A [small search experiment](../../research/context-engineering/README.md#local-test) used SQLite to search for “active.” Both passages matched. The test put the definition first to make the result repeatable. It then varied two independent limits.

| Search may return | Request has room for | Search returns | Model would receive |
| --- | --- | --- | --- |
| One passage | Both passages | Definition | Definition |
| Two passages | One passage | Definition and exception | Definition |
| Two passages | Both passages | Definition and exception | Definition and exception |

**The first two rows produce identical input.** In the first, space goes unused because search stops early. In the second, the application has the exception in hand and leaves it out.

Giving the request more room helps only the second case. Asking search for more passages helps only the first. And if the question is about this specific exception, searching for “test” can find it directly while losing the general rule.

The test measured which words survived selection. No model generated an answer. That distinction matters even in the third row.

During inference, the model computes relationships among the supplied tokens, the units into which the input is encoded. Through a mechanism called *attention*, it combines information from different positions as it builds a representation of the input. A sentence can fit in the window and still have little influence on the answer. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), researchers found that moving relevant information within a long input changed performance on the tasks and models they tested.

## 5. How context evolves over time

Suppose the assistant answers correctly. Ten turns later, the analyst asks, “Does that exclusion apply to the quarterly report too?”

The word *that* now depends on something the system learned earlier. Several mechanisms can preserve it, each with a different failure mode.

- **Conversation history** can retain the exact exchange. If older messages are removed to make space, the follow-up may lose its referent.
- **A checkpoint** saves the state of a task so the application can resume it. The application still decides which parts of that state to send on the next call.
- **A summary** can replace many turns with a shorter account. “We agreed to count authenticated users” sounds complete while silently dropping the exception.
- **Long-term memory** can make a saved fact available in another conversation. Its value depends on when it was written, which report it described and whether a newer definition supersedes it.

There’s a further choice between remembering a conclusion and remembering where to verify it. A saved conclusion can answer quickly. A link to the source and its revision lets the assistant check whether the quarterly report follows the same rule. Saving both gives a later call a starting point and a way to challenge it.

A prompt cache serves a different purpose. It can reuse computation for a matching beginning of a request. A cache hit says that some work was reused. It cannot tell you whether the exclusion survived the summary.

## 6. Where context engineering meets the surrounding system

A model can ask for a lookup, but another component must perform it. For a tool run by the application, the model proposes a call and supplies arguments. The application checks permission, runs the tool and returns an observation tied to the call’s identifier. The model gets another opportunity to reason when that observation reaches a subsequent call.

Two implementations show why it matters who handles the information next.

**The application can omit information before sending a request.** In [LangSmith’s Python retrieval example](https://docs.langchain.com/langsmith/evaluate-rag-tutorial), the application returns document objects alongside its answer. For the model, it joins only the text of those documents. A reviewer can see metadata that never appeared in the model’s input.

**The provider can change the request after receiving it.** With [Claude’s optional tool-result clearing](https://platform.claude.com/docs/en/build-with-claude/context-editing), the application can keep and resend the full history while the service replaces eligible older results with placeholders before inference. The operator may still see the original lookup in the conversation.

Delegation introduces another boundary. A specialist agent might inspect the metric definition and all its exceptions, then send a coordinator just “Use authenticated users.” The specialist’s search succeeded. The coordinator has inherited a conclusion that it cannot qualify from the message alone.

## 7. The fundamental trade-offs

| Decision | What you gain | What you risk |
| --- | --- | --- |
| Load a complete section up front | Nearby definitions and exceptions travel together. | Unrelated material takes space and can make decisive evidence harder to use. |
| Retrieve details as needed | Shorter initial requests and access to fresh information | The agent has to recognize what it still needs and wait for another lookup. |
| Keep raw history | Exact wording and a record of earlier decisions | Superseded instructions and observations compete with current ones. |
| Summarize old exchanges | Room for the next stage of work | A qualification may disappear while the conclusion survives. |
| Give a specialist a separate context | The specialist can examine extensive material without filling the coordinator’s window. | The handoff determines what the coordinator can verify. |

A useful way to choose is to ask **what would be expensive to recover if we left it out?** A current definition may be one lookup away. The analyst’s reason for making a one-time exception might exist only in an earlier conversation. Those two facts deserve different retention policies.

## 8. How do we know context engineering is working?

Consider two answers to the analyst. “I found no exceptions in the section I read” tells us what the assistant checked. “There are no exceptions” makes a claim about the whole definition. If the next sentence was never retrieved, the first answer can be accurate while the second is wrong.

The same distinction matters in a catalog search. In [one reported example](https://arxiv.org/pdf/2602.07962#page=6), an agent checked the first 100 products in a catalog of more than 200. Zero matches on that page left the rest of the catalog unresolved. A useful search result would include the number examined and whether another page exists. For the analyst, the equivalent might be the boundaries of the returned passage and the effective date of the rule.

That gives us a second kind of evidence to preserve. Alongside the facts that support an answer, keep enough information to tell how far the answer can be trusted. This is a [conclusion drawn from the four reports](../knowledge-synthesis/context-engineering/README.md), with different limits for each source.


Start with a claim whose presence would change the answer. For the analyst, that claim is the exclusion of test accounts.

| Question | Evidence to inspect |
| --- | --- |
| Was the exception available to this analyst? | The authoritative source, revision, access decision and indexed passage |
| Did search return it? | The actual query, filters, candidate passages and final ranking |
| Was it included in the request? | The assembled messages and the exact span containing the exception |
| Did it survive into the relevant call? | Retained messages, summaries and any provider records of edits |
| Did the answer follow it? | The raw response, the displayed answer and a controlled comparison |

The last question is the hardest. A model might correctly exclude test accounts simply because that is a familiar convention. A citation tells you where it pointed. Neither observation establishes what drove its decision.

To test that, create two otherwise identical fictional definitions. Have one explicitly exclude test accounts and the other explicitly include them. Ask the same question against each, then repeat with an ordinary account whose status should stay the same. If the answer changes for the test account and stays stable for the ordinary account, you have evidence that the system responds to the distinction you care about.

Sometimes the trace ends before you can establish what happened. A provider may report how many tool results it cleared without identifying the precise sentence that disappeared. In that case, report the last place you verified the exception and the first place you could no longer find it.

That boundary tells you what to investigate next. It also tells you when the honest answer to “Why did the assistant miss it?” is still “We don’t know.”

---

[Research record, primary sources and reproducible search experiment](../../research/context-engineering/README.md)
