# How Do Embeddings Work?

“My bike won’t stop” shares no words with either “Adjust the brakes” or “Adjust the saddle.” Both pages are about bikes. How could a search engine put the brake page first?

![Training teaches an encoder to rank a useful page above a poor match. The encoder combines token representations into one vector. On the compass the brake page points closer to the question than the saddle page does.](how-do-embeddings-work.png)

An **embedding** is a list of numbers a model computes for an input. Think of the numbers as coordinates for the tip of an arrow. In the search system pictured here, training makes questions and useful passages tend to point in similar directions.

## Who decided that stopping goes with brakes?

Someone preparing training examples can pair a question with a passage that answers it. A second passage about the same subject makes a useful challenge. A model that picks up only on “bike” has little reason to prefer either page.

During training, the model produces an arrow for each text. A scoring rule compares the question with each passage. A **loss function** measures how far the scores fall short of the desired ranking. The training software calculates how changing the model’s internal numbers, called weights, would change that loss. It nudges the weights in a direction that reduces the loss.

The same weights help produce arrows for many different texts. That’s why learning from one set of questions can improve the ranking for a question the model has never seen. The bicycle example illustrates the training method. We don’t know whether any particular model saw these sentences.

## Where do the numbers come from?

Follow the question through one common type of text encoder.

1. **Tokenize.** The software splits the sentence into pieces called tokens and looks up a starting vector for each. The picture uses whole words for readability. A tokenizer can split a word into smaller pieces.
2. **Encode.** Through a mechanism called attention, each token draws information from other tokens. Compare “My bike won’t stop” with “My watch won’t stop.” The letters in “stop” stay the same. The surrounding words can change the numbers representing it.
3. **Pool.** One common method averages each column of numbers across tokens. If two token vectors were `[0.8, 0.2]` and `[0.4, 0.6]`, their average would be `[0.6, 0.4]`. This turns a variable number of token vectors into one fixed-length vector.

Each position in the list is a dimension. A clue like “stopping” can influence many positions at once. You usually can’t point at a single number and read off a word.

## How do the numbers pick a page?

Here are invented two-dimensional coordinates that approximate the illustration. Start each arrow at zero. The first number tells you how far right to go and the second how far up.

| Text | Vector | Angle from question | Cosine similarity |
| --- | --- | ---: | ---: |
| My bike won’t stop | [1, 0] | 0° | 1.00 |
| Adjust the brakes | [0.92, 0.39] | 23° | 0.92 |
| Adjust the saddle | [0.50, 0.87] | 60° | 0.50 |

**Cosine similarity** compares directions. For this horizontal question arrow, divide each passage’s rightward distance by its full length. The brake page scores about 0.92 and ranks first. That score tells us how closely the arrows align. It gives no probability that the page answers the question correctly.

The system can compute the manual’s vectors once and store each with its page identifier. At search time, it embeds the question, ranks candidates and uses the winning identifier to fetch the original text. The model’s weights stay fixed during this search.

## Try changing one word

Replace “stop” with “shift.” A useful search should now favor a page about gears. If the index contains only the two pages above, one will still rank first. **The best available match can be a bad answer.** Check the returned passage before relying on it.

[See how the selected passage reaches the agent in How Does an AI Agent Read a File?](../how-does-an-ai-agent-read-a-file/README.md)

## Further reading

- [Sentence Transformers training overview](https://sbert.net/docs/sentence_transformer/training_overview.html) and [loss functions](https://sbert.net/docs/sentence_transformer/loss_overview.html) explain how training examples and ranking objectives work together.
- [Creating custom models](https://sbert.net/docs/sentence_transformer/usage/custom_models.html) shows how a transformer and a pooling step fit together.
- [Semantic search](https://sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) shows how to encode queries and passages and rank the matches.
