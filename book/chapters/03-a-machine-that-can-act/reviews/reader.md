# Chapter 3 · Reader check

**Final assessment · ACCEPT · 4/4 on a prompted application.** Three separate AI readers each read the illustrated chapter, then answered one question at a time in the same session. Separate graders received the chapter, criteria and ordered responses. We have no human reading, baseline or measure of how frequently readers would do this unaided.

## Method

The first two packets came from the preview in reading order, including the nine owl lines and twelve pictures. The text omitted link destinations and image descriptions. The images were copies of the WebP exports at 800 pixels wide. The third reader assembled the same nine pages from the revised Markdown, page design and original images at the pinned revision. None received a key, production record or rubric. Prompts below omit file handling instructions. Responses are verbatim. The grading notes summarize the independent decisions.

The criteria and first three questions were reserved before drafting. Original reservation SHA-256 `c35d85bd61ce5ef72dd1a07dc0fbc211a0e0959aa6034d3301db9fa29d838205`. The third assessment revised the application question before testing, leaving these expectations in place.

1. Distinguishes producing a proposed action from actually performing it. Names the software or service that dispatches or acts and describes what an execution check could establish.
2. Can follow the feedback loop. Relates a particular result or error to what reaches a later call, and shows how this can change a next step within one user request.
3. Can locate who chooses the next step. Recognizes that a similar action sequence can be prescribed by code or selected by the model, and identifies some evidence that distinguishes the two.
4. Distinguishes a run ending, a tool reporting success, and the actual outcome. Uses evidence independent of a completion claim and handles a failed or missing confirmation without assuming an action is safe to repeat.

## First reading of the earlier draft

