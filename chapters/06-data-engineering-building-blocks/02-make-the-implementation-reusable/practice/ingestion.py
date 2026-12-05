"""Tiny teaching utility. All inputs must fit in driver memory; no credentials."""
import csv
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

SOURCE_COLUMNS = ["event_id", "customer_id", "month", "status", "region", "seats"]
COLUMNS = SOURCE_COLUMNS + ["region_clean", "seats_int", "batch_id"]
TARGETS = {"2026-01": "ch06_january", "2026-02": "ch06_february"}


def load_config(root, name):
    if name not in {"january", "february", "bad_config", "bad_data"}:
        raise ValueError("unknown configuration")
    cfg = json.loads((Path(root) / (name + ".json")).read_text())
    if set(cfg) != {"source", "target", "batch_id", "mode"}:
        raise ValueError("configuration fields differ")
    if cfg["batch_id"] not in TARGETS or cfg["target"] != TARGETS[cfg["batch_id"]]:
        raise ValueError("target must match the practice batch")
    if cfg["mode"] != "replace_snapshot":
        raise ValueError("mode must be replace_snapshot")
    if cfg["source"] not in {"january.csv", "february.csv", "bad_data.csv"}:
        raise ValueError("source must be a supplied practice file")
    return cfg


def prepare(root, cfg):
    with (Path(root) / cfg["source"]).open(newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != SOURCE_COLUMNS:
            raise ValueError("source columns differ")
        rows = []
        for line, row in enumerate(reader, 2):
            if set(row) != set(SOURCE_COLUMNS) or any(v is None for v in row.values()):
                raise ValueError(f"line {line}: malformed CSV row")
            if row["month"] != cfg["batch_id"]:
                raise ValueError(f"line {line}: wrong delivery month")
            date.fromisoformat(row["month"] + "-01")
            if not re.fullmatch(r"[0-9]{1,6}", row["seats"]):
                raise ValueError(f"line {line}: seats must contain 1–6 digits")
            rows.append({**row, "region_clean": row["region"].strip().upper(),
                         "seats_int": int(row["seats"]), "batch_id": cfg["batch_id"]})
    return rows


def reconcile(actual, expected_path):
    """Compare multisets, preserving duplicate multiplicity. Expected CSV is hand-authored."""
    with Path(expected_path).open(newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != COLUMNS:
            raise ValueError("expected columns differ")
        expected = list(reader)
    actual = list(actual)
    if any(set(row) != set(COLUMNS) for row in actual):
        raise AssertionError("actual columns differ")
    def bag(rows):
        return Counter(tuple(str(row[c]) for c in COLUMNS) for row in rows)
    if bag(actual) != bag(expected):
        raise AssertionError("records differ from independent expected CSV")


def ingest(root, config_name, write, read, fail_after_write=False):
    if type(fail_after_write) is not bool:
        raise ValueError("fail_after_write must be Boolean")
    cfg = load_config(root, config_name)
    rows = prepare(root, cfg)  # Validate the entire tiny input before any write.
    write(cfg["target"], rows)
    print(json.dumps({"event": "write_returned", **cfg, "rows": len(rows)}))
    if fail_after_write:
        raise RuntimeError("CH06_INJECTED_AFTER_WRITE")
    actual = read(cfg["target"])
    reconcile(actual, Path(root) / (cfg["target"] + "_expected.csv"))
    return {"target": cfg["target"], "batch_id": cfg["batch_id"], "rows": len(actual)}
