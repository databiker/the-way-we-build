# What is a data pipeline?

**Guide ID:** 06.06

**Status:** Draft manuscript

Both deliveries can use the same notebook. We need to run January first, start February on success and identify any failure.

A **pipeline** coordinates activities, their inputs and their dependencies. Here each activity runs the same notebook. The notebook and shared code do the ingestion; the pipeline decides when to call them. Fabric supplies a Notebook activity for this purpose. [Microsoft: Notebook activity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity)

Continue only after both interactive notebook runs and their record checks pass. You need the permissions and disposable lakehouse recorded in lesson 06.01. In the same workspace, create a Data Factory pipeline named `Ch06CustomerDelivery`. Add two **Notebook** activities and name them `ReceiveJanuary` and `ReceiveFebruary`. Select the imported customer-delivery notebook for both. Connect January's **On success** dependency to February. If January fails, February must not start.

Use this exact activity contract. In **Settings → Base parameters**, enter the names and types that match the marked notebook parameter cell. Confirm the values rather than relying on discovery or defaults:

| Activity | `config_name` (String) | `fail_after_write` (Boolean) | `run_label` (String) |
| --- | --- | --- | --- |
| `ReceiveJanuary` | `january` | false | `pipeline-january` |
| `ReceiveFebruary` | `february` | false | `pipeline-february` |

Select the approved notebook connection/authentication method in each activity. Have the organizer verify that this actual activity identity can execute the notebook and write/read the designated lakehouse. An interactive success under your account is insufficient evidence for the pipeline identity. Keep credentials in the connection, outside JSON. Workspace Identity is one documented activity option with prerequisites; use it only when enabled and approved for this environment. [Microsoft: notebook activity settings and identity](https://learn.microsoft.com/en-us/fabric/data-factory/notebook-activity#configure-notebook-settings)

Set automatic retries to zero and an activity timeout of 20 minutes for this supervised exercise. Allow only one pipeline run at a time. Keep high concurrency disabled to match the supplied resource-loading path. Save, validate the pipeline in the editor, then run it. If parameter names, resource paths or authentication fail, stop and record the setup error. Do not treat a failed setup as the intentional failure in lesson 06.08.

Open run history from the pipeline's menu, or use the **legacy Monitoring hub** described in the linked guide. A tenant using the new preview hub may show different labels; start from the workspace pipeline's run history if needed. Locate this run, then its activity details. Inspect status, inputs, outputs and error information; open the associated notebook execution to see the printed configuration and verification result. The monitoring interface offers rerun controls, but a rerun button does not decide which writes are safe to repeat. [Microsoft: pipeline run details and reruns](https://learn.microsoft.com/en-us/fabric/data-factory/monitoring-hub-pipeline-runs)

Record Fabric's pipeline run ID, each activity/notebook run identifier or link, start/end times, selected identity/connection, configuration name and the printed batch/target. If an identity cannot be independently confirmed, mark that evidence unresolved rather than inferring it from a name. The label `pipeline-february` is just a convenience; it is not a unique execution identifier.

You should find two successful activities and notebook verification against three January rows and four February rows. If you have only the local route, the local script's ordered function calls illustrate coordination and failure. They are not an observed Fabric pipeline run. Keep the missing Fabric evidence explicit.

[Topic overview](README.md) · [Supporting research](research/06.06-coordinate-ingestion.md)
