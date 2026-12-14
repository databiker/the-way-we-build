## Application

I ask who covers Saturday. The harness sends the model my question, the relevant instructions and a description of the reading tool. The model asks the harness to use that tool and supplies the name of the Shifts file. The harness checks the permission rules and asks me for approval. I approve, so the harness calls the tool. The tool tries to open the file and reports back to the harness.

If the tool returns a name, the harness can include it in the next call to the model. The model could then tell me who covers Saturday. Seeing the name in the tool result alone doesn’t tell me whether the harness passed it on or whether the model used it.

If the tool reports “file not found,” the harness could pass that error to the model. The model could tell me it couldn’t find the schedule. I’d check which folder the tool started in and whether the requested path makes sense from there. For example, the path might repeat a folder the tool is already in.

The opening paragraphs beginning “Before a reply,” “In the reply” and “After the reply” describe the sequence. Under “Where did the read stop?”, “Text returned” explains why the result alone leaves the model’s use of it uncertain, and “File missing” suggests checking the starting folder.

I used no outside knowledge. Passing the error back and the possible replies are inferences from the lesson’s description of how the harness can return a tool result to the model.

## Changed condition

When I refuse, the harness stops the request at the permission check. It never calls the reading tool. The model might get a notice that the request was blocked, but this attempt supplies no name or other text from the Shifts file. I’d check the approval decision first, before trying a different filename.

The “Approval declined” paragraph under “Where did the read stop?” explains all three points. I used no outside knowledge.
