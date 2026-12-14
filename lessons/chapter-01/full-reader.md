## What question does this chapter answer?

When I ask Copilot about our own work, how does it get from that empty box to an answer I can check against our files?

## How I’d walk a colleague through it

Look under the box first. Copilot is the app. You can choose which model generates the reply, how you’ll work together and where the file tools can run. You could have all three set up and still have no evidence that anything has opened your report.

Now put the word *our* into the question. I’d happily ask in chat how companies usually count orders. To find out what our June report says, I’d start a session in the local June folder. I can do that without publishing the folder to GitHub.

Watch what happens if the agent looks for `rule.txt` and comes up empty. It can list the folder, spot the extra **s** in `rules.txt` and try again. That little spelling mistake helped me see what an agent does. The result of one step gives it a reason to take the next one.

Then the chapter slows that sequence down. The model can ask for a file and use the words it gets back. The line about shipping gives the same model something specific to go on. How does it get that line? Copilot’s harness tells the model which tools are available, checks whether a request can go ahead, calls the tool and can pass the result back. The tool opens the file. If I declined the request, there’s no point hunting for a typo yet.

Back at the empty box, I finally see why the folder matters so much. A read could succeed, the quote could be accurate, and I could still give you the wrong answer about June. May has a file with exactly the same name.

## What I’d do differently

I’d check where the tools will run, which copy of June I’ve selected and when the tools need my approval. I’d ask for the exact wording and its location. Then I’d check the successful read in the activity list and compare the reply with the text it returned. Under June’s written rule, an order placed May 31 and shipped June 2 counts in June. If you asked whether the report actually counted it that way, I’d still need to check the report.

## Where I lost the thread

I paused when we picked June and then started looking for `June/rule.txt`. I had to go back to the sentence about moving up a level. The later example of accidentally looking for a second June folder inside the first made it click. If I’m already in June, I’d ask for `rules.txt`.
