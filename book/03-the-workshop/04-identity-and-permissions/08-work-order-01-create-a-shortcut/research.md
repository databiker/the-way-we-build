# Research · Work order 01: Create a shortcut

[Guide 03.05](README.md)

## Research · Create and verify a shortcut

Verified 2026-12-05. No tenant execution.

- **03.05.** Microsoft Learn, [Create a same-tenant shortcut](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/create-onelake-shortcut), “Connection method,” supports passthrough or delegated authentication; the exercise selects/records passthrough.
- **03.05 — review correction.** [Shortcut security](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security), “Accessing shortcuts,” documents delegated T-SQL/Direct Lake over SQL behavior using the item owner at the target. The manuscript now requires a caller-passthrough read route before predicting source denial. Otherwise the source-denial check stays pending; a restricted end user's absent target grant is insufficient evidence on a delegated route.
