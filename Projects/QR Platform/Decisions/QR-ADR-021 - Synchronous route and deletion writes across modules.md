---
type: adr
project: "[[QR Platform]]"
adr: "021"
status: accepted
date: 2026-12-19
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-021 · Synchronous route and deletion writes across modules

**Status:** accepted · **Date:** 2026-12-19 · **Deciders:** Aniki · [[QR Platform - Decision Log|Decision log]]

## Context and problem

The default rule in DD-001 §4.4 is that writes across modules go through integration events, so each module writes only its own schema. That path waits for the worker. Two promises cannot wait for the worker:

- A destination edit must apply to the next scan (FR-041). An outbox-only projection made every edit depend on the worker (DD-002 §4.6).
- Account deletion must stop the user's codes and clear the data without depending on the worker (FR-081, [[QR-ADR-008 - Account deletion clears everything|ADR-008]], DD-005 §3.5).

## Decision drivers

- Destination edits apply on the next scan; deleted codes stop at once.
- Redirects and deletion do not depend on the worker being up.
- Each module still owns and writes its own schema.
- One developer; few moving parts.

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Events only (outbox + worker) | Strict module isolation; one write path | Edits and deletion wait for the worker; a worker outage breaks both promises |
| Direct writes to `routing.routes` from Codes and Accounts | Simple code | Breaks schema ownership and architecture tests |
| Contract call inside the caller's transaction (chosen) | Immediate consistency; Routing still owns its schema | Shared transaction across two `DbContext`s; needs integration tests |

## Decision

**Two narrow exceptions to the event-only rule in DD-001 §4.4. All other cross-module writes stay event-driven.**

1. **Route projection:** when Codes or Pages changes anything that affects resolution, it calls Routing's `IRouteWriter` contract inside the same database transaction. Routing writes `routing.routes`; the calling module never writes Routing's schema. After commit, the API updates Redis and publishes `route-invalidated`; the `RouteChanged` outbox event retries if Redis is down (DD-002 §4.6).
2. **Account deletion cut-off:** inside the `DELETE /v1/account` request, Accounts calls Routing's contract to tombstone the user's short IDs and set the route state to `deleted`, in the same transaction as the Identity user deletion and the `UserDeleted` outbox record. The API invalidates caches before it answers `202 Accepted`. Bulk deletion of rows, files and aggregates in Codes, Pages, Analytics and Files still runs from the `UserDeleted` event (DD-005 §3.5).

## Consequences

- Good: destination edits and account deletion do not depend on the worker being up.
- Good: Routing remains the only module that writes `routing.*` tables.
- Bad: the API takes a transaction that spans two modules on these two paths; both must use the same database connection and be covered by integration tests.
- Bad: route projection has two write paths (synchronous call, then event retry for caches); handlers must be idempotent.

## Confirmation

Integration tests: with the worker stopped, a destination edit reaches the redirect host (within 60 s when Redis is down) and an account deletion returns 410 pages at once. Architecture tests allow references only to Contracts.

## Links

[[QR Platform - DD-001 System Architecture|DD-001 §4.4, §5.1]] · [[QR Platform - DD-002 Redirect Service|DD-002 §4.6]] · [[QR Platform - DD-005 Identity and Access|DD-005 §3.5]]
