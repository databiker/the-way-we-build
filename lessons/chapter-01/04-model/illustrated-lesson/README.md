# What is a model?

The **language model** is the part that generates a response from what it learned during training and what it receives now.

During training, software adjusts a vast set of numbers inside the model as it learns patterns in language and code. When the model responds, it uses those patterns to predict small pieces of text called **tokens**. A token might be a word or part of one. Each piece it generates becomes part of what it can use to generate the next.

Those pieces can form an explanation. They can also form a request that software knows how to carry out, such as “list the files in June.”

The information the model has to work with on a particular turn is called its **context**. Your message can be part of it. So can instructions and the text a tool returned.

This is why giving the same model one new line can change its answer.

![One model receives the June question alone or with the shipping rule. Only the second input supplies the local definition.](01-model.png)

*Read these as two ways to ask the same model. Only one includes the rule.*

## Whose name is under the box?

GitHub provides Copilot. Another company can develop the model. For instance, Anthropic develops Claude, which GitHub can make available through Copilot.

Pick a name and you’re asking for that model. If you see **Auto** and choose it, you’re leaving the choice to the service. Auto alone can’t tell you which model answered a particular question. Look for model details attached to that response. If they’re missing, leave the name open.

Now consider our June report. With only the question, the model could explain several ways a company might count an order. Which one do *we* use?

Give it the sentence “Count the order when it ships.” You can paste it in or have a tool retrieve it. Now the model can answer, “Under June’s written rule, we count the order when it ships.” You’ve changed the context without retraining the model. You can check the answer against that line and still ask whether the report follows its written rule.

That leaves a practical question. If I don’t paste the line, how does it get from my computer to the model?
