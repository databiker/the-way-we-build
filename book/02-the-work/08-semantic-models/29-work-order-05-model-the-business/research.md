# Research · Work order 05: Model the business

[Guide 08.06](README.md)

## Research · Build and trace the model

Verified 2026-12-05.

- **08.06.** Microsoft [RLS guidance](https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security), introduction and testing, states that RLS does not restrict elevated Admin/Member/Contributor workspace roles. The exercise requires actual viewer identities and separate denied access, not the model author's query.
- **08.07.** Source provenance and proposed trace steps are local engineering design. Import upload/refresh provenance must be inspected; no deployed dependency was inferred from the local file. Tenant parity/security remain untested.
