# What is a configuration file?

**Guide ID:** 06.04

**Status:** Draft manuscript

A **configuration file** stores settings such as a source file and target table separately from the executable code.

Open [january.json](practice/02-make-the-implementation-reusable/january.json) and [february.json](practice/02-make-the-implementation-reusable/february.json). JSON represents named values. Compare the exact fields:

| Setting | January | February | Meaning in this exercise |
| --- | --- | --- | --- |
| `source` | `january.csv` | `february.csv` | Resource file to read. |
| `target` | `ch06_january` | `ch06_february` | Dedicated table in the default lakehouse's `dbo` schema. |
| `batch_id` | `2026-01` | `2026-02` | Identity of this fixed delivery. |
| `mode` | `replace_snapshot` | `replace_snapshot` | Replace the entire named practice table with this delivery. |

The two months are two small inputs to the same path. They share a source shape; we are not claiming arbitrary source systems will work unchanged. Each table belongs exclusively to one supplied delivery. This ownership is what makes replacement acceptable here. If several months shared a target table, full-table replacement would erase the others.

Read `load_config` in the module. It permits only the named practice configurations, exact field names, supplied filenames, matching month/target pairs and the chosen write mode. A malformed setting raises a `ValueError`, an error describing a bad value, before the write callback is called. These constraints make the exercise inspectable; the allowlist does not grant permission or establish that you selected the correct lakehouse.

Try `bad_config` locally with the supplied check, or set the notebook parameter `config_name` to `"bad_config"` and run it after the setup check. It selects [bad_config.json](practice/02-make-the-implementation-reusable/bad_config.json), which asks for `append`. Expect `mode must be replace_snapshot`. Inspect both existing tables and confirm their records are unchanged. Restore `config_name` afterward. We reject append because it conflicts with this delivery's contract, not because append is universally wrong.

There are no passwords, tokens or connection strings in these settings. Fabric authentication remains with the approved environment and activity connection. A configuration file names an intention; it is not a place to grant access.

[Topic overview](README.md) · [Supporting research](research/06.03-make-the-implementation-reusable.md)
