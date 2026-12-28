---
type: standard
status: approved
version: 1.1
owner: Aniki
created: 2026-11-04
updated: 2026-12-28
tags: [standard, engineering]
---
# Engineering Standards

| | |
| --- | --- |
| **Status** | Approved · version 1.1 |
| **Owner** | Aniki |
| **Applies to** | Every project's code, reviews and delivery. A project's *Engineering Notes* lists only its additions or exceptions |
| **Companion** | [[Project Documentation Standard]] |

## 1. Principles

1. **Boring technology, few moving parts.** A new service, data store or vendor needs an ADR.
2. **Protect what users depend on.** Name the critical path of each project in its design docs; changes there get extra review, tests and a rollback plan.
3. **Privacy and security by default.** No personal data in logs; least privilege; threat model and DPIA updated with the design.
4. **Write it down, then build it.** Decisions in ADRs, designs in design docs, operations in runbooks; code and documents change in the same week.
5. **Reversible over perfect.** Spend review time on decisions that are hard to undo.

## 2. Source control and delivery

- **Trunk-based:** `main` is always deployable; branches live under 2 days; unfinished work behind feature flags (`area.feature`, removed within two releases of full rollout).
- **Conventional Commits** referencing the story key: `feat(routing): synchronous route write (QRP-150)`.
- **Pull requests:** small (< 400 changed lines), template with *what*, *why*, *how tested*, *risk and rollback*; CI green; squash merge.
- **Versions:** images tagged with the commit SHA; packages with semver; HTTP APIs with path versions.

## 3. Code standards

### 3.1 C# (.NET)
- Nullable reference types on; warnings as errors; .NET analyzers at `latest-recommended`.
- **Explicit access modifiers on every type and member**, including `private`.
- **Named constants or typed options instead of magic numbers and strings**; options validated at startup.
- **Members grouped with `#region` blocks** in this order: Constants, Fields, Constructors, Properties, Public methods, Private methods.
- File-scoped namespaces; `sealed` unless designed for inheritance; one public type per file.
- Async all the way with `CancellationToken`; never `.Result` or `.Wait()`.
- Expected failures return a `Result<T>`; exceptions for the unexpected.
- Structured logging; never personal data, tokens or full URLs with query strings.
- Avoid libraries that moved to commercial licences for our use (e.g. MediatR, AutoMapper, FluentAssertions).

### 3.2 TypeScript (React, Next.js, Angular, React Native)
- `strict` and `noUncheckedIndexedAccess`; no `any`.
- ESLint and Prettier in CI; accessibility lint rules on.
- Feature folders; named exports; typed props or inputs.
- Validate external input at the boundary (zod or equivalent).
- Named constants for limits and sizes; no user-facing strings outside message files.

### 3.3 Kotlin (Android)
- Explicit visibility modifiers (`explicitApi()` in libraries); `const val` for constants; coroutines with structured concurrency; no blocking calls on the main thread.

### 3.4 SQL and migrations
- Expand first, contract one release later.
- Every query on tenant-owned data filters by tenant; reviewed explicitly.
- Indexes justified by a query; `EXPLAIN` on large-table queries in the PR.

## 4. Definition of Ready (story)

A user-facing statement · Given/When/Then acceptance criteria · linked requirement IDs · linked design section if any · dependencies done or scheduled · an estimate of 8 points or less · no blocking open question.

## 5. Definition of Done

- [ ] Acceptance criteria pass, proven by automated tests
- [ ] Reviewed against these standards (self-review checklist; 24-hour rule for risky changes when working alone)
- [ ] Tests at the right level; CI green
- [ ] Security and privacy considered; threat model or DPIA updated if data or trust boundaries changed
- [ ] Observability added where the feature can fail
- [ ] All user-facing text in the project's languages; accessibility checks pass
- [ ] Documentation updated (design doc, API reference, runbook, help)
- [ ] Released or deployed behind a flag; story status updated

## 6. Dependencies

Allowed licences: MIT, Apache-2.0, BSD, ISC, MPL-2.0, Unlicense. Anything else needs an ADR. Before adding a package: maintained in the last 12 months, reasonable size, no simpler built-in alternative. Lockfiles committed; automated updates weekly; critical vulnerabilities patched within 72 hours.

## 7. Review checklist

Correctness · tests prove the acceptance criteria · errors and edge cases · no personal data in logs · tenant filters · constants instead of magic values · explicit access modifiers · regions in order · clear names · no unjustified dependency · docs updated · rollback is a redeploy.

## 8. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | Generalized from the QR Platform engineering standards |
| 1.1 | 2026-12-28 | The Unlicense added to the allowed licences (§6), for the package `isbot` of [[URL Shortener]] (Aniki's decision) |
