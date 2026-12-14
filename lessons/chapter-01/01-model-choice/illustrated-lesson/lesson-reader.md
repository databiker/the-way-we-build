# What I took away

The first thing I’d change is what I do when Copilot gives me a convincing but wrong answer. I’d check whether the model had the clue it needed before I spent time trying other models.

I can now read a name like Claude Sonnet in the menu. GitHub made the app I’m using. Anthropic developed the Claude family, and Sonnet is one of the choices in that family. Changing that choice changes which model I’m asking to write the reply. It tells me very little about what the model got to see.

## How I think it works

During training, software adjusts a lot of numbers inside the model as it practices predicting the next bit of text. When I ask a question, the trained model uses those numbers to estimate which bits, or tokens, could come next given the information in front of it. The first picture made the loop click for me. Once “open” gets picked, the next prediction starts from “You can open.” The model’s own words become part of the context along with my question and whatever else Copilot supplied. Adding a line to my question can change the whole reply without changing the model’s training.

That also explains why I’d want to check a claim like “I read the file.” The model can write those words just as it can write a request for a program to fetch the file. I’d look in the activity details for the passage the program actually returned. Seeing the filename alone would leave me unsure.

## What I’d do differently

Suppose I’m working on a sign-in form. I’d use a fast model to shorten a button label I can check immediately. I’d use Auto or a general-purpose model to talk through ways to improve the form. If pressing Enter submits it twice and two different parts of the code could be responsible, I’d try a model suited to deeper reasoning.

If I’d left out one of the event handlers, I’d supply it and try the same model again first. If the model still couldn’t explain the double submission, I’d give another model the same code. I’d check each proposed fix by pressing Enter and counting the requests. I’d include retries, credits and my own debugging time when deciding which model was worth using again.

## What I’m still unsure about

I understand the three kinds of work in the last picture. If I opened the menu tomorrow and saw several unfamiliar names, I’d still need help spotting which one to try for deeper reasoning. I’d look for that in the linked comparison.