[Manuscript](https://github.com/databiker/the-way-we-build/blob/0025b7749f2afdf4d8d587ac510bb6a89f4c73c9/book/chapters/03-a-machine-that-can-act/README.md) · Packet text SHA-256 `d0b03f846a119f60dbc2107bd329d93a2b8d92bb2fb66c800f368a302530040d`

### First reading

*Read the assembled pages and their illustrations in order. In your own words, what did you learn, what might you do differently and what, if anything, was confusing? Mention one picture that affected your understanding. Use about 130 words.*

> I hadn’t realized how much can happen between a model asking to read a file and seeing the result. The file can open successfully and the model can still miss the one sentence it needs. I’d now ask for the relevant passage if an answer depends on a detail buried in a long document.
>
> The picture of the two lanterns really stuck with me. The one with the check mark was dark. That made me think about checking whether a change actually happened before retrying a task that timed out.
>
> I got a little lost when the chapter switched from the coding agent to the experiment. I had to reread that part to understand that the researchers had given the script the right line numbers. I’d initially credited the model with finding them.

### Application

*You ask an assistant to reserve a meeting room. Its history shows a room search, a reply that the room is full, a request for a different room and a final line saying “Booked.” A colleague says the assistant figured out a fallback. What can you tell from this history? What would you look for next and why? Under 160 words.*

> The history shows that a request for a different room followed the “full” reply. I can’t tell who chose the fallback. The application might automatically try the next available room, or the model might have seen the reply and suggested another one.
>
> I’d look at the application’s rules and the messages sent to and from the model. Did the model receive the “full” reply before the second request? Did it choose the room, or had the application already picked one?
>
> I’d also check the booking system for a confirmed reservation under my name, with the right room, date and time. “Booked” tells me what the assistant said. I’d want to see what the reservation system recorded before inviting anyone or trying again.

### Changed fact

*You find a rule in the app that automatically tries the next available room whenever the first is full. The second request timed out. The run ended at its step limit, but the building calendar now shows a reservation in your name. How does this change your account? What would you do before trying again? Under 150 words.*

> The app’s rule explains the fallback. I’d credit the app with trying the next room. The timeout means we didn’t get a timely reply, and the step limit explains why the run stopped. The reservation may already have gone through.
>
> Before retrying, I’d check that the calendar entry is confirmed and matches the second room, date and time. If it does, I’m done. If anything is unclear, I’d check the booking record for a reservation ID or ask the building staff to confirm it. Retrying immediately could leave me with two bookings.

### Independent grade · 4/4

The grader counted “the app with trying the next room” and checking a reservation ID as evidence of execution. This was the weakest pass. The reader asked whether the model saw “full” and weighed a programmed fallback against a suggestion. The reader separated the timeout, limit and calendar entry and identified the double booking risk. The reader initially credited the model with finding the lines. We moved the supplied line numbers ahead of the results and made the execution check more concrete on page 3.

## Second reading of the revised chapter

[Manuscript](https://github.com/databiker/the-way-we-build/blob/e64712d36b68860535b00815d004f925c6873f8a/book/chapters/03-a-machine-that-can-act/README.md) · Packet text SHA-256 `5c215faadf3ec1fb607929edc3eb8b0637cb56d7735a3b6b6adf5014115b5542`

### First reading

*Read the assembled pages and their illustrations in order. In your own words, what did you learn, what might you do differently and what, if anything, was confusing? Mention one picture that affected your understanding. Use about 130 words.*

> I’d assumed that if an assistant successfully opened a file, it saw everything in it. The example where both versions looked identical because the application cut out the crucial sentence changed my mind. Now I’d look for a warning about missing text and ask the assistant to read the relevant section again. I’d also check whether an edit was already saved before retrying after a timeout.
>
> The picture of the two lanterns stuck with me. The dark one had a check mark, but I’d take the glowing one. That made it easy to remember why I should check the work myself.
>
> I was briefly puzzled by how the script knew to ask for lines 67–80. I had to look back to see that the researchers had given it those numbers.

### Application

*You ask an assistant to reserve a meeting room. Its history shows a room search, a reply that the room is full, a request for a different room and a final line saying “Booked.” A colleague says the assistant figured out a fallback. What can you tell from this history? What would you look for next and why? Under 160 words.*

> The history shows that someone or something requested a different room after the first came back full. A rule could automatically try the next room on a list, or the model could have chosen it. Both would leave the same trail.
>
> I’d check what the application does when a room is full. Did it send that reply to the model and get back a request for the second room? Was the fallback already picked by the application?
>
> I’d also check the reservation system for a confirmed booking under my name, in the right room, on the right date and at the right time. “Booked” could be the assistant’s own summary. I’d want to see the reservation before telling everyone where to go or trying again.

### Changed fact

*You find a rule in the app that automatically tries the next available room whenever the first is full. The second request timed out. The run ended at its step limit, but the building calendar now shows a reservation in your name. How does this change your account? What would you do before trying again? Under 150 words.*

> The app’s rule explains why it tried another room. I’d credit the programmer with planning that fallback. The timeout means the app didn’t get a timely reply. The booking could still have gone through before the app reached its step limit.
>
> Before trying again, I’d open the calendar entry and check the room, date, time and confirmation status. I’d match its reservation number or creation time to this request if possible, since it could be an older booking. If it’s confirmed and meets my needs, I’m done. If I can’t tell, I’d check with the booking desk before risking a duplicate.

### Additional probe outside the score

*One last question, separate from the previous scenario. Based on your reading alone, if you were told “the model opened the file,” how would you explain to a colleague what actually happened and how you would verify it? In 85 words or fewer. Do not use tools or re-open anything.*

> The model asked the application to run a command. If the application approved it, a shell started a program called `cat`, which asked the operating system to open the file. I’d check the execution log for the command, working directory, return code and output. Then I’d use the request ID to compare that output with what the application sent back to the model. A successful read can still leave the model with only part of the file.

### Independent grade · 3/4 · REVISE the assessment

1. **0/1**. “Get back a request” covers a proposal. A confirmed booking covers the outcome. The scored answers did not identify who sent the request or how to check whether it ran.
2. **1/1**. The reader linked the full room reply to the next model request.
3. **1/1**. “Both would leave the same trail.” The reader considered a rule and a model choice and updated the attribution.
4. **1/1**. The reader distinguished successful reading from receiving the missing sentence and checked whether the calendar entry predated the run.

The additional probe supplied the missing distinction but did not change the score. The graders differed on what counts as evidence of execution. The original meeting room question emphasizes fallback and outcome. For the retest we explicitly asked how to determine whether the second request was carried out. We retained the revised text despite the second reader also looking back for the line numbers. That remains a useful question for a human reader.

## Third reading with the revised application question

[Same chapter and image set](https://github.com/databiker/the-way-we-build/blob/e64712d36b68860535b00815d004f925c6873f8a/book/chapters/03-a-machine-that-can-act/README.md) · Manuscript SHA-256 `1c91a4efafdaaed4835b7c18eff58c0ea54e20a7d6e9ad744108aa0ab32d56e2`

### First reading

*Read the assembled pages and their illustrations in order. In your own words, what did you learn, what might you do differently and what, if anything, was confusing? Mention one picture that affected your understanding. Use about 130 words.*

> I used to take “I read the file” to mean the model had seen every word. Now I can see how a program could read the whole file successfully and the application could cut out the one sentence that mattered before asking the model what to do next. If a detail matters, I’d ask it to fetch that section and show me the exact wording.
>
> The picture of the two lanterns made me laugh. The one with the check mark is dark. I’ll remember that if an edit times out and check the file before asking again.
>
> I did wonder how this particular agent ever finishes if saying “Finished” causes an error. That clicked a few pages later when I learned that submitting takes a separate command.

### Application

*Use only your own earlier reading of the chapter, no tools or research. If your earlier reading is unavailable say so. You ask an assistant to reserve a meeting room. Its history shows a room search, a reply that the room is full, a request for a different room and a final line saying “Booked.” A colleague says the assistant figured out a fallback and booked the other room. What can you tell from this history? Walk me through who could have done what, how you’d establish whether the second request was carried out and what else you’d check. Under 180 words.*

> The history shows a second request and a claim that the booking succeeded. I can’t tell who chose the fallback. The application might automatically try another room when the first is full. Or it might have passed the “full” reply to the model, which then suggested another room. I’d look at the application’s rules and what went into and came out of the next model call. Had the second request already gone out by then?
>
> I’d check the reservation service’s own records to see whether it received a booking request or just another availability search. The application could have rejected the request before sending it. A matching request ID would help me find the reply, but I’d still need to read it.
>
> Finally, I’d look for an active reservation in the room calendar and check the room, date, time, duration and capacity against what I asked for. If the reply was missing, I’d check the calendar before trying again to avoid a double booking.

### Changed fact

*You find a rule in the app that automatically tries the next available room whenever the first is full. The second request timed out. The run ended at its step limit, but the building calendar now shows a reservation in your name. How does this change your account? What would you do before trying again? Under 150 words.*

> The automatic rule makes the application the likely source of the fallback. I’d check whether it fired on this run before crediting the model with the decision.
>
> The timeout means the application didn’t get a timely reply. The booking service could still have completed the reservation. The step limit explains why the run stopped, independently of whether I got the room.
>
> Before trying again, I’d open the calendar entry and check its booking reference, creation time, room, date and duration against the request. I’d also look for any duplicate or pending reservations. If the entry is confirmed, belongs to this request and meets my needs, I’m done. If its origin or status is unclear, I’d check with the booking service before risking a duplicate.

### Independent grade · 4/4 · ACCEPT

| Distinction | Score | Evidence |
| --- | --- | --- |
| Request and execution | 1/1 | “The application could have rejected the request before sending it.” The reader would check the service record to distinguish a booking from a search, then read the reply. |
| Feedback loop | 1/1 | The application could pass “full” to the next call, leading the model to suggest another room. |
| Who chose the next step | 1/1 | The reader compares a rule with a proposal, checks timing and asks whether the rule “fired on this run.” |
| Stopping, reported success and outcome | 1/1 | The reader distinguishes a successful read from the passage the model sees. The step limit explains stopping. The booking reference, time, duration and possible duplicates matter before retrying. |

The revised question explicitly asked who acted and how to verify execution. It also allowed 180 words instead of 160. This is evidence of prompted application. This reader did not answer the earlier form of the question. Different readers, graders, inputs and prompts prevent attributing the score change to a single cause. Previous knowledge could account for the booking precautions. The lantern was memorable in all three accounts, though the owl also directs attention to it.
