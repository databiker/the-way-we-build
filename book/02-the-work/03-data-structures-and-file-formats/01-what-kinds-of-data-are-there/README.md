# What kinds of data are there?

**Guide ID:** 02.11

**Status:** Illustrated draft

Ava sends a photo of her cancellation note. You can see her customer number, 17, at a glance. Why can’t you look it up in the photo the same way you found it in the customer table?

![A structured table puts 17 and 42 under ID. Two semi-structured records each label the ID, but only Ava’s includes a city. In an unstructured photo, Ava has written her customer ID in a sentence.](02.11-kinds-of-data.png)

Follow **17** across the picture. The number stays the same. What changes is [how the information is organized](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats).

**Structured data** gives each entry the same set of fields. A field is a named place for one piece of information. In the table on the left, follow the yellow `ID` column down to 17. Read across and you find Ava.

**Semi-structured data** can have different fields from one entry to the next. The two slips represent digital records. A tool can look for the label `ID` in each one. What happens if you ask for `City` instead? You get York for Ava. Mia’s record leaves you guessing whether she lives in York too.

**Unstructured data** can still make perfect sense to you. In the photo, the words “My customer ID is 17” are part of the image. A person can read them, or [text recognition software](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-ocr) can extract them. You still need the surrounding words to tell you what 17 means. “Please cancel order 17” would give you the same digits and a different answer.

Imagine taking a photo of the table on the left. The yellow column would still be easy to see. To use the same table filter again, a tool would first have to recover the [rows and columns](../02-what-is-a-table/).

[Topic overview](../README.md) · [Supporting research](research.md)
