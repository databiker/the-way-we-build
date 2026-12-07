# Research · How does a model learn?

[Guide 01.12](README.md)

## Evidence

Verified 2026-12-06. Foundational mechanism; not a claim about the internal training recipe of any particular current commercial model.

- **Next-token pretraining and loss.** Carnegie Mellon University, *Systems and Toolchains for AI Engineers*, Fall 2026, [Lecture 17, “Training: predict the next token, everywhere”](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l17/notes.html#training-predict-the-next-token-everywhere), especially “The objective” and “Every position at once.” A decoder-only language model produces a distribution over possible tokens. Training uses actual continuation tokens as targets and minimizes average negative log probability across predictions. The lecture includes a tiny GPT demonstration; the guide's cat example and pictured weights are explanatory, not experimental results. Real implementations process many positions and batches, not necessarily one example at a time. Next-token prediction is a common objective, not the only training method.
- **Parameter updates.** Google for Developers, [Machine Learning Crash Course: Neural Networks: Training using backpropagation](https://developers.google.com/machine-learning/crash-course/neural-networks/backpropagation), opening and “Best practices for neural network training.” Backpropagation computes gradients used to adjust weights to reduce loss; no guarantee every update improves every example.
- **Post-training and use.** CMU Lecture 17, section on instruction tuning and preference optimization, describes further training to shape assistant behavior. Brown et al., [Language Models are Few-Shot Learners](https://openai.com/index/language-models-are-few-shot-learners/) (2020), abstract/summary, explicitly demonstrates GPT-3 using task instructions and examples without gradient updates or fine-tuning. Supplying context alone does not update model parameters; separate training, retrieval or application memory can occur outside ordinary inference. The historical example supports the mechanism, not current benchmark performance.
- **Memorization limit.** Carlini et al., [Extracting Training Data from Large Language Models](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting), USENIX Security 2021, abstract: extraction recovered verbatim training sequences from GPT-2. Avoid “never memorizes”; the study does not establish a memorization rate for today's models. Parameters are not an indexed document store.

Scope: 01.01 introduces the model; 01.12 explains parameter learning; 01.13 owns the detailed inference sequence; 01.14 owns tokenization. No live experiment is asserted. No material technical uncertainty prevents this bounded explanation.
