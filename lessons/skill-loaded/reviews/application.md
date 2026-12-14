# Applying the lesson

[First response](../illustrated-lesson/lesson-reader.md) · [Exact prompts](evals.json)

## Second response

The model could see my request alongside the catalogue entry for `invoice-review`. Its description fits the task, so the model could select it before reading the full `SKILL.md`. Loading would make the installed instructions available to the model. Other files and scripts could stay in the folder until needed. The lesson explains that “the name and description help it choose” and “extra files and scripts can stay in the folder until needed” (“What did Copilot load?”).

If the harness offered a Ledger Help search tool, the model could request a search for “copy rate from named sheet.” The harness would check whether to allow it. If allowed, the tool would perform the search. The harness could then pass a returned passage to the model on its next call (“Who actually did the search?”, steps 1–4). The skill itself grants no tool access.

**The public instructions are a plausible explanation for the search.** The order of the entries cannot establish causation. The installed instructions might differ, another instruction might apply, or the model might have chosen the search independently. As the lesson puts it, “The activity excerpt stops at the query. It leaves the result unknown” (“How far can you trace the answer?”). I can’t tell whether the search succeeded, what it returned, whether the model received a result, or whether that result influenced its answer.

**I’d publish only that the log shows the skill loaded and records a Ledger Help query about copying a rate from a named sheet.** Both substantive questions remain open.

- For Ledger’s capability, I’d look for a Ledger Help passage that explicitly covers named sheets and tax rates.
- For yesterday’s invoice, I’d inspect the versions of the invoice calculation and Rates sheet used that day, trace any overrides, and look for a record confirming both the 7% value and its source. A displayed 7% alone wouldn’t establish where it came from.

The lesson gives the distinction in “How far can you trace the answer?” — “Documentation can tell you what the software allows” and “To confirm what happened on a particular day, look for a record of that run.”

**For a confirmed selection failure**, I’d check that the skill was available and its description matched the request. **For a blocked search**, I’d check the tool connection and permissions. Those checks come from “What would you change next time?” The excerpt shows the skill loaded and gives no evidence of a blocked search.

I used no outside sources. The suggested Ledger records and possible overrides are examples of what I’d look for, not claims about features or records the fictional app actually provides.

## Third response

**I’d publish that Ledger supports copying a tax rate from a named sheet and allows an invoice to replace that rate before calculating tax.** Both claims are directly supported by the returned Ledger Help passage. Whether yesterday’s invoice actually used 7% from Rates remains unknown. Even if the invoice shows 7%, an override could have supplied the same value.

The result is now visible. We still don’t know whether the harness passed it to the model or whether it influenced the answer. The lesson’s “How far can you trace the answer?” distinguishes the returned passage, the next model input and the final answer. It notes that “even a match leaves open whether the passage changed the answer.”

**Standing instruction for every review**

> Show the source passage, calculation or record supporting each conclusion. Distinguish what the product allows from what actually happened. Identify unresolved questions and the evidence needed to settle them.

**Instruction for this review**

> Inspect yesterday’s invoice and the version of Rates available when tax was calculated. Trace where the rate came from, check for any replacement before calculation, and find a record confirming the rate and source actually used. Keep the investigation read-only. If the records cannot establish both, report each unresolved point separately.

This follows “What would you change next time?”, which recommends keeping recurring evidence requirements in the shared procedure and putting the specific question and files in the current request.

**Across repeated reviews, I’d count** supported conclusions, unsupported conclusions and correct requests for more evidence. I’d include cases where the available records cannot settle the question and check whether the agent appropriately leaves them open. The lesson explicitly recommends those three outcomes and cautions that “more searches alone won’t tell you whether the work improved.”

I used no outside knowledge. The suggested historical records are evidence I’d seek, and their availability in Ledger remains unknown.
