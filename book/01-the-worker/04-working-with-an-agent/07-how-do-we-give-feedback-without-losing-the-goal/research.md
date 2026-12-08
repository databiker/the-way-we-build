# Research · How do we give feedback without losing the goal?

[Guide 01.38](README.md)

## Focused feedback and recovery

**Finding.** Microsoft recommends a follow-up for useful completed work with a specific mismatch; it should include observed behavior, expected result, boundaries and verification. For repeated failure, diagnose before retrying. The guide's bounded name-display message applies that practice; it is our constructed recommendation, not a measured effectiveness claim or an observed agent response.

**Evidence.** Microsoft, [Get an agent back on track](https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track), page dated 2026-12-02, verified 2026-12-08. Locators: “Assess the current state,” “Correct a completed response” → “Send a focused follow-up,” and “Diagnose repeated failures.” Applicable surface: current documented Copilot harness, Chat view or Agents window. The actual page was opened; source snippets were not used as verification.

**Limit.** Guidance does not guarantee that a model will follow feedback, that a repair will succeed, or that the selected checks cover all names. No empirical performance claim is made. The first repair remains the final assignment's scope.

## Context and saved work

**Finding.** The same Microsoft page's “Reset conversation context” states that a new chat lacks other chats' history while saved files remain; “Redirect a running request” states that stopping does not undo completed actions. Thus our recommendation is to preserve decisions and failure evidence in a fresh prompt and inspect existing changes.

**Limit.** This guide does not teach checkpoint restoration, compaction, branching or interface-specific steering controls. Those actions have different effects and would need their own setup and review. No current interface capture is necessary for this conceptual feedback example.

## Worked expectations and progression

**Evidence.** Accepted guide 01.37 at [context revision d3b82cc](https://github.com/databiker/the-way-we-build/blob/d3b82cc3966bf6725c72a917c78f50dff8548611/book/01-the-worker/04-working-with-an-agent/06-how-do-we-know-the-result-is-correct/README.md) actually supplies `display_name`, both expected outputs and the failing original empty-name case. Accepted 01.36 at that same revision explains inspecting the proposed two-line fix; 01.09 supplies the read-only Copilot practice. These files were read from that exact local snapshot, not inferred from the pending main outlines.

**Finding.** For the supplied original joining function, `display_name("Ada", "")` yields `"Ada "` and the full-name case yields `"Ada Lovelace"`. The table in this guide describes a hypothetical incomplete repair with the same mismatch; it is explicitly constructed. The original outcome determines expected answers independently of the implementation. The nickname branch is a new illustrative requirement, with no agreed behavior supplied.

**Boundary.** No Copilot correction turn has been performed. No runnable repair practice is introduced here; the first assignment owns that activity. The guide teaches interpreting evidence and composing feedback using established expectations. Pending main outlines are not evidence of previously executed practice.
