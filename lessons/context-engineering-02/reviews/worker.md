# One worker with three separate requests

A fresh AI reviewer saw the [instruction](../worker.md) and just the candidate requests emitted by the commands below. The reviewer could see all three requests together. The names were job1, job2 and job3, in that order. It saw no proposed answers or model tests. Its reply follows.

```sh
python3 replay.py C --request
python3 replay.py D --request
python3 replay.py E --request
```

| Request | Proposal and evidence | Follow-up |
|---|---|---|
| 1 · Orders | Recommend **SalesLines** for maintainer review. Both catalog tables are approved and owned by Sales. SalesLines has one row per order line, as requested. Orders has one row per order. | No open work was shown. |
| 2 · Returns | Coordinate with **Service** on planned work **R8**. It has one row per return line, as requested. Service’s approved Returns table has one row per return. | Confirm with Service that R8 will cover this request. |
| 3 · Returns | **Pause.** Service owns both approved Returns and planned R8. Neither entry says what each row represents. | Ask Service what each row represents in Returns and R8, and which, if either, has one row per return line. |

I saw only the worker instructions and the three supplied candidate lists. I treated each request independently and made no changes.

## What the operator could see

The worker could see only the supplied fields. The operator can inspect E’s full lookup and restore the missing definitions without contacting Service. Only the operator has enough evidence here to diagnose the fault. This test exercised the decision after retrieval. It did not test autonomous search or access to a real work tracker.
