# What is a shortcut?

**Guide ID:** 02.06

**Status:** Illustrated draft

Remember [customer 17](../../02-data-storage/07-what-is-a-sql-analytics-endpoint/)? The team corrected her name from **Ava** to **Eva**. Your lookup now says Eva. A freshly printed envelope still says Ava. Did someone miss the correction?

![In the CustomerPractice workspace, the CustomerData lakehouse has a shortcut at Tables/dbo/Customers. It points to the same path in SharedCustomerData in the CustomerSource workspace. The source and the shortcut give Eva for ID 17. A separate copy still says Ava. Both lists show Mia for ID 42.](02.06-shortcut.png)

A **[OneLake shortcut](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts#what-are-shortcuts)** is a link to data stored elsewhere. The **shortcut path** is where you find the link. The **target path** is where it points.

Start at the blue link on the left. In our fictional PracticeCo tenant, open the `CustomerPractice` workspace and find the **Lakehouse** item named `CustomerData`. Under **Tables** → **dbo** → **Customers**, the shortcut lets you [query the linked Delta table](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-shortcuts#where-to-place-shortcuts-in-a-lakehouse).

Follow the arrow. The last part of the address still reads `Tables/dbo/Customers`. What changed? **Both the workspace and the lakehouse.** OneLake stores the table’s files and [transaction log](../11-what-does-a-transaction-log-tell-us/) in the `CustomerSource` workspace, inside the `SharedCustomerData` lakehouse. That’s where the owner made the correction.

Now compare the gold rows. Before the correction, the mailing team copied both rows into `dbo.CustomersSnapshot` in `CustomerData`. Nobody updated that copy. In this example, your later lookup through the shortcut sees the correction. The copy still has Ava.

Both lists have **two rows**. Even a perfect count would miss the one letter that changed.

## How do you check where a shortcut leads?

Seeing a shortcut [doesn’t prove you can read the rows](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcut-security). You can trace the example on paper. To try it in the Fabric web portal, you’ll need an existing table shortcut you’re allowed to inspect and the organizer’s record of its source.

1. Record the workspace, lakehouse and path under **Tables**. Look for the little link on the table icon. You can also check for [**Shortcut Type** in its properties](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/create-onelake-shortcut#create-a-shortcut).
2. In Lakehouse explorer, open the table’s **…** menu and choose [**Manage shortcut**](https://learn.microsoft.com/en-us/fabric/onelake/quickstart-get-data#reuse-the-data-with-a-shortcut-from-a-second-lakehouse). Read **Target location** and **Target subpath**. Close the pane without saving.
3. Match the target item and path to the organizer’s source record. Include the target workspace. If details are hidden or disagree, stop and say what you couldn’t verify. Leave the shortcut and permissions unchanged.

![Microsoft’s Manage shortcut pane shows the folder shortcut contoso_data under Tables. Its target location is SampleWarehouse and its target subpath is Tables/dbo.](02.06-manage-shortcut.png)

[Microsoft’s example](https://learn.microsoft.com/en-us/fabric/onelake/shortcuts/edit-delete-shortcut#edit-a-shortcut) shows a **folder** in `SampleWarehouse`. Can you name its workspace from this pane alone? That detail is missing. In our customer example, the tab on the right gives you the missing piece, `CustomerSource`.

What about the envelope? **Check which table the printer’s list came from.** If the mailing team keeps printing from the unchanged `CustomersSnapshot`, correcting the source again won’t change a single letter on the next envelope.

[Topic overview](../README.md) · [Supporting research](research.md)
