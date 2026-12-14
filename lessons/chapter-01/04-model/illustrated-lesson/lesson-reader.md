A language model is the part of a service like Copilot that generates text. During training, software adjusts numbers inside the model to capture patterns in language and code.

When you ask a question, the model uses those patterns and the information available to it at that moment, called its context, to predict a small piece of text. That piece, called a token, might be a word or just part of one. The model takes what it’s written so far into account each time it predicts the next token. Together, the tokens can form an answer or a request for a tool to carry out.

Context can include your message, instructions and information a tool retrieves. For example, if I ask which orders count toward June’s total, the model might ask which date matters. If I include our rule that orders count when they ship, the same model can tell me to check whether each order shipped in June. I’ve changed the context without retraining the model.
