# Chapter 16 · The optimization factory

**Draft lesson outline.** The platform has accumulated working assets as migrations progress. Examine the repository, deployed environment, rules, deterministic checks, lineage and operational evidence to identify opportunities for consolidation, simplification, performance and architectural alignment. Produce structured, evidence-backed proposals, not unreviewed production changes. Optimization runs independently of migration discovery and feeds the same planning factory. Its subject is the codebase and data architecture, not the factory's own operating procedure.

**Learner's question:** How do we systematically improve the existing codebase and architecture over time?

### 12.16 · The optimization factory

**Teaching point:** Continuously improve the existing codebase and data architecture independently of new migration demand.

**Definition:** Inspect repository code, deployed assets, lineage, telemetry, architecture rules and check results for duplicate logic, unnecessary complexity, performance bottlenecks, unused assets and drift. The process identifies and evaluates improvement opportunities rather than optimizing the factory's own workflow.

**Story example:** Several migrated models introduced similar notebooks; an estate-wide scan suggests extracting one shared parameterized implementation.

**Practical check:** Inspect a small set of synthetic notebooks and usage evidence. Identify a potential consolidation and explain which consumers and contracts might be affected.

**Takeaway:** Incremental delivery need not mean permanent accumulation of technical debt.

### 12.17 · Rules, checks and agent judgment

**Teaching point:** Use deterministic checks for repeatable facts and agent reasoning for interpretation where useful.

**Definition:** Version the rules and scripts used for static analysis, configuration validation, duplication candidates and operational thresholds. Record which check fired, its inputs and result. Agents can investigate context and propose changes, but a flag is not proof that a refactor is safe.

**Story example:** A script finds two similar transformations; an agent compares their grain, business rules and consumers before suggesting shared logic.

**Practical check:** Run a simple duplicate-pattern or naming check against training code. Inspect a false positive and record why the flagged assets should remain distinct.

**Takeaway:** Make the facts reproducible and the judgment reviewable.

### 12.18 · Feed improvement opportunities into planning

**Teaching point:** Optimization proposals and discovery findings are two sources of engineering demand.

**Definition:** Use a versioned artifact recording finding type, affected asset identities, evidence, proposed change, expected benefit, effort, risk, affected consumers and validation requirements. Planning deduplicates and prioritizes proposals alongside migration needs; execution delivers approved changes and measures the actual outcome.

**Story example:** An optimization proposal recommends replacing repeated notebooks with a reusable utility while a new migration needs the same logic. The planning factory coordinates both.

**Practical check:** Draft one structured optimization proposal with a measurable before-and-after check. Reconcile it against planned work and identify the prerequisites and regression tests before approval.

**Takeaway:** Discovery finds what is missing; optimization finds what could be better; planning coordinates both.

**Bridge to [Chapter 17](17-beyond-the-migration.md).** What can the workshop and factories become after the migration campaign?
