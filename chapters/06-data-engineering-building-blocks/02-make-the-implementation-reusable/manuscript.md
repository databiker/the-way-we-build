# Make the implementation reusable

**Status:** Draft manuscript

The worker reaches for a second instruction book for February. Most of its pages would repeat January's. Before copying them, let us find what actually changed.

### 06.03 · What is a utility?

The two region cells used the same operation: remove surrounding spaces, then uppercase the result. If we later change that rule, how many copies must we remember to repair?

A **utility** is a small piece of code reused for a defined operation. Picture a wrench with a known purpose. It is still code, not another agent or a promise that every task needs its own tool. Our [shared ingestion module](practice/ingestion.py) contains the procedure both deliveries will call. A module is a Python file whose definitions another program can load.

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

### 06.04 · What is a configuration file?

The machine stays in place. A different settings sheet names the crate and the destination. A **configuration file** holds those settings separately from the executable procedure.

Open [january.json](practice/january.json) and [february.json](practice/february.json). JSON represents named values. Compare the exact fields:

| Setting | January | February | Meaning in this exercise |
| --- | --- | --- | --- |
| `source` | `january.csv` | `february.csv` | Resource file to read. |
| `target` | `ch06_january` | `ch06_february` | Dedicated table in the default lakehouse's `dbo` schema. |
| `batch_id` | `2026-01` | `2026-02` | Identity of this fixed delivery. |
| `mode` | `replace_snapshot` | `replace_snapshot` | Replace the entire named practice table with this delivery. |

The two months are two small inputs to the same path. They share a source shape; we are not claiming arbitrary source systems will work unchanged. Each table belongs exclusively to one supplied delivery. This ownership is what makes replacement acceptable here. If several months shared a target table, full-table replacement would erase the others.

Read `load_config` in the module. It permits only the named practice configurations, exact field names, supplied filenames, matching month/target pairs and the chosen write mode. A malformed setting raises a `ValueError`, an error describing a bad value, before the write callback is called. These constraints make the exercise inspectable; the allowlist does not grant permission or establish that you selected the correct lakehouse.

After both valid runs in lesson 06.05 have created the two tables, try `bad_config` locally with the supplied check, or set the notebook parameter `config_name` to `"bad_config"` and run it after the setup check. It selects [bad_config.json](practice/bad_config.json), which asks for `append`. Expect `mode must be replace_snapshot`. Inspect both existing tables and confirm their records are unchanged. Restore `config_name` afterward. We reject append because it conflicts with this delivery's contract, not because append is universally wrong.

There are no passwords, tokens or connection strings in these settings. Fabric authentication remains with the approved environment and activity connection. A configuration file names an intention; it is not a place to grant access.

### 06.05 · What is parameterization?

The worker hands the same book a new settings-sheet name. **Parameterization** means accepting explicit inputs to an operation instead of making another implementation for each case.

Find the notebook's first code cell:

```python
config_name = "january"
fail_after_write = False
run_label = "interactive-practice"
```

`False` is a Boolean value: the failure switch is off. `run_label` is your description of the attempt; it does not replace Fabric's run ID. Confirm that this first **code** cell is marked as the notebook's **parameter cell** in Fabric. Use its **Toggle parameter cell** menu action only if it is unmarked; toggling an already marked cell would turn the marking off. Fabric uses the parameter cell's defaults and can override their values from a pipeline activity. [Microsoft: designate a parameters cell](https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook#designate-a-parameters-cell)

With the disposable lakehouse and resources confirmed, run all cells for January. The notebook constructs a schema explicitly: original CSV fields remain text, `region_clean` and `batch_id` are text, and `seats_int` is an integer. It calls the shared procedure with a Spark writer and reader. The writer creates a DataFrame and saves it as Delta using `mode("overwrite")`. Spark documents overwrite as replacing existing data; our narrower batch ownership rule comes from the exercise. [Apache Spark: write modes](https://spark.apache.org/docs/4.0.0/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrameWriter.mode.html)

Expect `write_returned` with three rows, then `verification: passed`. Change only `config_name` to `"february"` and your run label; rerun all cells. Expect four rows and another passing verification. The callback called `read` collects these tiny target tables and compares every output column and each row's multiplicity with the hand-authored [January](practice/ch06_january_expected.csv) or [February](practice/ch06_february_expected.csv) expected CSV. The expected answers are supplied separately from the transformation, not generated by running it.

Inspect the February duplicate and blank key yourself. Four records remain four records; we did not quietly decide which customer observation should win. Both e5 records survive. C101 has 12 typed seats. The blank customer ID stays an empty string. Counts and totals are useful summaries, but four wrong records could still total 16. `reconcile` compares a **multiset**: the records and how many times each appears, ignoring row order.

Now select `"bad_data"`. [bad_data.csv](practice/bad_data.csv) contains `twelve` where the procedure expects digits. Expect a line-specific seats error before any target write. That is a source-shape problem for this contract; a misspelled Python function name would instead be a code error. Do not patch the expected answers or coerce the malformed value to zero. Record the source issue and restore the valid configuration. An empty customer key is deliberately allowed at this receiving step; deciding its business treatment belongs to Chapter 7.

Repeat January and February unchanged. You should still have three and four records, including exactly two e5 records. This repeatable-result property is often called **idempotence**. It depends here on fixed inputs, fixed code and settings, exclusive practice targets and whole-table replacement. It does not establish that arbitrary retries or simultaneous writers are safe. Keep one run active at a time.

The shared operation, settings sheets and explicit parameters now have separate jobs. Next, we will give a dispatcher responsibility for calling them in order and reporting a stopped delivery.

[Chapter overview](../README.md) · [Next section](../03-coordinate-ingestion/manuscript.md)

