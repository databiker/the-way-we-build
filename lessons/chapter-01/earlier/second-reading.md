I think the chapter answers “When I ask Copilot about our June report, how does it get from that empty box to an answer I can check?”

I’d start by pointing out the three choices under the box. We’ve opened the Copilot app. We can choose which model generates a reply, how closely we work with Copilot, and where its tools run. Seeing “This computer” still leaves us guessing whether anything has opened our report.

That’s where the shift from “When do companies usually count an order?” to “When do we?” matters. We could talk through the first question in chat. For the second, we can start an agent session in our local June folder without publishing it to GitHub.

The missing **s** is how I’d explain an agent to a colleague. You ask one question. Behind the scenes, a failed attempt to open `rule.txt` can lead to a directory listing, which gives the agent a reason to try `rules.txt`. Each result can change what happens next.

Then we go back through that little story to see who did what. The model can generate a request to list files. The harness checks whether that’s allowed, calls the tool if it can, and can give the model the listing on its next turn. That’s also how the sentence about shipping can reach the model. Once it has that sentence, the same model can give a much more specific answer. If I decline the read, there’s no point looking for another spelling.

By the end I’d check the environment, the folder and working copy, and the tool permissions before sending anything. I’d been assuming “Interactive” meant I’d get asked before each step. The May and June picture made the folder check stick. A perfectly successful read of `rules.txt` could put the same order in May instead of June. I’d ask for the exact wording and path, then check both against the read in the activity list. If we wanted to know whether the report actually followed the rule, I’d check how it handled that May 31 order shipped June 2.

I paused at the first `June/rule.txt` picture. I thought we were already inside June, so I wondered why we were going into June again. The paragraph below explained that we’d moved up a level. The later example of accidentally looking for a second June folder made it click.
