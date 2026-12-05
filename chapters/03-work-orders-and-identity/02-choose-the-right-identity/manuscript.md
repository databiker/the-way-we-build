# Choose the right identity

**Status:** Draft manuscript

“It worked for me” leaves the next worker guessing whose badge opened the door.

### 03.03 · User accounts and service principals

Inspect your signed-in Fabric account and tenant. That identifies the person at the desk; a UPN is their sign-in name, not a separate identity type. For an automated service, a **service principal** represents an application in a tenant and has its own permissions and lifecycle. [Microsoft: application identities](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals)

This first same-tenant exercise uses approved training users. It needs no new secret or application. Record the creator separately from the intended reader and restricted test user. Scheduled work later needs evidence about its actual workload identity; a personal query does not supply it.

Ask what would happen if the creator left the team. A reference may remain while work depending on their credentials fails. That is a reason to choose workload identity deliberately.

### 03.04 · Managed and workspace identities

Picture a facility badge maintained by the platform. Managed identities remove customer-managed credentials on supported paths. A Fabric **workspace identity** is an automatically managed service principal associated with a workspace. It still needs permissions on the resource. [Microsoft: workspace identity](https://learn.microsoft.com/en-us/fabric/security/workspace-identity)

For an external-source task, check the particular source, item and connection's support before choosing workspace identity; otherwise record the approved alternative. Do not label this chapter's same-tenant interactive read as a workspace-identity demonstration.

Fill in four rows before execution: creator/destination/write; intended reader/source/read; restricted user/source/expected denial; future scheduled workload/source/unverified. Have the organizer confirm each actual path and effective group grants. The badge picture helps separate responsibilities; real tokens, delegation and connection rules still govern behavior.

[Chapter overview](../README.md) · [Next section](../03-create-and-verify-a-shortcut/manuscript.md)

