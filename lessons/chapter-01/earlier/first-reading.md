How do I get from an empty Copilot box to an answer I can check about our own report?

I’d start by showing you the choices under the box. We’re in the Copilot app. We can pick which model generates a reply, how we’ll work together and where tools can run. Even with our folder’s name on the screen, we still don’t know whether Copilot has opened a single file.

The word “our” changes what I’d do next. We could chat about how companies count orders. For our June report I’d start a session in the local June folder. We can do that without publishing the folder to GitHub.

The missing “s” is where I understood what an agent does. A failed attempt to read `rule.txt` gives it a reason to list the files. Now it can try `rules.txt`. The next two sections take that little story apart. The model can propose the next step. The harness checks whether it’s allowed, calls the tool if it can and can give the result back to the model. That’s how a line about shipping can become part of what the same model knows for this question.

I did stop at `June/rules.txt`. I thought we’d already opened June, so I wondered where the second June came from. The file-missing example cleared that up. I’d have liked to know where the first attempt started.

Back at the box, I’d check the working copy and tool permissions separately from the mode. I’d catch that May is selected. Both folders have a perfectly good `rules.txt`, and a successful read in May could still give us the wrong answer for June.

I’d switch to June, ask for the exact line and its location, then check the path and returned text in the activity list. Under the written rule, the May 31 order shipped June 2 belongs in June. If you asked whether the report actually counted it there, I’d still want to look up the order.
