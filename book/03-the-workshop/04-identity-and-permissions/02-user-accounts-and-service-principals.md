# User accounts and service principals

**Guide ID:** 03.03

**Status:** Draft outline

Compare user accounts, service principals and managed identities.

A human account and an application identity have different lifecycles. A UPN is a user's sign-in name, not an identity type. A service principal represents an application or workload in a tenant; its authentication method can vary.

Determine which identity is used by your interactive session and which identity a scheduled workload would use. Do not expose credentials.

Do not make unattended production workloads depend on a person unnecessarily.

[Topic overview](README.md) · [Supporting research](research/03.03-choose-the-right-identity.md)
