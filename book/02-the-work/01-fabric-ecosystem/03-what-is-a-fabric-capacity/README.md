# What is a Fabric capacity?

**Guide ID:** 02.17

**Status:** Illustrated draft

Maya can’t open Payroll. Could a busy morning in Payroll still slow down her Customers report?

![Separate chart machines for the Customers and Payroll workspaces have belts running to one engine. Its gauge points into the red. Sustained overload can delay new requests in either workspace.](02.17-fabric-capacity.png)

Yes. Follow either belt back to the engine. Northwind has assigned both workspaces to the same **Fabric capacity**, a pool of computing power. The size of that pool determines how much computing power the teams have between them. [How capacities and workspaces fit together](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#capacity)

Suppose Maya selects November in the Customers report. To redraw the bars, the report asks for November’s figures. That request takes computing power. So do requests from the team looking at Payroll. [How report interactions use capacity](https://learn.microsoft.com/en-us/fabric/enterprise/fabric-operations#power-bi)

Look at the gauge. Fabric spreads usage over time, so a short burst of activity can pass without anyone waiting. If the teams keep using more than the pool can supply, Fabric can delay new requests from **either** workspace. Under heavier sustained demand it can even reject them. This is called [throttling](https://learn.microsoft.com/en-us/fabric/enterprise/throttling#throttle-triggers-and-throttle-stages). A slow chart alone can’t tell Maya what caused the wait.

The belts show only what powers the work. The Customers [workspace](https://learn.microsoft.com/en-us/fabric/enterprise/licenses#workspace) groups the team’s report and lakehouse. The lakehouse keeps its customer records in [OneLake](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview), Fabric’s storage. Maya’s [workspace role](https://learn.microsoft.com/en-us/fabric/security/permission-model#workspace-roles) lets her open Customers. Sharing the engine gives her no role in Payroll.

Now imagine Northwind assigns Payroll to a second capacity and leaves everyone’s permissions alone. Can Payroll’s own report requests still use up the computing power set aside for Customers?

No, assuming each report uses only its own team’s capacity. The teams now have separate engines. Maya still opens just one door.

To find the report and the lakehouse behind that door, look inside the [Customers workspace](../04-what-is-a-workspace/).

[Topic overview](../README.md) · [Supporting research](research.md)
