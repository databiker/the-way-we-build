# Chapter 10 · Fabric Apps

**Draft lesson outline.** The business leader needs a usable experience. Follow the same governed churn definitions into an application, introducing only the engineering concepts needed to build and test the experience.

**Learner's question:** How can the business leader explore the result?

### 10.01 · What is a Fabric App?

**Teaching point:** An application makes data useful through an interactive experience.

**Definition:** Fabric Apps provides a way to build and host data-driven applications with Fabric connectivity and supported development tools. Features evolve; check current tenant support.

**Story example:** A storefront presents our finished data products to the people who need to use them.

**Practical check:** Explore a training Fabric App or sample. Identify what a user can do, which source provides the information and how access is controlled.

**Takeaway:** Build the experience around the user's decision, not just the available technology.

### 10.02 · Frontend and backend

**Teaching point:** An application separates its visible experience from supporting services.

**Definition:** The frontend renders screens and interactions; the backend handles relevant data access, application logic and services. Boundaries depend on architecture.

**Story example:** Customers see the counter and menus, while the stockroom and staff behind it fulfill requests.

**Practical check:** Trace one app interaction from selecting a region to receiving and displaying the relevant churn data. Identify the responsibilities of each side.

**Takeaway:** Keep presentation, data access and business responsibilities clear.

### 10.03 · APIs and GraphQL

**Teaching point:** An API defines how software requests or exchanges information.

**Definition:** GraphQL defines a typed schema and lets clients request specified fields from it. Authentication, authorization and server behavior still govern access.

**Story example:** A service counter has a menu of permitted requests. The customer asks for the exact information needed rather than the entire stockroom.

**Practical check:** Inspect a supported sample GraphQL schema and run a read-only query for customer and churn fields. Verify the response shape and access behavior.

**Takeaway:** An API is a contract, not an unrestricted doorway to the data.

### 10.04 · What is TypeScript?

**Teaching point:** TypeScript adds a static type system to JavaScript.

**Definition:** Types help developers describe expected data and function interfaces, catching many mistakes before execution. Runtime validation is still necessary at trust boundaries.

**Story example:** The order form specifies which fields are dates, numbers or text so the engineer notices incompatible entries before processing.

**Practical check:** Inspect the type definition for a sample app response. Introduce a harmless incompatible field in a sandbox and check the type error.

**Takeaway:** Types improve correctness and maintainability; they do not validate every runtime value.

### 10.05 · Components and application state

**Teaching point:** Reusable UI building blocks display and respond to changing information.

**Definition:** Components compose the interface; state represents values that change, such as filters, selections, loading and errors. Keep state and data flow explicit.

**Story example:** Reusable signs, counters and displays form a storefront. The selected product and current order status determine what customers see.

**Practical check:** Build or inspect a simple region selector and churn card. Verify loading, empty, success and error states with test data.

**Takeaway:** Design what users experience when things go wrong, not just the happy path.

### 10.06 · Work order 07: Build an experience

**Teaching point:** Create a small, secure customer churn experience using approved sources.

**Definition:** Use the supported Fabric Apps development path, a clear data interface and reusable UI. Keep business definitions aligned with governed data products and semantics.

**Story example:** Open a storefront where a leader can explore churn by region and period without needing to understand every upstream ledger.

**Practical check:** Acceptance: known results match the semantic reference, filters work, loading and errors are handled, access is tested, and deployment is validated.

**Takeaway:** The finished experience must be usable, correct and secure.

**Bridge to [Chapter 11](11-the-engineering-workshop.md).** What will the next engineer need on day one?
