It helps me figure out why an assistant can cite the right document and still get the answer wrong. A signed-in test account shouldn’t increase the active user count, but the assistant might have seen only the sentence saying signed-in accounts count.

I’d compare the original document, the passages search returned, and the exact request the app sent to the model. I’d look for where the exception disappeared.

- **Run A:** Search returned only the rule, even though the app had room for both sentences. I’d ask search for two passages.
- **Run B:** Search returned both sentences, but the app had room for only five words. I’d raise that allowance to ten.

Then I’d repeat the question and check that both sentences reached the model. If they were already there, I’d change just the exception and see whether the answer changed with it.
