---
type: standard
project: "[[QR Platform]]"
status: approved
version: 1.0
owner: Aniki
created: 2026-11-04
updated: 2026-11-04
tags: [qr-platform, engineering, standards]
---
# QR Platform - Engineering Standards

| | |
| --- | --- |
| **Status** | Approved; changes by pull request to this note with a dated change log entry |
| **Owner** | Aniki |
| **Applies to** | `qr-platform-backend`, `qr-platform-frontend`, `qr-platform-infra`, and this documentation |
| **Related** | [[QR Platform - API Style Guide]] · [[QR Platform - Test Strategy]] · [[QR Platform - Decision Log]] |

## 1. Principles

1. **Boring technology, few moving parts.** Every new component must remove more work than it adds. Adding a data store, a service or a vendor needs a design doc or an ADR.
2. **The redirect path is sacred.** Anything that touches resolution, routes or the redirect host gets extra review, a load test and a rollback plan.
3. **Privacy and security by default.** No personal data in logs; least privilege everywhere; threat model updated with the design.
4. **Write it down, then build it.** Decisions live in ADRs, designs in design docs, operations in runbooks. Code and documents change in the same week.
5. **Reversible over perfect.** Prefer decisions that are cheap to undo; spend review time on the ones that aren't.

## 2. Documentation system

| Document | Question it answers | Written when | Lives in |
| --- | --- | --- | --- |
| PR/FAQ | Should we build this, for whom? | New product or major bet | `Strategy/` |
| PRD | What exactly, why, how do we measure success? | Each milestone's scope | `Product/` |
| Design doc (DD-nnn) | How will we build it, and what else did we consider? | New subsystem, data store, cross-stack contract, anything on the redirect path or touching personal data | `Design/` |
| ADR | What did we decide, and why? | Any decision that is hard to reverse or that someone will later ask about | `Decisions/` |
| SLO, capacity plan | How reliable, how big? | Before launch; reviewed monthly | `Reliability/` |
| Threat model, DPIA | What can go wrong for security and privacy? | With each design; before each launch | `Security/` |
| Runbook | What do I do at 3 a.m. when this alert fires? | Every alert has one | `Operations/Runbooks/` |
| Postmortem | What did we learn? | After SEV-1/2 or a large error-budget burn | `Operations/Incidents/` |
| Epic, story | What is the next increment and how do we know it's done? | Continuously | `Delivery/` |

**Lifecycle:** Draft → In review → Approved → Superseded or Archived. Approved documents change only with a change-log entry; superseded ones stay, linked to their successor. Old versions move to `Archive/`, never deleted.

**Review:** design docs and ADRs wait at least 24 hours between writing and approving (a solo project's substitute for a second reviewer), and are checked against the self-review list below. When an outside reviewer is available, any design touching the redirect path, authentication or personal data goes to them first.

**Design self-review checklist:** goals and non-goals explicit · requirements traced to the PRD · at least two real alternatives with reasons · failure modes listed · security, privacy, cost and operability sections filled · rollout and rollback described · open questions owned.

## 3. Source control and delivery

- **Trunk-based development:** `main` is always deployable; branches live less than 2 days; unfinished work hides behind feature flags.
- **Commits:** Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`, `chore:`), referencing the story key (`feat(routing): synchronous route write (QRP-213)`).
- **Pull requests:** small (aim for < 400 changed lines), template with *what*, *why*, *how tested*, *risk and rollback*, linked story; all CI checks green; squash merge.
- **Versioning:** images tagged with the commit SHA; `@qrp/qr-engine` with semver; the API with path versions ([[QR Platform - API Style Guide]]).
- **Feature flags:** named `area.feature` (`pages.link-in-bio`), default off, removed within two releases after full rollout.

## 4. Code standards

### 4.1 C# (.NET)

- Nullable reference types enabled; warnings as errors; .NET analyzers at `latest-recommended`.
- **Explicit access modifiers on every type and member**, including `private`.
- **Named constants or typed options, never magic numbers or strings**; configuration keys come from options classes validated at startup.
- **Members grouped with `#region` blocks** in this order: Constants, Fields, Constructors, Properties, Public methods, Private methods.
- File-scoped namespaces; classes `sealed` unless designed for inheritance; one public type per file.
- Async all the way, with `CancellationToken` on every async public method; no `.Result` or `.Wait()`.
- Expected failures return `Result<T>` with a typed error; exceptions are for the unexpected.
- Structured logging with message templates; never log personal data, tokens or full URLs with query strings.
- No libraries that changed to commercial licences for our use (e.g. MediatR, AutoMapper, FluentAssertions); prefer hand-written code or permissive alternatives.

### 4.2 TypeScript (React / Next.js)

- `strict` mode, `noUncheckedIndexedAccess`; no `any` (use `unknown` and narrow).
- ESLint (Next.js, React hooks, jsx-a11y) and Prettier enforced in CI.
- Feature folders (`features/generator/…`); named exports; components small and typed props.
- Validate every external input with zod at the boundary (forms, API responses in development builds).
- Named constants for limits and sizes, shared from `qr-engine` where they're part of the contract.
- No user-facing string outside message files.

### 4.3 SQL and migrations

- Migrations are additive first (expand), destructive one release later (contract).
- Every query filters by workspace for workspace-owned data; reviewed explicitly.
- Indexes justified by a query; `EXPLAIN` attached to the PR for queries on large tables.

## 5. Definition of Ready (story)

A story is ready when it has: a user-facing statement, acceptance criteria in Given/When/Then, linked requirement(s), linked design doc section if any, dependencies done or scheduled, an estimate, and no open question that blocks starting.

## 6. Definition of Done

- [ ] Acceptance criteria pass, demonstrated by automated tests
- [ ] Code reviewed against this standard (self-review checklist for solo work, 24-hour rule for risky changes)
- [ ] Tests at the right level added ([[QR Platform - Test Strategy]]); CI green
- [ ] Security and privacy considered; threat model or DPIA updated if data or trust boundaries changed
- [ ] Observability: logs, metrics or alerts added where the feature can fail
- [ ] English and French text complete; accessibility checks pass
- [ ] Documentation updated (design doc, API reference, runbook, user help)
- [ ] Deployed to production behind a flag or released; story status updated

## 7. Dependencies

- Allowed licences: MIT, Apache-2.0, BSD, ISC, MPL-2.0 (file-level). Anything else needs an ADR.
- Before adding a package: maintained in the last 12 months, reasonable size, no simpler built-in alternative.
- Lockfiles committed; Dependabot weekly; critical vulnerabilities patched within 72 hours.

## 8. Code review checklist

Correctness · tests prove the acceptance criteria · errors and edge cases handled · no personal data in logs · workspace filter present · constants not magic values · access modifiers explicit · regions in order · names clear · no new dependency without justification · docs updated · rollback is a redeploy.

## 9. Change log

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-04 | First version |
