# What is a data type?

**Guide ID:** 02.21

**Status:** Illustrated draft

A customer gives you the ID `01022026`. After an import, the report shows `1022026`. Where did the first zero go?

![Three arrows lead from 01022026 to text that keeps all eight digits, the whole number 1,022,026 and the date 1 February 2026 when read day first. A separate note explains that null can mark a missing value.](02.21-data-type.png)

A column’s **data type** tells you what kind of value it can hold and [what you can do with it](https://learn.microsoft.com/en-us/power-query/data-types). Follow the arrows from the tag. Each one answers a different question.

- **Which customer?** Keep `CustomerId` as text so you can match every character, including the first zero.
- **How many?** If these digits count items, [converting them to a number](https://learn.microsoft.com/en-us/powerquery-m/number-fromtext) gives 1,022,026. You can add that quantity to another delivery. The number alone can’t tell you how many zeros came first.
- **When?** If the supplier writes two digits for the day, two for the month and four for the year, read `01 02 2026` as 1 February. [Reverse the day and month convention](https://learn.microsoft.com/en-us/powerquery-m/date-fromtext) and the same delivery lands in January’s report.

## What should you check?

Try `31022026`. It has eight digits, but February has no 31st. Flag it for the supplier if it’s a delivery date. It could still be a perfectly good customer code.

A missing date is a different case. If the column allows it, [`null`](https://learn.microsoft.com/en-us/powerquery-m/m-spec-values#null) can mean the date is unknown. Keep an impossible date visible for investigation so it doesn’t disappear among the unknowns.

For the missing zero, go back to the original tag. **Keep the ID as text from the start.** Can that ID pick out exactly one row in the customer table? That’s the question behind a [key](../05-what-is-a-key/).

[Topic overview](../README.md) · [Supporting research](research.md)
