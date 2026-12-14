# What is a harness?

The harness is the software around the model that runs a session. It prepares the model’s input, describes available tools, applies permission rules, routes permitted actions and can return results for a later response. It operates both before and after a reply. It is a role played by software and can span several components. GitHub supplies this coordination in Copilot. A model developer can be a different company. [A, E, F]

Separate what a person asks for from what the model proposes. A tool request can specify the operation and filename. The harness applies the rules, asking a person for approval where required. It can then call a file tool in the selected environment. The tool does the reading. The harness can pass the resulting text or error back with the next input. Some requests need no tool at all. [A, E, F]

If permission is refused, that call cannot supply the file contents. A denial can still inform the next response. Permission to try does not guarantee the file exists or can be opened. Check a failed lookup against the actual path. If text does come back, a separate question remains about what was sent on and used. [A, F, T]

[Evidence and limits](research.md)
