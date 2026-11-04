---
type: adr
project: "[[QR Platform]]"
adr: "019"
status: accepted
date: 2026-11-04
deciders: [Aniki]
tags: [qr-platform, adr]
---
# ADR-019 · Separate repositories and Docker stacks for frontend and backend

**Status:** accepted · **Date:** 2026-11-04 · **Deciders:** Aniki · Supersedes [[QR-ADR-018 - Single monorepo|ADR-018]] · [[QR Platform - Decision Log|Decision log]]

## Context and problem

How are frontend and backend separated in code and hosting?

## Decision drivers

- Failure isolation (redirects must never depend on the website)
- Independent releases
- Future hosting moves

## Considered options

| Option | Pros | Cons |
| --- | --- | --- |
| Monorepo, one stack | Simple coordination | A frontend problem can affect redirects |
| Separate repositories and stacks with versioned contracts | Isolation, independent rollback | Two PRs for cross-cutting features |

## Decision

**Three repositories** (backend, frontend, infra) and **three Compose stacks** sharing only the `qrp-edge` network; contracts are the OpenAPI document per release and the published `@qrp/qr-engine` JSON Schemas.

## Consequences

- Good: Frontend outage leaves redirects and API running
- Good: Frontend can move hosts by changing one URL
- Bad: Release coordination: backend first, additive changes only

## Confirmation

M0 exit criterion: stopping the frontend stack leaves short links resolving.

## Links

[[QR Platform - DD-001 System Architecture|DD-001 §4]] · [[QR Platform - DD-006 Infrastructure and Deployment|DD-006 §3.1]]
