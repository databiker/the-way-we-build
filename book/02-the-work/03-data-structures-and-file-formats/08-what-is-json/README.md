# What is JSON?

**Guide ID:** 02.13

**Status:** Illustrated draft

Sam is filling out a return form for the 5 kg box. The form asks for a box ID. Searching the shipping message for `id` turns up three numbers. Which one belongs on the form?

![The order object has a blue id of 42 and a boxes array. Inside it, one object pairs the gold id 81 with 2 kg and another pairs 67 with 5 kg. The table repeats order 42 on both rows and gives each box its own ID and weight.](02.13-json.png)

**JSON** stands for [JavaScript Object Notation](https://www.rfc-editor.org/rfc/rfc8259.html#section-1). It’s a text format for sharing data. A single field can hold a whole list of records.

Start with the outermost braces `{ }`. They enclose one [**object**](https://www.rfc-editor.org/rfc/rfc8259.html#section-4), a group of named fields. Here it represents the order. In the blue field, `"id"` is the name and `42` is its value. The colon separates them.

Now look at `"boxes"`. Its value starts with `[` and ends with `]`. That’s an [**array**](https://www.rfc-editor.org/rfc/rfc8259.html#section-5), an ordered list. The shop put two more objects inside it, one for each box. This is what **nesting** looks like.

Find `"kg": 5`. Stay inside that box’s braces and read the gold field. **Sam should enter `67`.** All three fields can be called `id` because each belongs to a different object.

## Where did the braces go?

On the tag, we gave [each box its own row](https://learn.microsoft.com/en-us/powerquery-m/table-expandlistcolumn#about). Both rows carry `42` because both boxes belong to that order. The [column names](https://learn.microsoft.com/en-us/powerquery-m/table-expandrecordcolumn#about) now tell you what the braces helped you see. One `id` became **Order ID** and the other two went into **Box ID**.

Suppose tomorrow’s message lists the boxes in reverse order. A rule that takes the second box’s ID now picks `81`. Find the object with `"kg": 5` and you still get `67`. **The box moved in the list. Its ID and weight stayed together.**

[Topic overview](../README.md) · [Supporting research](research.md)
