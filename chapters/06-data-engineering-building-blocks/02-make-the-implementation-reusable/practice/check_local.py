"""Run from any directory with Python 3.11+. Uses an automatically removed SQLite DB.

This checks the shared utility and a local adapter, not Fabric/Spark/pipeline behavior.
"""
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from ingestion import COLUMNS, ingest, reconcile

ROOT = Path(__file__).resolve().parent


def exercise():
    with TemporaryDirectory(prefix="ch06-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "practice.db"))
        writes = []
        def write(target, rows):
            writes.append(target)
            with db:
                db.execute(f'CREATE TABLE IF NOT EXISTS {target} (' +
                           ','.join(f'{c} ' + ('INTEGER' if c == 'seats_int' else 'TEXT')
                                    for c in COLUMNS) + ')')
                db.execute(f'DELETE FROM {target}')
                db.executemany(f'INSERT INTO {target} VALUES (' + ','.join('?' for _ in COLUMNS) + ')',
                               [[r[c] for c in COLUMNS] for r in rows])
        def read(target):
            db.row_factory = sqlite3.Row
            return [dict(r) for r in db.execute(f'SELECT * FROM {target}')]
        try:
            for name in ("january", "february"):
                print(ingest(ROOT, name, write, read))
            before = {t: read(t) for t in ("ch06_january", "ch06_february")}
            for name in ("bad_config", "bad_data"):
                count_before = len(writes)
                try:
                    ingest(ROOT, name, write, read)
                except ValueError as err:
                    print("EXPECTED_REJECTION", name, str(err))
                else:
                    raise AssertionError("invalid input accepted")
                assert all(read(t) == rows for t, rows in before.items())
                assert len(writes) == count_before, "invalid input reached the writer"
            # Model an empty target for February before the interrupted delivery.
            write("ch06_february", [])
            try:
                ingest(ROOT, "february", write, read, fail_after_write=True)
            except RuntimeError as err:
                assert str(err) == "CH06_INJECTED_AFTER_WRITE"
                print("EXPECTED_FAILURE", str(err))
            else:
                raise AssertionError("failure was not injected")
            reconcile(read("ch06_february"), ROOT / "ch06_february_expected.csv")
            assert read("ch06_january") == before["ch06_january"]
            for _ in range(2):
                for name in ("january", "february"):
                    ingest(ROOT, name, write, read)
            assert all(read(t) == rows for t, rows in before.items())
            # Prove equal counts do not hide a wrong record or duplicate multiplicity.
            altered = [dict(r) for r in read("ch06_february")]
            altered[1] = dict(altered[0])
            try:
                reconcile(altered, ROOT / "ch06_february_expected.csv")
            except AssertionError:
                print("EXPECTED_REJECTION equal-count wrong-record result")
            else:
                raise AssertionError("oracle missed corruption")
            print("PASS: two inputs; invalid config/data; post-write failure; recovery; reruns; oracle")
        finally:
            db.close()


if __name__ == "__main__":
    exercise()
