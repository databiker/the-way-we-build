# What is context?

**Guide ID:** 01.04

**Status:** Illustrated draft

You’re at the station. The 8:10 leaves in two minutes. You ask your AI assistant, “Which train should I take?”

You’ve already saved your ticket in the app. Why is it asking where you’re going?

![The robot sees an 8:10 Local and an 8:40 Express on the timetable. A ticket from the filing cabinet adds the destination, Pine Hill. A route update says only the Local stops there. Now the robot can recommend the 8:10 Local.](01.04-context-window.png)

**Context is the information a model receives for its next reply.** Think of the papers on the green desk. The app puts your question there. It can also include instructions, earlier messages, and information it looks up for you.

Follow the gold flower from the filing cabinet to the ticket. The ticket was in your files all along. Its destination becomes part of the model’s context when the app sends “Pine Hill” along with your question.

## Would you board the 8:10?

Cover the route update. You know where you’re headed and when both trains leave. For all you know, the Express stops at Pine Hill too.

Now uncover the update. *Only the Local stops at Pine Hill.* That one line rules out the Express.

The size of the desk is the **context window**. It limits how much the model can work with at once, measured in [tokens](../../01-models-and-reasoning/04-what-is-a-token/README.md). The reply needs room too. A bigger desk would still leave you standing on the platform if the route update stayed in the drawer.

## Try it on your next question

When an assistant gives you a confident recommendation, ask **“Which line rules out the other option?”** Check the line against the original. If it’s missing, share the relevant passage and ask again.

[Topic overview](../README.md) · [Supporting research](research.md)
