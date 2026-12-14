# Additional test of repeatability

The author added the following separate prompt when the reader clarified the goal. Ask it after the three reserved prompts. Keep its finding separate from their score.

> You are setting up one agent to perform a recurring type of engineering work. What stays fixed, what must change for each work order and what must the harness verify? How would you decide whether it is reliable across work orders?

Look for standing rules and fresh inputs, evidence of the actual outcome, clear handling of missing inputs, and a distinction between repeating identical work and varying the orders. A claim of production reliability from the three illustrative reviews would be unsupported.

Also ask the reader to distinguish timing, placement and priority, describe what a coding agent gets on the first and later calls and identify how to reduce irrelevant context.

## Reader response

## What I’d keep fixed

Suppose the agent fixes bugs in a CSV importer. I’d give it a standing procedure. Reproduce the reported failure, stay within the authorized scope, add a regression test, run the importer suite and report any checks it couldn’t complete. If the expected behavior is missing or contradictory, ask for clarification before changing code. I’d keep shared repository rules short and load importer-specific conventions when the task touches the importer.

## What changes with each work order

Each run needs its own failing input, expected result, target revision, allowed changes and acceptance criteria. For one order, the importer must preserve a comma inside a quoted field. For another, it must reject an unterminated quote. I’d start each order with fresh working state so the previous example, decisions and test results can’t silently become requirements for this one.

## What reaches the model

At setup, the harness discovers instructions, tools and skills. It might initially know only a skill’s name and description. On the first call, the model can receive applicable rules, the work order, selected history, tool descriptions, attachments and any code retrieved in advance. A searchable repository or a visible file path doesn’t mean the model has read the code.

The model can answer or request a tool. The harness runs the tool and chooses what to include in the next call. Later calls might contain the parser, a failing assertion, the current diff and selected earlier decisions. I’d inspect the first request and the request just before the edit to see whether the necessary evidence arrived. A log saying a file was discovered doesn’t establish that its contents arrived. A request showing those contents doesn’t establish that the model used them.

## Timing, placement and priority

- **Timing** concerns when evidence becomes available. The restriction on which files may change must arrive before the edit. The result of running the regression test can guide the next change.
- **Placement** concerns where information appears within a single request. I’d try keeping the expected result beside the failing input and compare runs with the same information placed elsewhere. A model can overlook a detail even when it fits.
- **Priority** determines which instruction governs a conflict. I’d check the harness’s rules and resolve conflicting guidance at its source. Loading an instruction last doesn’t automatically give it precedence.

## What I’d cut

I’d keep the exact work order, active constraints, unresolved decisions and references to current files. I’d retrieve the relevant parser function and nearby tests, keep the failing assertion with enough surrounding output to interpret it, and save a way to reopen the full log. I’d summarize completed attempts and remove stale diffs, duplicate logs and unrelated history. After each tool result I’d recalculate the space left for a response. I’d also check that any summary preserved exceptions such as “change the parser only”.

## What the harness should verify

Before editing, check that the required example, expected result and target revision are available. On a valid order, verify the regression test fails for the reported reason on the original code, passes after the fix and the importer suite still passes. Compare the actual diff with the allowed scope. For a retry, confirm there is still only one correct fix and no duplicate test. Send questions requiring judgment, such as whether a change preserves an undocumented compatibility promise, to a reviewer with the diff and test evidence.

## How I’d judge reliability

I’d repeat the same order from a clean starting point to measure consistency. Then I’d vary the orders across ordinary bugs, edge cases, conflicting requirements and missing inputs. I’d include pairs where changing just one requirement must change the result. I’d also run different orders in sequence to catch accidental carryover.

For valid orders, I’d count the fraction that passed every required check on the first attempt without human correction. For incomplete orders, I’d separately count the fraction where the agent stopped before editing and identified the missing information. I’d report counts by case type so many easy successes couldn’t hide a recurring failure on an edge case. I’d agree on acceptable rates and any disqualifying failures before evaluating the results.

For failures, I’d keep the work order, input sources, actual requests, tool results, diff and check outcomes. I’d change one suspected cause at a time, predict what should improve and rerun the affected cases and the wider set. One passing example only tells me that one result met its checks.
