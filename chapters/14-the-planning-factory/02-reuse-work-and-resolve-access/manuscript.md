# Reuse work and resolve access

**Status:** Draft outline

Look before building, link existing work and expose shared-identity prerequisites.

### 12.08 · Before you build, look and link

Two migration features require the same customer shortcut. The first has already created a task; the second links to it rather than opening another. Existing or already planned platform work should be found before a new task is created. For a required Bronze source, identify its canonical ADLS path and intended contract. Check the deployed lakehouse first; if a suitable shortcut exists, verify and reuse it. Otherwise search ADO for the same planned asset and link the migration to the existing work instead of duplicating it.

Use a sandbox inventory and backlog containing a matching deployed shortcut, a planned shortcut and a genuinely missing shortcut. For each, document the correct reuse, dependency link or next access check.

Create an asset once and make its consumers visible.

### 12.09 · Plan the permission dependency

The engineer can read customer data with a personal account, but the shared identity cannot. Request access for that identity before building its shortcut. A missing source may require access work before implementation can begin. If neither a suitable deployed shortcut nor planned work exists, verify access through the intended approved shared workload identity. If access is confirmed, propose the shortcut task. If access is missing, search for an existing access request or propose a request task, then make shortcut creation depend on access being granted and verified. Unknown access must be resolved, not assumed.

Given three training cases with verified access, missing access and unknown access, propose only the necessary work items and links. Show that a shortcut cannot be marked ready just because personal access works.

Expose access blockers early and sequence the work that resolves them.

[Chapter overview](../README.md) · [Next section](../03-build-and-approve-the-work-graph/manuscript.md)
