# What is a utility?

**Guide ID:** 06.03

**Status:** Draft manuscript

The January and February starter cells in the supplied [customer delivery notebook](practice/02-make-the-implementation-reusable/customer_delivery.ipynb) repeat the same operation. Rather than duplicate the code, identify what changes between deliveries.

The two region cells used the same operation: remove surrounding spaces, then uppercase the result. If we later change that rule, how many copies must we remember to repair?

A **utility** is a small piece of code reused for a defined operation. It is still code, not another agent or a promise that every task needs its own tool. Our [shared ingestion module](practice/02-make-the-implementation-reusable/ingestion.py) contains the procedure both deliveries will call. A module is a Python file whose definitions another program can load.

Open it and find `prepare`. `def` begins a function, a named operation we can call with inputs. `prepare(root, cfg)` takes the folder and settings, reads a CSV and produces output rows. The `for` loop repeats work for each row. `row["region"]` gets the value under that column name. The expression adding `region_clean` is the same one we just tried in the notebook.

Perform one small extraction with your agent: add the following function to `ingestion.py`, replace the inline region expression in `prepare` with `clean_region(row["region"])`, and change the two supplied notebook starter cells to call `ingestion.clean_region(january_region)` and `ingestion.clean_region(february_region)`. Load the updated module before running the starter cells. Keep all other behavior fixed.

```python
def clean_region(value):
    return value.strip().upper()
```

`value` is an input name; `return` gives back the answer. Add these small checks in a scratch code cell after loading the module:

```python
assert ingestion.clean_region(" west ") == "WEST"
assert ingestion.clean_region("east") == "EAST"
```

`assert` stops if the comparison is false. Then rerun the supplied local check against both deliveries. Its expected CSVs establish the whole-record result, beyond these two string examples. Keep the supplied expected records unchanged. If working in Fabric, save and upload the modified module over the built-in copy and rerun the module-loading cell so that the active definition matches your edit. A saved local file alone does not change the notebook's uploaded code.

The supplied starting module works before this extraction; your task is to make the narrow operation reusable while preserving its behavior. There is no need to invent a general framework, install a package or duplicate the full notebook. Two real uses gave this utility a purpose.

[Topic overview](README.md) · [Supporting research](research/06.03-make-the-implementation-reusable.md)
