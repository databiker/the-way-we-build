# Choose the right identity

**Status:** Draft outline

Compare user accounts, service principals and managed identities.

### 03.03 · User accounts and service principals

A named employee has a personal badge; an automated service can have its own badge, independent of the employee. A human account and an application identity have different lifecycles. A UPN is a user's sign-in name, not an identity type. A service principal represents an application or workload in a tenant; its authentication method can vary.

Determine which identity is used by your interactive session and which identity a scheduled workload would use. Do not expose credentials.

Do not make unattended production workloads depend on a person unnecessarily.

### 03.04 · Managed and workspace identities

A facility has its own identity badge, issued and renewed by the platform rather than carried by an individual. Managed credentials reduce the burden of maintaining secrets. Azure managed identities are service principals with Azure-managed credentials. Fabric workspace identity is an automatically managed service principal associated with a workspace.

Check whether the source and item support workspace identity. If not, identify the approved alternative and document permissions.

Prefer managed identity options where supported and approved.

[Chapter overview](../README.md) · [Next section](../03-create-and-verify-a-shortcut/manuscript.md)
