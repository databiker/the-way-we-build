# Chapter 9 · AI-ready data and agents

**Draft lesson outline.** The reader has a governed analytical interface. Introduce natural-language access and use known answers, ambiguous questions and security checks to evaluate whether the responses can be trusted.

**Learner's question:** Can I trust the answer to a churn question?

### 09.01 · What makes data AI-ready?

**Teaching point:** AI-ready data has meaning, relevance and verifiable behavior.

**Definition:** Clear names, definitions, relationships and approved examples guide AI consumers. Focused metadata and instructions can reduce ambiguity without replacing evaluation.

**Story example:** A librarian performs better when the reference books are organized, terminology is clear and correct examples are available.

**Practical check:** Prepare a small semantic model for representative AI questions. Identify ambiguous terms, unnecessary fields and trusted example answers.

**Takeaway:** Context engineering applies to data consumption too.

### 09.02 · What is a Fabric data agent?

**Teaching point:** A data agent lets people ask natural-language questions over supported data sources.

**Definition:** The system interprets questions, selects appropriate data access mechanisms and returns a response; configuration, permissions and source quality affect results.

**Story example:** A librarian translates a business question into a search of the relevant ledgers and explains the answer.

**Practical check:** Ask a data agent a known churn question in a sandbox. Verify the data source, metric definition, filters and result independently.

**Takeaway:** A fluent answer is not proof that the underlying query is correct.

### 09.03 · Work order 06: Verify AI answers

**Teaching point:** Test a data agent with known and ambiguous business questions.

**Definition:** Create an evaluation set with expected metrics, filter combinations, edge cases and unsupported questions. Record failures and improve the sources or guidance.

**Story example:** Ask the librarian questions where we already know the correct answers, then see where its definitions break down.

**Practical check:** Acceptance: predefined answers meet the agreed tolerance; ambiguity is handled appropriately; access restrictions remain effective; failures are recorded.

**Takeaway:** Make AI readiness measurable.

**Bridge to [Chapter 10](10-fabric-apps.md).** How can the business leader explore the result?
