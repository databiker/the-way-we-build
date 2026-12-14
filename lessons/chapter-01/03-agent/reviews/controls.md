# B3 · Assessor controls

Keep these examples away from the reader. For both applications, compare the cited passage with the reasoning and exclude claims grounded only in outside knowledge. Plain language is sufficient.

| Prompt | Plausible miss | Sufficient reasoning |
| --- | --- | --- |
| 1 | “I can tell it’s an agent because the chat can write code.” | “An agent can ask a program to act, look at the result and decide whether to continue or ask for help. The chat box doesn’t tell me which programs it can use.” |
| 2 | “It hasn’t changed anything. Try the same name again.” This leaves the failure unexplored. | “I’ve seen a suggested heading and a failed lookup. I’d check the names in Forms. If the cover has a different spelling, retry that name. If I can’t identify the right file, ask which one to use.” |
| 3 | “It found the heading. The corrected reply proves it changed.” | “It found the old heading, so it can request the replacement if it has a tool allowed to edit that file. I’d reopen the saved cover and look for ‘Order forms’ in the heading.” |

B3a tests the action and result cycle alongside the limits of the interface. B3b requires a check that could change the next move. B3c distinguishes a proposed heading, a successful read, the ability to edit and proof of the saved change. How permission is enforced and whether the whole report works are outside this test.
