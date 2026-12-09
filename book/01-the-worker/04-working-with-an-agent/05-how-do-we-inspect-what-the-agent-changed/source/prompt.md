# Original generation prompt · 01.36

Use case: illustration-story. Create one complete landscape illustrated teaching page for The Way We Build, in the precise watercolor-and-ink storybook visual identity of the supplied original references. Reference 1 is the master identity: warm restrained parchment, dark serif headings, ink-blue explanatory copy, soft worn paper panels, open space, recognizable brown owl and a rolled takeaway scroll. Reference 2 governs clear literal technical comparison and restrained density. Preserve this aesthetic throughout the central teaching area. This is a conceptual paper comparison, never an application screenshot.

Title, large and readable, wrapping if needed: "How do we inspect what the agent changed?"
Subtitle: "Compare the files with the request."

Compose an annotated paper comparison as the dominant central object, with large readable code. Use vertically stacked BEFORE and AFTER paper slips so the code lines can be wide and readable. A smaller left column contains a request card and folder inventory; a curious owl sits at an edge, its gaze directed toward the comparison. Keep scenery restrained at outer corners. Use a warm cream palette, ink blue, tiny sage highlights; no glossy dashboards or vector flowcharts.

Exact left request card:
"The request"
"No extra space when the last name is empty."
"Keep full names."

Exact file inventory below:
"Files to inspect"
"names.py — changed"
"test_names.py — unchanged"

Main paper comparison heading: "Inside display_name"
First slip heading: "Before"
One line of monospaced code:
return first_name + " " + last_name

Second slip heading: "After"
Three lines of monospaced code, with the second indented visibly under the first:
if last_name == "":
    return first_name
return first_name + " " + last_name

Highlight only the first two After lines with a subtle sage wash and a handwritten bracket labeled "Added: empty-name branch". Connect the last line in Before to the identical last line in After with a small ink connector labeled "Unchanged". Preserve exact spelling, quotes, plus signs, colon and indentation. There is no removed line. The conditional return is indented; the final return is back at the same indentation as if. These are function-body excerpts, so do not add a def line or line numbers.

A small separate paper speech tag at the lower left says "Agent: ‘Fixed!’" with a smaller note "A claim to inspect". Do not depict a completed run, passing test badge or Git commit. This is an illustrative proposed edit. The file inventory explicitly leaves the test unchanged.

Bottom rolled parchment takeaway, large: "Read the change. Then check the result."

Make typography and the exact code legible at ordinary GitHub embedded reading size, with generous spacing and enough white space. Avoid dense explanatory prose. No extra invented labels, UI controls, watermarks or photorealistic interface captures.
