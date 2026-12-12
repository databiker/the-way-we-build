"""Reproduce the issue-creation gap locally. Uses only the Python standard library."""
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

ORDER = "WO-324"


def worker(path, mode, interrupt):
    with sqlite3.connect(path) as db:
        with db:
            if mode == "blind":
                db.execute("INSERT INTO issues (work_order) VALUES (?)", (ORDER,))
            else:
                db.execute("INSERT INTO issues (work_order) VALUES (?) ON CONFLICT(work_order) DO NOTHING", (ORDER,))
        if interrupt:
            os._exit(42)  # Effect committed; completion is still unwritten.
        db.execute("INSERT INTO completed VALUES (?)", (ORDER,))


def trial(path, mode):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE issues (number INTEGER PRIMARY KEY, work_order TEXT NOT NULL)")
        db.execute("CREATE TABLE completed (work_order TEXT PRIMARY KEY)")
        if mode == "keyed":
            db.execute("CREATE UNIQUE INDEX effect_key ON issues(work_order)")
        for attempt in ("interrupt", "finish"):
            run = subprocess.run([sys.executable, __file__, str(path), mode, attempt])
            assert run.returncode == (42 if attempt == "interrupt" else 0)
            issues = [row[0] for row in db.execute("SELECT number FROM issues ORDER BY number")]
            done = db.execute("SELECT COUNT(*) FROM completed").fetchone()[0]
            print(mode, attempt, "issues", issues, "completed", done)
            expected = [1, 2] if mode == "blind" and attempt == "finish" else [1]
            assert issues == expected and done == int(attempt == "finish")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        worker(sys.argv[1], sys.argv[2], sys.argv[3] == "interrupt")
    else:
        with tempfile.TemporaryDirectory() as directory:
            for mode in ("blind", "keyed"):
                trial(Path(directory) / mode, mode)
