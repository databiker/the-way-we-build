# Build the application pieces

**Status:** Draft manuscript

The storefront needs an order form, a checked delivery and a display that changes when the selection changes.

### 10.03 · APIs and GraphQL

An **API** is a defined interface for requests and results. In this starter, the semantic-model connector sends DAX. Use the actual generated client and churnModel connector, with a bounded query such as Chapter 8's West/February ROW query. Check the returned success/error status before mapping columns and rows to a display.

GraphQL is another typed API approach for selecting fields. It does not inherently evaluate our DAX measures. There is no need to create a parallel GraphQL churn calculation for this app. [GraphQL: queries](https://graphql.org/learn/queries/)

Ask your coding agent to locate the connector schema and one actual executeQuery call. Compare its model IDs and selected measure names with Chapter 8. A valid response from another model still fails this assignment.

### 10.04 · What is TypeScript?

The order form can distinguish a month label from a number. **TypeScript** adds static types to JavaScript. Types help catch incompatible assignments before execution, but incoming data still needs runtime checks. [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)

Place the following example in the actual result component file included by the starter's TypeScript/build check; confirm it is checked and remove the scratch assignment afterward. Read this small display boundary; it is a teaching excerpt, not a replacement connector:

```typescript
type ChurnAnswer = {
  eligible: number;
  lost: number;
  rate: number | null;
};
const answer: ChurnAnswer = { eligible: 2, lost: 1, rate: 0.5 };
```

Number means a numeric value; null represents the deliberate absence of a rate. In a disposable copy change the value `eligible: 2` in that const assignment to `eligible: "many"`, leaving its declared type unchanged, and run the starter's documented type/build check. Expect a type error; restore the number. Then inspect runtime validation: missing columns, nonnumeric counts and a nonfinite rate must produce an error rather than a made-up zero.

### 10.05 · Components and application state

A **component** is a reusable piece of the interface. **State** holds values that change: month, region and request status. Ask the coding agent to add one month selector and a result card to the starter, using existing components. Keep the query month choices limited to the supplied labels and region choices to ALL/WEST/EAST.

Specify the visible states before implementing:

| State | Reader sees |
| --- | --- |
| Loading | Selected period/region and a waiting message; stale numbers not presented as current. |
| Success | Counts and model-formatted rate, including West 50%. |
| Valid zero eligibility | Zero counts and “No eligible observations”; no invented 0% rate. |
| Empty response | “No result returned,” distinct from a legitimate blank measure. |
| Error | A useful failure message and retry, without sample fallback values. |

Use labeled local test responses to inspect those states, then remove test injection from the deployed route. Change selections quickly and check that an older slow response cannot overwrite the newer selection. The worker can use cancellation or a request identity; verify the behavior rather than trusting the implementation's label.

Run the starter's existing type/build checks and inspect the actual browser at desktop and phone widths. Confirm labels, clipping, keyboard selection and percentage formatting. These checks test presentation; the deployed connector still needs its own user and answer comparisons.

[Chapter overview](../README.md) · [Next section](../03-deliver-the-experience/manuscript.md)

