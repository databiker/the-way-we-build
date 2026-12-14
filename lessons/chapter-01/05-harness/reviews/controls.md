# B5 assessment controls

These examples check the key. They are separate from reader evidence. Accept equivalent wording and grade each phase on its own. For applications, check the cited passage and exclude claims supported only by prior knowledge.

| Phase | Shallow answer to reject | Evidence that passes |
| --- | --- | --- |
| 1 | “It sends my question to the model.” | The harness prepares input and tool descriptions, then handles any action the model proposes. |
| 2 | “I approved it, so the model opened Shifts and used the name.” | I ask about Saturday. The model requests Shifts. The harness checks my approval, calls a file tool and may send its result back. A returned name alone proves neither forwarding nor use. A failed read could send back an error, so check the file path. |
| 3 | “No name means the path is wrong.” | The harness stops this call before the read. Check the permission decision. A refusal can be passed back, while this call supplies no file text. |

B5a tests coordination across a reply. B5b follows responsibility through the read and its stop point. B5c distinguishes the effects of success, lookup failure and refusal.
