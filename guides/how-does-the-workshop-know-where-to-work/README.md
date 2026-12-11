# How Does the Workshop Know Where to Work?

![One work order enters a shared workshop. The active Fabric identity selects either Travis Dev or Sam Dev from the repository mapping. An unknown identity stops before a notebook is created.](how-does-the-workshop-know-where-to-work.png)

Two engineers ask Copilot to create a notebook. They share the command and its implementation. Each needs the notebook in their own Fabric feature workspace.

In this proposed pattern, the script reads the identity on the connection it will use to create the notebook. It looks up that identity in `workshop/identities.json` and sends the creation request to the mapped workspace ID. If there is no entry, it stops before writing. Fabric enforces permissions on the request.

The illustration uses names so you can follow each route. An Entra implementation can use the tenant ID and object ID as the lookup key. A scheduled job using a service principal needs an entry for that principal, even if a developer originally configured the schedule.

## Sources

- [Microsoft Entra ID token claims reference](https://learn.microsoft.com/en-us/entra/identity-platform/id-token-claims-reference)
- [Roles in workspaces in Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/get-started/roles-workspaces)
