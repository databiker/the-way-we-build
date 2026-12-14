# What can the engineer verify?

The field example is fictional. These sources were checked on 13 December 2026. This investigation uses public documentation, our earlier experiment and two local reproductions. It contains no private catalog or work items.

- **G** · [Kimball Group on grain](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/). A fact table has a stated meaning for each row. Matching it is necessary here. Production reuse also needs agreement on keys, business meaning, freshness and permissions.
- **I** · [Microsoft on index projections](https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections) and [hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview). A system can repeat parent metadata across passages or store it separately. Text and vector search can feed a combined list. Neither page reports our table experiment.
- **S** · [Prior search investigation](../../experiments/context-engineering/lesson-02/evidence.md). Rerunning the SQLite example reproduced the same selected definition with a limited search and with a limited allowance. It stops before inference.
- **M** · [Local migration replay](replay.py) and [controls](test_replay.py). Compare A and C for lookup, B and C for field selection, D and E for the same field on a second job. The catalog and work board are fixed in one local collection. Search by name missed SalesLines. Search by area found it. In B the grain disappears during copying. Run C recommends SalesLines for review. Run D coordinates planned work with its owner. Run E asks. These are Python proposals from a conservative lab policy, with no language model or live connection.
- **T** · [Book project replay](../../curriculum/project/review/replay.py). The intentionally broad edit fails the label. The stored worker solution passes the nine checks. No model request was captured in that lab.

Run from the repository root.

```sh
python3 lessons/context-engineering-02/replay.py
python3 lessons/context-engineering-02/replay.py B
python3 -m unittest discover -s lessons/context-engineering-02
python3 experiments/context-engineering/lesson-02/replay.py
python3 -B curriculum/project/review/replay.py
```
