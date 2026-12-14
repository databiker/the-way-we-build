## Application

I’d treat yesterday’s reply as a record of yesterday’s conversation. The file changed this morning, so I’d ask for a fresh read. “Where would I start?” gives that advice for a report revised overnight.

Before sending, I’d check three things from “Before you hit Go.”

- **Location.** “This computer” is where the tools can run. I’d check that this is the computer with the revised file.
- **Folder and copy.** I’d check “Start session in” and, if shown, “Workspace” for the copy the team updated. If I’m in the folder containing Returns, I’d use `Returns/rules.txt`. If I’m already inside Returns, I’d use `rules.txt`. “Where did the read stop?” explains how the wrong starting point can send a tool looking for a folder inside itself.
- **Approval.** “Interactive” tells me we can work back and forth. I’d open “Tool permissions” and select “Ask every time” so I can approve each request.

With Returns selected, I’d ask, “Please read `rules.txt` again now. What does today’s rule say about counting exchanges as returns? Quote the exact line and show me the path you read.” I’d check the requested action and path before approving it.

I’d compare the successful read in the activity list with the reply. Given that it’s today’s file, I can confirm the tool returned “Exclude exchanges.” Copilot quoted that line accurately. It contradicts yesterday’s advice about counting exchanges as returns.

I can’t tell from that one line whether another part of the file qualifies the rule, whether the model relied on the tool result to produce its reply, or whether the team’s report actually excludes exchanges. “Has it seen my files?” limits what I can confirm to the text I can see. “Where did the read stop?” distinguishes returning text from the model using it. “Whose name is under the box?” leaves a separate question about whether the report follows its written rule.

I used no outside knowledge. The revision date, successful read and reply come from the scenario.

## Changed condition

The model could have received a notice that the read was blocked. This attempt supplied no text from today’s file. I can’t tell where “Exclude exchanges” came from, even though it sounds like a direct quote.

I’d check the activity list and the approval decision first. “Permission denied” alone doesn’t tell me whether I declined a prompt or the tool ran and encountered a restriction. I’d confirm the intended path and copy, keep “Ask every time” selected and, if the read is allowed, request a fresh read and approve it. If access stays blocked, I’d open today’s file myself if I have access or ask a teammate who can read it to confirm the wording and location. Until then, I’d report that today’s rule is unverified.

“Where did the read stop?” explains what a blocked request can tell the model and why to check the approval decision first. “What is a harness?” separates the permission check from the tool’s attempt to open a file. “Has it seen my files?” tells me to check the successful read, path and returned text. “Where would I start?” explains why yesterday’s conversation can’t settle a question about a revised file.

The chapter doesn’t define the exact message “Permission denied.” I’m drawing on general file-access knowledge for the possibility that a tool could encounter a restriction after it starts. Asking a teammate is my own fallback.
