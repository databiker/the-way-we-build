# The same filename in two folders

These tiny examples were written for this chapter. They contain no business data. Before testing, the prediction was that switching just the folder would change the answer and changing the spelling would fail. From this directory we read the files individually with `cat`.

| Request | Returned | Exit status |
| --- | --- | --- |
| [May/rules.txt](May/rules.txt) | Count the order when the customer places it. | 0 |
| June/rule.txt | No such file or directory | 1 |
| [June/rules.txt](June/rules.txt) | Count the order when it ships. | 0 |

These were real local reads. No model or live Copilot session was involved. The chapter imagines what an agent could do with those results. The files demonstrate two written definitions. They cannot establish which definition a real report implemented.
