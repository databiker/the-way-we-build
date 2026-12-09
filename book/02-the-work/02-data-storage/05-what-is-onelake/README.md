# What is OneLake?

**Guide ID:** 02.03

**Status:** Illustrated draft

Where does Fabric keep the original cancellation notices and the table the team prepared? If Sales sets up a second workspace, will it need another data lake?

![Two piers share one lake in the PracticeCo tenant. The CustomerPractice workspace holds the CustomerData lakehouse, with Files and Tables inside. Across OneLake, the Sales workspace has a lock on its door.](02.03-onelake.png)

Follow the water from one pier to the other. **[OneLake](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview#unified-data-storage) is the data lake Fabric provides for the whole tenant.** Fabric supplies it automatically, so the Sales team can use the same lake without setting up a storage account of its own.

How would you tell a colleague where to find the notices? “In OneLake” gets them as far as the water. Read the signs on the left to give them the rest of the address.

In our fictional training tenant, **PracticeCo**, open the **CustomerPractice** workspace and choose the **CustomerData** lakehouse. The team kept the notices in **Files** and the prepared table in **Tables**. Those are [two areas of the same lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/navigate-lakehouse-explorer). In this example, OneLake stores both.

Now look across at the padlock. Could your colleague read the Sales figures too? You can’t tell from the lake they share. Workspace administrators can [assign different roles](https://learn.microsoft.com/en-us/fabric/fundamentals/roles-workspaces), and [permissions can vary by table](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview#security). Directions tell someone where to look. They still need permission to read what’s there.

Try giving directions from the picture for someone who wants the prepared table. Only the last step changes. Choose **Tables**.

Once you get there, [how can you tell whether a table lives here or points somewhere else?](../06-what-is-a-lakehouse/)

[Topic overview](../README.md) · [Supporting research](research.md)
