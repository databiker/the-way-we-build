# Two attempts, one issue

[Issue 324](https://github.com/databiker/the-way-we-build/issues/324) asks how to retry one job without repeating its effects. The example is an invented repair job. A7 identifies the single intended filing in this example. Include it in the initial create, then resolve it to the existing issue if a retry is needed. Preserve that logical identifier across attempts, and distinguish effects within a job when there are several. Confirm the marker and intent in the correct repository. If the result is ambiguous or the lookup failed, pause and reconcile. Even a successful empty lookup can miss a concurrent write or lagging index. For concurrent attempts prefer atomic enforcement by the destination.

## Research

- [GitHub Agentic Workflows v1.4.8](https://github.github.com/gh-aw/blog/2026-12-05-release-notes-v1-4-8/#migrate-an-existing-ledger-and-check-retry-behavior) describes the experimental v5 queue and dispatch preview using a saved activation snapshot. Replay starts no worker.
- [Work queues](https://github.github.com/gh-aw/reference/work-queue/) explains how applied effects enter a temporary file before the finish commit. Maintenance can release the interrupted dispatch. [Specification](https://github.github.com/gh-aw/specs/work-queue-specification/) separates the stable work item, attempts, and completion. Deduplication of queue submissions alone cannot protect a separate issue creation.
- [Create an issue](https://docs.github.com/en/rest/issues/issues#create-an-issue) accepts a body and documents no general idempotency key parameter. The marker is application data. GitHub will accept another issue with that marker.
- [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) describes stable client tokens and the need to atomically combine recording a token with executing the requested change.

## Evidence

A Python subprocess wrote a SQLite issue row and committed, then exited immediately with code 17 before the separate completion write. A second process reopened the database and retried. This was a local simulation using a single writer and immediately visible results, not a live GitHub test. Two independent databases produced the following observations.

| Method | First exit | After retry | Completion |
| --- | --- | --- | --- |
| Blind | #41 A7, pending | #41 A7 and #42 A7 | A7 → #42 |
| Lookup | #41 A7, pending | #41 A7 | A7 → #41 |

Both assertions passed. Test script follows.

```python
import sqlite3, os, subprocess, tempfile, sys
if len(sys.argv)==1:
 with tempfile.TemporaryDirectory() as d:
  for mode in ('blind','lookup'):
   path=d+'/'+mode
   db=sqlite3.connect(path)
   db.executescript("create table issues(n integer primary key, name, marker); create table done(job, issue);")
   for attempt in ('1','2'):
    result=subprocess.run([sys.executable,__file__,path,mode,attempt])
    print(mode, attempt, result.returncode, list(db.execute("select * from issues")),list(db.execute("select * from done")))
   assert list(db.execute('select * from done'))==[('A7',42 if mode=='blind' else 41)]
else:
 path,mode,attempt=sys.argv[1:]
 db=sqlite3.connect(path)
 match=db.execute("select n from issues where marker='A7'").fetchone() if mode=='lookup' else None
 if match: n=match[0]
 else:
  n=db.execute("select coalesce(max(n),40)+1 from issues").fetchone()[0]
  db.execute("insert into issues values(?, 'Fix the lamp', 'A7')",(n,))
  db.commit()
 if attempt=='1': os._exit(17)
 db.execute("insert into done values ('A7',?)",(n,))
 db.commit()
```

## Visual inspection

Only two style inputs were inspected and passed directly. Both were from 686a8e697c65d499ea240d5d7138d291713831da.

- design/places/workshop.png — 2caa47d90fe9489eea643eecac13297b51af123c
- design/references/anatomy-of-an-agent.webp — fb00858e8113ec5ca4893c9fc55a47bd2a4bc059

The original generated_images/exec-a69beb22-dd2a-4137-b80d-4ae238ebef9c.png and publication export oak.png have identical SHA-256 c079c0e380fb2ae2faceee3f337e00a9e2d83931a8ab2d4f5fc97c95f1d1c747. Git blob 59043cac4b747dcf50d30b3bd595eb5453f8dbd7. Exporter confirmed 1122 × 1402.

Reading-size review found consistent matching seals, issue numbers, clear alternative outcomes, and correct command spelling. The queue clipboard shows the issue number before completion. Treat it as a visual checklist for readers, not a literal ledger field or proof the queue already knows the issue number. The marker is how the worker recovers that number. The magnifier partially repeats the issue title. The owl offers its takeaway at the top. The replay caption is small but legible at publication size. The flower tag under a magnifier is a reusable technique when readers need to spot a stable business identifier across different resource numbers. Independent review is separate.
